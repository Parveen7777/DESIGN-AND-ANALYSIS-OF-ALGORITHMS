import unittest

from modules import m1_duplicates as m1, m2_rate_limiter as m2, m3_search as m3
from modules import m4_recommendation as m4, m5_analytics as m5


class TestAudit(unittest.TestCase):
    def test_m1(self):
        data = [("a", "x", 1), ("b", "x", 2), ("a", "x", 3), ("a", "y", 4)]
        marked, count = m1.pairwise(data)
        self.assertEqual(marked, {2})
        self.assertEqual(marked, m1.hashed(data))
        self.assertEqual(count, 6)

    def test_m2(self):
        for n in range(2, 300):
            self.assertEqual(m2.audit_count(n), m2.formula(n))

    def test_search(self):
        items = list(range(100))
        for key in range(-1, 101):
            expected = key if 0 <= key < 100 else -1
            for search in (m3.sequential, m3.binary_iterative, m3.binary_recursive):
                self.assertEqual(search(items, key)[0], expected)

    def test_recurrences(self):
        for k in range(1, 9):
            n = 2 ** k
            self.assertEqual(m4.cost(n, 4), 2 * n * n - n)
            self.assertEqual(m4.cost(n, 2), n * k + n)
            self.assertEqual(m5.cost(n), m5.formula(n))


if __name__ == "__main__":
    unittest.main()
