import unittest

from module_C.shortest_paths import (
    floyd_warshall,
    reconstruct_path,
    dijkstra,
    reconstruct_dijkstra_path,
    repeated_dijkstra,
)


class TestShortestPaths(unittest.TestCase):

    def setUp(self):
        self.matrix = [
            [0, 5, 10, None],
            [None, 0, 3, 9],
            [None, None, 0, 1],
            [None, None, None, 0]
        ]

        self.graph = {
            0: [(1, 5), (2, 10)],
            1: [(2, 3), (3, 9)],
            2: [(3, 1)],
            3: []
        }

    def test_floyd_warshall(self):
        distances, next_hop = floyd_warshall(self.matrix)

        self.assertEqual(distances[0][3], 9)
        self.assertEqual(distances[0][2], 8)

    def test_floyd_path_reconstruction(self):
        _, next_hop = floyd_warshall(self.matrix)

        path = reconstruct_path(next_hop, 0, 3)

        self.assertEqual(path, [0, 1, 2, 3])

    def test_dijkstra(self):
        distances, predecessors = dijkstra(self.graph, 0)

        self.assertEqual(distances[3], 9)

    def test_dijkstra_path(self):
        _, predecessors = dijkstra(self.graph, 0)

        path = reconstruct_dijkstra_path(
            predecessors, 0, 3
        )

        self.assertEqual(path, [0, 1, 2, 3])

    def test_repeated_dijkstra(self):
        results = repeated_dijkstra(self.graph)

        self.assertEqual(results[0][3], 9)
    def test_floyd_warshall_negative_self_loop(self):
        graph = [
            [-1]
        ]

        with self.assertRaisesRegex(ValueError, "negative cycle"):
            floyd_warshall(graph)