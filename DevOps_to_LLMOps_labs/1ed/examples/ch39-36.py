from ops_assistant import run
out = run('504 gateway', namespace='lab')
assert out['retrieved'] == ['runbook-504:2']
assert out['result']['source_ids'] == ['runbook-504']
assert not out['result']['abstain']
print(out['trace'])
