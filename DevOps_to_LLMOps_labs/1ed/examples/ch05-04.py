from math import sqrt

def cosine(a, b):
    if len(a) != len(b):
        raise ValueError('dimension mismatch')
    dot = sum(x*y for x, y in zip(a, b))
    na = sqrt(sum(x*x for x in a))
    nb = sqrt(sum(y*y for y in b))
    if na == 0 or nb == 0:
        raise ValueError('zero vector')
    return dot / (na * nb)

query = (1.0, 0.1)
docs = {
    'gateway timeout': (0.9, 0.2),
    'gpu memory': (0.1, 1.0),
    'database locks': (0.5, 0.5),
}
ranked = sorted(docs, key=lambda k:
                cosine(query, docs[k]), reverse=True)
for name in ranked:
    print(name, round(cosine(query, docs[name]), 3))
