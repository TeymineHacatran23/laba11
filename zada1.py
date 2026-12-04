import random
import time
from collections import Counter
def slow(lst):
  return sorted(lst, key=lambda x: lst.count(x))
def fast(lst):
  freq = Counter(lst)
  return sorted(lst, key=freq.get)
print(sorted([-7, 3, -1, 10, -4, 2], key=abs))
for n in (2000, 4000, 8000):
  lst = [random.randint(0, n // 4) for _ in range(n)]
  t = time.perf_counter(); a = slow(lst); t1 = time.perf_counter() - t
  t = time.perf_counter(); b = fast(lst); t2 = time.perf_counter() - t
  print(n, a == b, f"ключ O(n): {t1:.4f} c, ключ O(1): {t2:.4f} c")