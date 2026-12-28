import unittest
from module_E.tsp_reduced_matrix import tsp_branch_and_bound
from module_C.tsp import held_karp_tsp


class TestReducedMatrixTSP(unittest.TestCase):
    def test_matches_held_karp(self):
        matrix = [[0, 10, 15, 20], [10, 0, 35, 25],
                  [15, 35, 0, 30], [20, 25, 30, 0]]
        self.assertEqual(tsp_branch_and_bound(matrix)["cost"],
                         held_karp_tsp(matrix)[0])

    def test_single_city(self):
        self.assertEqual(tsp_branch_and_bound([[0]])["route"], [0, 0])

    def test_empty(self):
        self.assertEqual(tsp_branch_and_bound([])["route"], [])

    def test_missing_edges(self):
        matrix = [[0, 2, None], [2, 0, 3], [3, 3, 0]]
        self.assertEqual(tsp_branch_and_bound(matrix)["cost"], 8)

    def test_invalid_matrix(self):
        with self.assertRaises(ValueError):
            tsp_branch_and_bound([[0, 1], [1]])
