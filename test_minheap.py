import unittest
from optimal_merge import min_connection_cost


class TestCableMerge(unittest.TestCase):
    def test_min_cost(self):
        """Перевіряє мінімальні витрати для заданого набору кабелів."""
        cables = [4, 3, 2, 6]
        # Оптимальний порядок: (2+3)=5, (4+5)=9, (6+9)=15 → total = 5+9+15 = 29
        self.assertEqual(min_connection_cost(cables), 29)

    def test_empty_list(self):
        """Перевірка на порожній список."""
        self.assertEqual(min_connection_cost([]), 0)

    def test_single_cable(self):
        """Перевірка на один кабель — витрати нульові."""
        self.assertEqual(min_connection_cost([10]), 0)


if __name__ == '__main__':
    unittest.main()