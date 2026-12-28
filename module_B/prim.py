
import heapq


def prim(n, edges):
    graph = [[] for _ in range(n)]

    for u, v, weight in edges:
        graph[u].append((weight, v))
        graph[v].append((weight, u))

    visited = [False] * n
    heap = [(0, 0, -1)]

    mst = []
    total_cost = 0

    while heap and len(mst) < n - 1:
        weight, node, parent = heapq.heappop(heap)

        if visited[node]:
            continue

        visited[node] = True

        if parent != -1:
            mst.append((parent, node, weight))
            total_cost += weight

        for next_weight, neighbor in graph[node]:
            if not visited[neighbor]:
                heapq.heappush(
                    heap, (next_weight, neighbor, node)
                )

    if len(mst) != n - 1:
        return None, None

    return mst, total_cost


edges = [
    (0, 1, 1),
    (1, 2, 2),
    (0, 2, 3),
    (2, 3, 4),
    (1, 3, 5)
]

mst, cost = prim(4, edges)

print("MST:", mst)
print("Total cost:", cost)
