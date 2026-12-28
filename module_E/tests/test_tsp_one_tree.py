import unittest
from module_E.tsp_one_tree import one_tree_lower_bound, tsp_one_tree_branch_and_bound
from module_C.tsp import held_karp_tsp


class TestOneTree(unittest.TestCase):
    def setUp(self):
        self.matrix = [[0, 10, 15, 20], [10, 0, 35, 25],
                       [15, 35, 0, 30], [20, 25, 30, 0]]

    def test_root_bound_valid(self):
        self.assertLessEqual(one_tree_lower_bound(self.matrix), held_karp_tsp(self.matrix)[0])

    def test_matches_held_karp(self):
        self.assertEqual(tsp_one_tree_branch_and_bound(self.matrix)["cost"],
                         held_karp_tsp(self.matrix)[0])

    def test_single_city(self):
        self.assertEqual(tsp_one_tree_branch_and_bound([[0]])["cost"], 0)

    def test_asymmetric_rejected(self):
        with self.assertRaises(ValueError):
            one_tree_lower_bound([[0, 2], [3, 0]])

    def test_invalid_shape(self):
        with self.assertRaises(ValueError):
            one_tree_lower_bound([[0, 1], [1, 0, 2]])
