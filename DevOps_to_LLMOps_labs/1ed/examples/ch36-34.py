def per_success(total_cost, completed, success_rate):
    return total_cost / (completed * success_rate)
cheap = per_success(100, 10_000, .65)
strong = per_success(130, 10_000, .95)
print(round(cheap, 4), round(strong, 4))
assert strong < cheap
