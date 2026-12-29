"""Check 3n^2 <= f(n) <= 63n^2 (numerical check, the proof is in the report)."""
import math


def f(n):
    return 3 * n * n + 10 * n * math.log2(n) + 50


def demo(products):
    for n in (1, 10, 1000, 1_000_000):
        print(f"n = {n:>9,}  f(n)/n^2 = {f(n) / n ** 2:8.4f}  "
              f"bounds hold: {3 * n * n <= f(n) <= 63 * n * n}")
    print("f(n) = Theta(n^2) with c1 = 3, c2 = 63, n0 = 1; f(n) is not O(n).")
