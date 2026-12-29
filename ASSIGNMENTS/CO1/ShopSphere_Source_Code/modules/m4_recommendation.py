"""M4: recurrences of the current and proposed designs (n a power of 2)."""


def cost(n, parts):
    if n == 1:
        return 1
    return sum(cost(n // 2, parts) for _ in range(parts)) + n


def demo(products):
    print(f"{'n':>6}{'T=4T(n/2)+n':>15}{'2n^2-n':>12}{'T=2T(n/2)+n':>15}{'nlogn+n':>10}")
    for n in (16, 64, 256, 1024):
        k = n.bit_length() - 1
        print(f"{n:>6}{cost(n, 4):>15,}{2 * n * n - n:>12,}{cost(n, 2):>15,}{n * k + n:>10,}")
    print("Current: Theta(n^2) (Case 1).  Redesign: Theta(n log n) (Case 2).")
