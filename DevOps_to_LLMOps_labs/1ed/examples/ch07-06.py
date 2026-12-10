import math
logits = [3.0, 2.0, 1.0, 0.0]
for t in (0.5, 1.0, 2.0):
    z = [v / t for v in logits]
    e = [math.exp(v - max(z)) for v in z]
    p = [v / sum(e) for v in e]
    print(t, [round(v, 3) for v in p])
