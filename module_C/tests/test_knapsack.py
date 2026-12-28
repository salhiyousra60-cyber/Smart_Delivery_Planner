import unittest

from module_C.knapsack import (
    knapsack_bottom_up,
    knapsack_top_down,
    knapsack_1d,
)


class TestKnapsack(unittest.TestCase):

    def setUp(self):
        self.weights = [2, 3, 4, 5]
        self.values = [3, 4, 5, 6]
        self.capacity = 5

    def test_bottom_up(self):
        value, items = knapsack_bottom_up(
            self.weights, self.values, self.capacity
        )

        self.assertEqual(value, 7)
        self.assertEqual(items, [0, 1])

    def test_top_down(self):
        value, items = knapsack_top_down(
            self.weights, self.values, self.capacity
        )

        self.assertEqual(value, 7)
        self.assertEqual(items, [0, 1])

    def test_1d(self):
        value = knapsack_1d(
            self.weights, self.values, self.capacity
        )

        self.assertEqual(value, 7)

    def test_all_versions_agree(self):
        bottom_up, _ = knapsack_bottom_up(
            self.weights, self.values, self.capacity
        )

        top_down, _ = knapsack_top_down(
            self.weights, self.values, self.capacity
        )

        optimized = knapsack_1d(
            self.weights, self.values, self.capacity
        )

        self.assertEqual(bottom_up, top_down)
        self.assertEqual(top_down, optimized)
