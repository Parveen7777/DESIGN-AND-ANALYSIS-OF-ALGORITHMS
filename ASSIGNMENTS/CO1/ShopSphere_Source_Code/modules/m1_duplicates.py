"""M1: pairwise detector (given design) and hash-set redesign."""
import time


def pairwise(products):
    n, comparisons, marked = len(products), 0, set()
    for i in range(n - 1):
        for j in range(i + 1, n):
            comparisons += 1
            if products[i][0] == products[j][0] and products[i][1] == products[j][1]:
                marked.add(j)
    return marked, comparisons


def hashed(products):
    seen, marked = set(), set()
    for i, (name, seller, _) in enumerate(products):
        if (name, seller) in seen:
            marked.add(i)
        else:
            seen.add((name, seller))
    return marked


def demo(products):
    n = len(products)
    start = time.perf_counter()
    slow, count = pairwise(products)
    t1 = time.perf_counter() - start
    start = time.perf_counter()
    fast = hashed(products)
    t2 = time.perf_counter() - start
    print(f"n = {n}")
    print(f"Comparisons counted : {count:,}")
    print(f"Formula n(n-1)/2    : {n * (n - 1) // 2:,}")
    print(f"Pairwise  Theta(n^2): {len(slow)} duplicates, {t1:.4f} s")
    print(f"Hash set  Theta(n)  : {len(fast)} duplicates, {t2:.4f} s (expected time)")
    print(f"Same result         : {slow == fast}")
