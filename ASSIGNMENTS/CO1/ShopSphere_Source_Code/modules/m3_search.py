"""M3: S1 sequential search, S2 binary search (iterative and recursive).
One three-way check of an entry counts as one comparison."""
import math


def sequential(items, key):
    for count, item in enumerate(items, 1):
        if item == key:
            return count - 1, count
    return -1, len(items)


def binary_iterative(items, key):
    low, high, count = 0, len(items) - 1, 0
    while low <= high:
        mid = (low + high) // 2
        count += 1
        if items[mid] == key:
            return mid, count
        if items[mid] < key:
            low = mid + 1
        else:
            high = mid - 1
    return -1, count


def binary_recursive(items, key, low=0, high=None, count=0):
    if high is None:
        high = len(items) - 1
    if low > high:
        return -1, count
    mid = (low + high) // 2
    count += 1
    if items[mid] == key:
        return mid, count
    if items[mid] < key:
        return binary_recursive(items, key, mid + 1, high, count)
    return binary_recursive(items, key, low, mid - 1, count)


def s1_average(n, p):
    return p * (n + 1) / 2 + n * (1 - p)


def demo(products):
    index = sorted({name for name, _, _ in products})
    n = len(index)
    for label, key in [("first", index[0]), ("middle", index[(n - 1) // 2]),
                       ("last", index[-1]), ("absent", "zzz")]:
        print(f"{label:<7}: S1 = {sequential(index, key)[1]:>5}  "
              f"S2 iterative = {binary_iterative(index, key)[1]:>2}  "
              f"S2 recursive = {binary_recursive(index, key)[1]:>2}")
    print(f"S2 worst-case formula floor(log n)+1 = {int(math.log2(n)) + 1}")
    print(f"S1 average, n = 1,000,000, p = 0.5 : {s1_average(1_000_000, 0.5):,.2f}")
