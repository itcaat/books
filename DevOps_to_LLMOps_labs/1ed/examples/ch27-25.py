plan = iter(['status', 'events', 'status', 'metrics'])
seen = set()
for step in range(3):
    action = next(plan, None)
    if action is None:
        break
    if action in seen:
        print('stop: duplicate without new evidence')
        break
    seen.add(action)
    print('read-only action:', action)
else:
    print('stop: step budget exhausted')
