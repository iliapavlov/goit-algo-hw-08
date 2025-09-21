import unittest
from avl import AVLNode, insert, find_min_value, sum_tree_values


class TestAVLTree(unittest.TestCase):
    def test_min_value(self):
        """Перевіряє, що find_min_value повертає найменший ключ у дереві."""
        root = None
        keys = [50, 30, 70, 20, 40, 60, 80]
        for key in keys:
            root = insert(root, key)

        expected_min = min(keys)
        actual_min = find_min_value(root)
        self.assertEqual(actual_min, expected_min)


    def test_sum_values(self):
        """Перевіряє правильність обчислення суми всіх ключів."""
        root = None
        keys = [10, 5, 15, 3, 7, 12, 18]
        for key in keys:
            root = insert(root, key)

        expected_sum = sum(keys)
        actual_sum = sum_tree_values(root)
        self.assertEqual(actual_sum, expected_sum)


if __name__ == '__main__':
    unittest.main()