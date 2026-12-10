import os, json, urllib.request
base = os.environ['BASE_URL'].rstrip('/')
body = {'model': os.environ['MODEL'],
        'messages': [{'role': 'user',
        'content': 'Explain HTTP 504 in one sentence.'}],
        'max_tokens': 100, 'temperature': 0}
req = urllib.request.Request(
    base + '/chat/completions',
    data=json.dumps(body).encode(),
    headers={'Content-Type': 'application/json'})
with urllib.request.urlopen(req, timeout=60) as r:
    data = json.load(r)
print(data['choices'][0]['message']['content'])
