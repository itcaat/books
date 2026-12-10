def retrieval_metrics(found, relevant, k):
    assert k > 0 and len(set(found)) == len(found)
    top = found[:k]
    hits = len(set(top) & relevant)
    rr = next((1/i for i, d in enumerate(top, 1)
               if d in relevant), 0)
    return {'precision': hits/k,
            'recall': hits/len(relevant) if relevant else None,
            'hit': int(hits > 0), 'rr': rr}
m = retrieval_metrics(['x','a','y','b','z'],
                      {'a','b','c','d'}, 5)
print(m)
assert m == {'precision': .4, 'recall': .5, 'hit': 1, 'rr': .5}
