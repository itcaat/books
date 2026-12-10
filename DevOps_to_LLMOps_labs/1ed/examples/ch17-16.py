models = [
    {'name': 'local', 'private': True, 'tools': True},
    {'name': 'external', 'private': False, 'tools': True},
    {'name': 'small', 'private': True, 'tools': False},
]
def candidates(private, tools, down):
    return [m['name'] for m in models
            if m['name'] not in down
            and (not private or m['private'])
            and (not tools or m['tools'])]
assert candidates(True, True, {'local'}) == []
assert candidates(False, True, {'local'}) == ['external']
print('policy OK')
