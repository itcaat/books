requests, bad = 100_000, 375
slo = .995
budget = round(requests * (1-slo))
print('remaining:', budget-bad)
print('burn at 5%:', round(.05/(1-slo), 1))
assert budget-bad == 125
