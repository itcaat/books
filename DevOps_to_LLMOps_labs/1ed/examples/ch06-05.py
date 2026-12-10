import math
q = (1.0, 1.0)
keys = [(1, 0), (1, 1), (0, 1)]
values = [(1, 0), (0, 2), (1, 1)]
scores = [sum(a*b for a, b in zip(q, k))
          / math.sqrt(len(q)) for k in keys]
# Subtract max for numerical stability.
exps = [math.exp(s - max(scores)) for s in scores]
weights = [e / sum(exps) for e in exps]
out = [sum(w * v[i] for w, v in zip(weights, values))
       for i in range(len(values[0]))]
print('weights:', [round(w, 3) for w in weights])
print('output:', [round(x, 3) for x in out])
