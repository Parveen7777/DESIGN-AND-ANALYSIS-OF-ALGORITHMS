"""M5: T(n) = 2T(n/2) + n log n, plus the merge-sort improvement."""
from functools import lru_cache
from heapq import merge


@lru_cache(maxsize=None)
def cost(n):
    if n == 1:
        return 1
    return 2 * cost(n // 2) + n * (n.bit_length() - 1)


def formula(n):
    k = n.bit_length() - 1
    return n * (k * (k + 1) // 2 + 1)


def merge_sorted(values):
    if len(values) <= 1:
        return list(values)
    mid = len(values) // 2
    return list(merge(merge_sorted(values[:mid]), merge_sorted(values[mid:])))


def demo(products):
    for n in (4, 16, 1024, 2 ** 20):
        print(f"n = {n:>9,}  recurrence = {cost(n):>12,}  formula = {formula(n):>12,}")
    revenue = merge_sorted([r for _, _, r in products])
    print(f"Top 5 revenues (merge sort): {revenue[-5:][::-1]}")
    print("Given design: Theta(n log^2 n). Returning sorted halves: Theta(n log n).")
