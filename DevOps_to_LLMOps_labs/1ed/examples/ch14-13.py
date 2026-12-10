import time, statistics
from concurrent.futures import ThreadPoolExecutor
start = time.perf_counter()
def work(i):
    t0 = time.perf_counter()
    time.sleep(0.1)
    t1 = time.perf_counter()
    return t1-start, t1-t0
with ThreadPoolExecutor(max_workers=2) as pool:
    results = list(pool.map(work, range(10)))
print('mean service:', statistics.mean(x[1] for x in results))
print('last completion:', max(x[0] for x in results))
