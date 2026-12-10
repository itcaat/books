from collections import defaultdict
def rrf(lists, k=60):
    scores = defaultdict(float)
    for items in lists:
        for rank, item in enumerate(items, 1):
            scores[item] += 1 / (k + rank)
    return sorted(scores, key=lambda x: (-scores[x], x))
assert rrf([['a','b','c'], ['b','d','a']])[0] == 'b'
print(rrf([['a','b','c'], ['b','d','a']]))
