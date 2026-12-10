def allow(candidate):
    return (candidate['critical_violations'] == 0
            and candidate['quality'] >= 0.90
            and candidate['p95_ms'] <= 6000)
assert allow({'critical_violations': 0,
              'quality': .93, 'p95_ms': 5000})
assert not allow({'critical_violations': 1,
                  'quality': .99, 'p95_ms': 4000})
