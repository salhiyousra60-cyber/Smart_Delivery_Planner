
import heapq
import math


def floyd_warshall(graph):
    """
    All-pairs shortest paths using Floyd-Warshall.

    graph: adjacency matrix.
    None means there is no direct edge.

    Returns:
        distances, next_hop
    """
    n = len(graph)

    if any(len(row) != n for row in graph):
        raise ValueError("Graph must be a square matrix.")

    dist = [
        [
            math.inf if graph[i][j] is None else graph[i][j]
            for j in range(n)
        ]
        for i in range(n)
    ]

    next_hop = [[None] * n for _ in range(n)]

    for i in range(n):
        dist[i][i] = min(dist[i][i], 0)

        for j in range(n):
            if i != j and graph[i][j] is not None:
                next_hop[i][j] = j

    # Main Floyd-Warshall algorithm.
    for k in range(n):
        for i in range(n):
            for j in range(n):
                new_distance = dist[i][k] + dist[k][j]

                if new_distance < dist[i][j]:
                    dist[i][j] = new_distance
                    next_hop[i][j] = next_hop[i][k]

    # A negative diagonal means a negative cycle exists.
    for i in range(n):
        if dist[i][i] < 0:
            raise ValueError("Graph contains a negative cycle.")

    return dist, next_hop


def reconstruct_path(next_hop, start, end):
    """Reconstruct a shortest path using Floyd-Warshall results."""

    if next_hop[start][end] is None:
        return []

    path = [start]

    while start != end:
        start = next_hop[start][end]

        if start is None:
            return []

        path.append(start)

    return path


def dijkstra(graph, source):
    """
    Single-source shortest paths using Dijkstra.

    graph: adjacency list:
        {0: [(1, 5), (2, 3)], ...}

    Returns:
        distances, predecessors
    """
    distances = {node: math.inf for node in graph}
    predecessors = {node: None for node in graph}

    if source not in graph:
        raise ValueError("Source node does not exist.")

    distances[source] = 0
    priority_queue = [(0, source)]

    while priority_queue:
        current_distance, current_node = heapq.heappop(
            priority_queue
        )

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node]:
            if weight < 0:
                raise ValueError(
                    "Dijkstra does not support negative edge weights."
                )

            new_distance = current_distance + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                predecessors[neighbor] = current_node

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )

    return distances, predecessors


def reconstruct_dijkstra_path(predecessors, source, target):
    """Reconstruct a path from Dijkstra's predecessor dictionary."""

    if target not in predecessors:
        return []

    path = []
    current = target

    while current is not None:
        path.append(current)

        if current == source:
            path.reverse()
            return path

        current = predecessors[current]

    return []


def repeated_dijkstra(graph):
    """
    Run Dijkstra from every node.

    Returns a dictionary containing distances from each source.
    """
    all_distances = {}

    for source in graph:
        distances, _ = dijkstra(graph, source)
        all_distances[source] = distances

    return all_distances
