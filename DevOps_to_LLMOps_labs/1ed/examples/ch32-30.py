import time, uuid, json
trace_id = uuid.uuid4().hex
def span(name, fn):
    t0 = time.perf_counter()
    result = fn()
    print(json.dumps({'trace_id': trace_id,
        'span': name, 'duration_ms':
        round((time.perf_counter()-t0)*1000, 2)}))
    return result
ids = span('retrieval', lambda: ['runbook-504'])
span('validate', lambda: bool(ids))
