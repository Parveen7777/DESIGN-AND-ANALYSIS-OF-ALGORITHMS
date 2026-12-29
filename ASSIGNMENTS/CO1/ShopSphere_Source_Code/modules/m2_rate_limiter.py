"""M2: doubling-window audit."""
import math


def audit_count(n):
    i, count = 1, 0
    while i < n:
        for _ in range(i):
            count += 1          # basic operation: Audit(Request[j])
        i *= 2
    return count


def formula(n):
    return 2 ** math.ceil(math.log2(n)) - 1


def demo(products):
    print(f"{'n':>10}{'counted':>12}{'formula':>12}{'n log n':>12}")
    for n in (10, 100, 1024, 1025, 100000):
        print(f"{n:>10,}{audit_count(n):>12,}{formula(n):>12,}{round(n * math.log2(n)):>12,}")
    print("Result: Theta(n). The Theta(n log n) claim is NOT tight.")
