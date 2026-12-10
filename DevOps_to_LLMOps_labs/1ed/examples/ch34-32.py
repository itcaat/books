def authorize(principal, action, resource):
    return (action in principal['actions']
            and resource in principal['resources'])
user = {'actions': {'read'}, 'resources': {'lab'}}
assert authorize(user, 'read', 'lab')
assert not authorize(user, 'restart', 'lab')
assert not authorize(user, 'read', 'prod')
