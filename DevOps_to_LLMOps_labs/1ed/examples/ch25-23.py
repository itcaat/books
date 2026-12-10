PODS = {('lab', 'checkout'): 'Running'}
def get_pod_status(args, principal):
    if set(args) != {'namespace', 'name'}:
        raise ValueError('invalid fields')
    ns, name = args['namespace'], args['name']
    if not isinstance(ns, str) or not isinstance(name, str):
        raise ValueError('invalid types')
    if ns not in principal['namespaces']:
        raise PermissionError('namespace denied')
    return PODS.get((ns, name), 'NotFound')
principal = {'namespaces': {'lab'}}
print(get_pod_status({'namespace':'lab','name':'checkout'},
                     principal))
