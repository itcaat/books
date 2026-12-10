old = [1,1,1,0,1,0,1,1]
new = [1,0,1,1,1,0,1,0]
regressions = sum(a == 1 and b == 0 for a,b in zip(old,new))
fixes = sum(a == 0 and b == 1 for a,b in zip(old,new))
print('regressions:', regressions, 'fixes:', fixes)
assert (regressions, fixes) == (2,1)
