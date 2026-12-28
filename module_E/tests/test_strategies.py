import unittest
from module_E.strategies import compare_tsp_strategies
from module_C.tsp import held_karp_tsp


class TestStrategies(unittest.TestCase):
    def setUp(self):
        self.matrix = [[0, 10, 15, 20], [10, 0, 35, 25],
                       [15, 35, 0, 30], [20, 25, 30, 0]]

    def test_all_six_results_optimal(self):
        optimum = held_karp_tsp(self.matrix)[0]
        results = compare_tsp_strategies(self.matrix)
        self.assertEqual(len(results), 9)
        self.assertTrue(all(r["cost"] == optimum for r in results))

    def test_strategy_names(self):
        names = {r["strategy"] for r in compare_tsp_strategies(self.matrix)}
        self.assertEqual(names, {"dfs", "bfs", "best_first"})

    def test_initial_bounds(self):
        names = {r["initial_bound"] for r in compare_tsp_strategies(self.matrix)}
        self.assertEqual(names, {"none", "greedy", "two_opt"})

    def test_empty(self):
        self.assertEqual(compare_tsp_strategies([]), [])

    def test_invalid_matrix(self):
        with self.assertRaises(ValueError):
            compare_tsp_strategies([[0, 1], [1]])
