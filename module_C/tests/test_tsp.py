import unittest

from module_C.tsp import held_karp_tsp


class TestHeldKarp(unittest.TestCase):

    def test_optimal_tour(self):
        matrix = [
            [0, 10, 15, 20],
            [10, 0, 35, 25],
            [15, 35, 0, 30],
            [20, 25, 30, 0]
        ]

        cost, route = held_karp_tsp(matrix)

        self.assertEqual(cost, 80)
        self.assertEqual(route[0], 0)
        self.assertEqual(route[-1], 0)

        self.assertEqual(
            set(route[:-1]),
            {0, 1, 2, 3}
        )

    def test_single_city(self):
        cost, route = held_karp_tsp([[0]])

        self.assertEqual(cost, 0)
        self.assertEqual(route, [0, 0])

    def test_different_start_city(self):
        matrix = [
            [0, 10, 15],
            [10, 0, 20],
            [15, 20, 0]
        ]

        cost, route = held_karp_tsp(matrix, start=1)

        self.assertEqual(cost, 45)
        self.assertEqual(route[0], 1)
        self.assertEqual(route[-1], 1)
