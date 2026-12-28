import unittest
from module_E.knapsack import knapsack_branch_and_bound
from module_C.knapsack import knapsack_bottom_up


class TestKnapsackBranchBound(unittest.TestCase):
    def test_matches_dp(self):
        w, v, c = [2, 3, 4, 5], [3, 4, 5, 6], 5
        self.assertEqual(knapsack_branch_and_bound(w, v, c)["value"],
                         knapsack_bottom_up(w, v, c)[0])

    def test_empty(self):
        self.assertEqual(knapsack_branch_and_bound([], [], 10)["value"], 0)

    def test_zero_capacity(self):
        self.assertEqual(knapsack_branch_and_bound([1], [10], 0)["value"], 0)

    def test_zero_weight(self):
        self.assertEqual(knapsack_branch_and_bound([0, 2], [5, 4], 2)["value"], 9)

    def test_invalid_lengths(self):
        with self.assertRaises(ValueError):
            knapsack_branch_and_bound([1], [1, 2], 3)
