"""Estimated running times at 10^8 basic operations per second."""
import math

from modules.report_bounds import f

SPEED = 10 ** 8
WINDOW = 600          # seconds (10 minutes)


def estimates(n=1_000_000):
    log = math.log2(n)
    return {
        "M1 pairwise": n * (n - 1) / 2,
        "M2 rate limiter": 2 ** math.ceil(log) - 1,
        "S2 binary search": math.floor(log) + 1,
        "M4 current": 2 * n * n - n,
        "M4 redesign": n * log + n,
        "M5 analytics": n * (log * (log + 1) / 2 + 1),
        "Report generator": f(n),
    }


def demo(products):
    print(f"{'Module':<20}{'Operations':>20}{'Seconds':>14}  Result")
    for name, ops in estimates().items():
        seconds = ops / SPEED
        print(f"{name:<20}{ops:>20,.0f}{seconds:>14,.4f}  {'PASS' if seconds <= WINDOW else 'FAIL'}")
    print("Redesign: M1 (hash set), M4 (remove replication), report generator.")
