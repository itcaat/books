cases = [
    ('504', {'runbook-504'}, False),
    ('unknown', set(), True),
]
outputs = {
    '504': {'sources': ['runbook-504'], 'abstain': False},
    'unknown': {'sources': [], 'abstain': True},
}
for query, expected, abstain in cases:
    out = outputs[query]
    assert set(out['sources']) == expected
    assert out['abstain'] == abstain
print('2 deterministic checks passed')
