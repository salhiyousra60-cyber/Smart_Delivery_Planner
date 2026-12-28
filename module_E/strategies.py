"""E5: TSP branch-and-bound exploration strategies."""
from heapq import heappush, heappop
from math import inf
from time import perf_counter


def _mst(vertices, matrix):
    if len(vertices) <= 1:
        return 0
    used = {vertices[0]}
    total = 0
    while len(used) < len(vertices):
        best, nxt = inf, None
        for u in used:
            for v in vertices:
                if v not in used and matrix[u][v] is not None:
                    if matrix[u][v] < best:
                        best, nxt = matrix[u][v], v
        if nxt is None:
            return inf
        total += best
        used.add(nxt)
    return total


def _lower_bound(current, path, cost, matrix):
    n = len(matrix)
    remaining = [v for v in range(n) if v not in path]
    if not remaining:
        back = matrix[current][path[0]]
        return cost + back if back is not None else inf
    a = min((matrix[current][v] for v in remaining
             if matrix[current][v] is not None), default=inf)
    b = min((matrix[v][path[0]] for v in remaining
             if matrix[v][path[0]] is not None), default=inf)
    return cost + a + _mst(remaining, matrix) + b


def _greedy_tour(matrix, start=0):
    n = len(matrix)
    path, cost = [start], 0
    while len(path) < n:
        current = path[-1]
        options = [(matrix[current][v], v) for v in range(n)
                   if v not in path and matrix[current][v] is not None]
        if not options:
            return inf, []
        edge, nxt = min(options)
        path.append(nxt)
        cost += edge
    back = matrix[path[-1]][start]
    return (cost + back, path + [start]) if back is not None else (inf, [])


def _two_opt(matrix, route):
    if not route:
        return inf, []
    best = route[:]
    def cost(r):
        total = 0
        for a, b in zip(r, r[1:]):
            if matrix[a][b] is None:
                return inf
            total += matrix[a][b]
        return total
    improved = True
    while improved:
        improved = False
        for i in range(1, len(best) - 2):
            for j in range(i + 1, len(best) - 1):
                candidate = best[:i] + best[i:j+1][::-1] + best[j+1:]
                if cost(candidate) < cost(best):
                    best, improved = candidate, True
    return cost(best), best


def compare_tsp_strategies(distance_matrix, start=0):
    """
    Compare DFS, BFS and best-first using no incumbent, greedy and 2-opt
    initial tours. Returns a list of result dictionaries.
    """
    n = len(distance_matrix)
    if any(len(row) != n for row in distance_matrix):
        raise ValueError("Distance matrix must be square.")
    if n == 0:
        return []
    if not 0 <= start < n:
        raise ValueError("Invalid starting city.")
    for i in range(n):
        for j in range(n):
            if distance_matrix[i][j] is not None and distance_matrix[i][j] < 0:
                raise ValueError("TSP edge weights must be non-negative.")

    greedy_cost, greedy_route = _greedy_tour(distance_matrix, start)
    two_cost, two_route = _two_opt(distance_matrix, greedy_route)
    incumbents = {
        "none": (inf, []),
        "greedy": (greedy_cost, greedy_route),
        "two_opt": (two_cost, two_route),
    }
    results = []

    for initial_name, (initial_cost, initial_route) in incumbents.items():
        for strategy in ("dfs", "bfs", "best_first"):
            began = perf_counter()
            best_cost, best_route = initial_cost, initial_route[:]
            explored = pruned = 0
            root = (start, [start], 0)
            frontier = []
            counter = 0
            if strategy == "best_first":
                heappush(frontier, (_lower_bound(*root, distance_matrix), counter, root))
            else:
                frontier.append(root)

            while frontier:
                if strategy == "best_first":
                    _, _, state = heappop(frontier)
                elif strategy == "bfs":
                    state = frontier.pop(0)
                else:
                    state = frontier.pop()
                current, path, cost_so_far = state
                explored += 1

                bound = _lower_bound(current, path, cost_so_far, distance_matrix)
                if bound >= best_cost:
                    pruned += 1
                    continue
                if len(path) == n:
                    back = distance_matrix[current][start]
                    if back is not None and cost_so_far + back < best_cost:
                        best_cost, best_route = cost_so_far + back, path + [start]
                    continue

                children = []
                for nxt in range(n):
                    edge = distance_matrix[current][nxt]
                    if nxt not in path and edge is not None:
                        new_state = (nxt, path + [nxt], cost_so_far + edge)
                        new_bound = _lower_bound(*new_state, distance_matrix)
                        if new_bound < best_cost:
                            children.append((new_bound, new_state))
                        else:
                            pruned += 1
                if strategy == "dfs":
                    frontier.extend(state for _, state in children)
                elif strategy == "bfs":
                    frontier.extend(state for _, state in children)
                else:
                    for new_bound, new_state in children:
                        counter += 1
                        heappush(frontier, (new_bound, counter, new_state))

            results.append({
                "initial_bound": initial_name,
                "strategy": strategy,
                "cost": best_cost,
                "route": best_route,
                "nodes_explored": explored,
                "nodes_pruned": pruned,
                "execution_time": perf_counter() - began,
            })
    return results
