def publish(old, new, expected_ids):
    assert new['version'] != old['version']
    assert set(new['ids']) == set(expected_ids)
    assert new['eval_ok'] and new['acl_ok']
    return new['version']
old = {'version': 'v1'}
new = {'version': 'v2', 'ids': ['a','b'],
       'eval_ok': True, 'acl_ok': True}
assert publish(old, new, ['a','b']) == 'v2'
