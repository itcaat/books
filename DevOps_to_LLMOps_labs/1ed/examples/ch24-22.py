import json
def validate(raw, allowed_sources):
    obj = json.loads(raw)
    if not isinstance(obj, dict):
        raise ValueError('object required')
    if set(obj) != {'symptom', 'source_ids'}:
        raise ValueError('wrong fields')
    if not isinstance(obj['symptom'], str):
        raise ValueError('wrong symptom')
    ids = obj['source_ids']
    if not isinstance(ids, list) or not all(
            isinstance(i, str) for i in ids):
        raise ValueError('wrong ids')
    if not set(ids) <= set(allowed_sources):
        raise ValueError('unknown source')
    return obj
print(validate('{"symptom":"504","source_ids":["a"]}', ['a']))
