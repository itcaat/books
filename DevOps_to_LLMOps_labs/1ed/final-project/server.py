"""Loopback-only lab HTTP server, not a production web framework."""
import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import BoundedSemaphore, Lock
from ops_assistant import run, fixture_model, local_model

SLOTS = BoundedSemaphore(4)
LOCK = Lock()
COUNTERS = {'success': 0, 'abstain': 0, 'overload': 0}
MODEL = fixture_model


def count(key):
    with LOCK:
        COUNTERS[key] += 1


class Handler(BaseHTTPRequestHandler):
    def setup(self):
        super().setup()
        self.connection.settimeout(10)

    def log_message(self, fmt, *args):
        # Avoid dumping request bodies or query strings.
        pass

    def send(self, code, payload, content_type='application/json'):
        data = (json.dumps(payload, ensure_ascii=False).encode()
                if content_type == 'application/json' else payload.encode())
        self.send_response(code)
        self.send_header('Content-Type', content_type + '; charset=utf-8')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == '/health':
            self.send(200, {'status': 'ok'})
        elif self.path == '/metrics':
            with LOCK:
                rows = ['# TYPE lab_requests_total counter'] + [
                    f'lab_requests_total{{result="{k}"}} {v}'
                    for k, v in COUNTERS.items()]
            self.send(200, '\n'.join(rows)+'\n', 'text/plain')
        else:
            self.send(404, {'error': 'not found'})

    def do_POST(self):
        if self.path != '/ask':
            return self.send(404, {'error': 'not found'})
        try:
            n = int(self.headers.get('Content-Length', '0'))
            if not 0 < n <= 20000:
                raise ValueError('length')
            data = json.loads(self.rfile.read(n))
            if not isinstance(data, dict) or set(data) - {'question', 'namespace'}:
                raise ValueError('schema')
            question = data.get('question')
            namespace = data.get('namespace')
            if not isinstance(question, str) or not question.strip():
                raise ValueError('question')
            if namespace is not None and not isinstance(namespace, str):
                raise ValueError('namespace')
        except (ValueError, OSError):
            return self.send(400, {'error': 'invalid input'})
        if not SLOTS.acquire(blocking=False):
            count('overload')
            return self.send(503, {'error': 'busy'})
        try:
            result = run(question, model=MODEL, namespace=namespace)
            count('abstain' if result['result']['abstain'] else 'success')
            self.send(200, result)
        finally:
            SLOTS.release()


def main():
    global MODEL
    parser = argparse.ArgumentParser()
    parser.add_argument('--port', type=int, default=8080)
    parser.add_argument('--live', action='store_true')
    parser.add_argument('--container-network', action='store_true',
                        help='bind all interfaces ONLY in isolated lab container')
    args = parser.parse_args()
    MODEL = local_model if args.live else fixture_model
    host = '0.0.0.0' if args.container_network else '127.0.0.1'
    with ThreadingHTTPServer((host, args.port), Handler) as httpd:
        print(f'lab server on {host}:{args.port}', flush=True)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass

if __name__ == '__main__':
    main()
