import hashlib
text = '## Symptoms\nGateway returns 504.\n## Checks\nInspect upstream spans.'
parts = [x.strip() for x in text.split('## ') if x.strip()]
for i, section in enumerate(parts):
    key = f'runbook-504:v1:{i}:chunker-v1'
    cid = hashlib.sha256(key.encode()).hexdigest()[:16]
    print(cid, section.splitlines()[0])
