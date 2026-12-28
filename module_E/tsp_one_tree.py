"""E2: TSP branch and bound using the symmetric 1-tree lower bound."""
from math import inf
from time import perf_counter


def _mst_cost(vertices, matrix):
    """Prim's MST cost on the selected vertices; inf if disconnected."""
    if len(vertices) <= 1:
        return 0.0
    used = {vertices[0]}
    total = 0.0
    while len(used) < len(vertices):
        choice = None
        best = inf
        for u in used:
            for v in vertices:
                if v not in used and matrix[u][v] is not None:
                    w = matrix[u][v]
                    if w < best:
                        best, choice = w, v
        if choice is None:
            return inf
        total += best
        used.add(choice)
    return total


def one_tree_lower_bound(distance_matrix, depot=0):
    """Return MST(V\\{depot}) plus the two cheapest depot edges."""
    n = len(distance_matrix)
    if n == 0:
        return 0
    if any(len(row) != n for row in distance_matrix):
        raise ValueError("Distance matrix must be square.")
    for i in range(n):
        for j in range(n):
            if distance_matrix[i][j] is not None and distance_matrix[i][j] < 0:
                raise ValueError("TSP edge weights must be non-negative.")
            if distance_matrix[i][j] != distance_matrix[j][i]:
                raise ValueError("1-tree bound requires a symmetric matrix.")
    if not 0 <= depot < n:
        raise ValueError("Invalid depot.")
    if n <= 2:
        if n == 1:
            return 0
        edge = distance_matrix[depot][1 - depot]
        return inf if edge is None else 2 * edge

    rest = [v for v in range(n) if v != depot]
    mst = _mst_cost(rest, distance_matrix)
    depot_edges = sorted(
        distance_matrix[depot][v] for v in rest
        if distance_matrix[depot][v] is not None
    )
    if len(depot_edges) < 2 or mst == inf:
        return inf
    return mst + depot_edges[0] + depot_edges[1]


def tsp_one_tree_branch_and_bound(distance_matrix, start=0):
    """
    Exact symmetric TSP search. Uses a 1-tree root bound and a safe
    completion bound formed from the current path plus an MST completion.
    """
    n = len(distance_matrix)
    began = perf_counter()
    if n == 0:
        return {"cost": 0, "route": [], "nodes_explored": 0,
                "nodes_pruned": 0, "root_bound": 0,
                "bound_gap": 1, "execution_time": 0}
    if any(len(row) != n for row in distance_matrix):
        raise ValueError("Distance matrix must be square.")
    if not 0 <= start < n:
        raise ValueError("Invalid starting city.")
    for i in range(n):
        for j in range(n):
            if distance_matrix[i][j] is not None and distance_matrix[i][j] < 0:
                raise ValueError("TSP edge weights must be non-negative.")
            if distance_matrix[i][j] != distance_matrix[j][i]:
                raise ValueError("1-tree bound requires a symmetric matrix.")
    if n == 1:
        return {"cost": 0, "route": [start, start], "nodes_explored": 1,
                "nodes_pruned": 0, "root_bound": 0, "bound_gap": 1,
                "execution_time": perf_counter() - began}

    root_bound = one_tree_lower_bound(distance_matrix, start)
    best_cost, best_route = inf, []
    explored = pruned = 0
    stack = [(start, [start], 0.0)]

    while stack:
        current, path, cost_so_far = stack.pop()
        explored += 1
        remaining = [v for v in range(n) if v not in path]

        if not remaining:
            back = distance_matrix[current][start]
            if back is not None:
                total = cost_so_far + back
                if total < best_cost:
                    best_cost, best_route = total, path + [start]
            continue

        # Safe lower bound: current path + MST on remaining vertices,
        # cheapest connection from current and cheapest return to depot.
        connector = min(
            (distance_matrix[current][v] for v in remaining
             if distance_matrix[current][v] is not None), default=inf
        )
        return_edge = min(
            (distance_matrix[v][start] for v in remaining
             if distance_matrix[v][start] is not None), default=inf
        )
        mst = _mst_cost(remaining, distance_matrix)
        if cost_so_far + connector + mst + return_edge >= best_cost:
            pruned += 1
            continue

        for nxt in reversed(remaining):
            edge = distance_matrix[current][nxt]
            if edge is not None and cost_so_far + edge < best_cost:
                stack.append((nxt, path + [nxt], cost_so_far + edge))
            elif edge is not None:
                pruned += 1

    gap = (best_cost / root_bound) if root_bound not in (0, inf) and best_cost < inf else None
    return {"cost": best_cost, "route": best_route,
            "nodes_explored": explored, "nodes_pruned": pruned,
            "root_bound": root_bound, "bound_gap": gap,
            "execution_time": perf_counter() - began}
