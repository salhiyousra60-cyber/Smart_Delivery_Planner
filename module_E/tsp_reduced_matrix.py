"""E1: TSP branch and bound using reduced cost matrices."""
from copy import deepcopy
from math import inf, isfinite
from time import perf_counter


def _validate_matrix(matrix, start):
    n = len(matrix)
    if n == 0:
        return 0
    if any(len(row) != n for row in matrix):
        raise ValueError("Distance matrix must be square.")
    if not 0 <= start < n:
        raise ValueError("Invalid starting city.")
    for i in range(n):
        for j in range(n):
            value = matrix[i][j]
            if value is not None and value < 0:
                raise ValueError("TSP edge weights must be non-negative.")
    return n


def _reduce_matrix(matrix):
    """Reduce rows and columns; return the added reduction cost."""
    n = len(matrix)
    reduction = 0.0

    for i in range(n):
        finite = [x for x in matrix[i] if isfinite(x)]
        if finite:
            m = min(finite)
            if m > 0:
                reduction += m
                for j in range(n):
                    if isfinite(matrix[i][j]):
                        matrix[i][j] -= m

    for j in range(n):
        finite = [matrix[i][j] for i in range(n) if isfinite(matrix[i][j])]
        if finite:
            m = min(finite)
            if m > 0:
                reduction += m
                for i in range(n):
                    if isfinite(matrix[i][j]):
                        matrix[i][j] -= m

    return reduction


def tsp_branch_and_bound(distance_matrix, start=0):
    """
    Exact TSP using Little-style reduced cost matrix bounds.

    Returns a dictionary with cost, route, nodes_explored, nodes_pruned,
    lower_bound_at_root, and execution_time.
    None denotes a missing edge. For n=1, the tour is [start, start].
    """
    n = _validate_matrix(distance_matrix, start)
    began = perf_counter()
    if n == 0:
        return {"cost": 0, "route": [], "nodes_explored": 0,
                "nodes_pruned": 0, "lower_bound_at_root": 0,
                "execution_time": perf_counter() - began}
    if n == 1:
        return {"cost": 0, "route": [start, start], "nodes_explored": 1,
                "nodes_pruned": 0, "lower_bound_at_root": 0,
                "execution_time": perf_counter() - began}

    original = [[inf if x is None else float(x) for x in row]
                for row in distance_matrix]
    for i in range(n):
        original[i][i] = inf

    matrix = deepcopy(original)
    root_reduction = _reduce_matrix(matrix)
    best_cost, best_route = inf, []
    explored = pruned = 0

    # Stack states: current city, path, reduced matrix, accumulated bound.
    stack = [(start, [start], matrix, root_reduction)]

    while stack:
        current, path, current_matrix, bound = stack.pop()
        explored += 1

        if bound >= best_cost:
            pruned += 1
            continue

        if len(path) == n:
            edge = original[current][start]
            if isfinite(edge):
                total = _path_cost(path, original) + edge
                if total < best_cost:
                    best_cost = total
                    best_route = path + [start]
            continue

        candidates = []
        for nxt in range(n):
            if nxt in path or not isfinite(original[current][nxt]):
                continue

            edge_reduced = current_matrix[current][nxt]
            if not isfinite(edge_reduced):
                continue

            child = deepcopy(current_matrix)
            child_bound = bound + edge_reduced

            # Once current -> nxt is selected, current's row and nxt's column
            # cannot be used again.
            for j in range(n):
                child[current][j] = inf
            for i in range(n):
                child[i][nxt] = inf

            # Do not close the tour before all vertices are visited.
            if len(path) + 1 < n:
                child[nxt][start] = inf

            extra = _reduce_matrix(child)
            child_bound += extra

            if child_bound < best_cost:
                candidates.append((nxt, path + [nxt], child, child_bound))
            else:
                pruned += 1

        # Reverse push gives deterministic ascending-city exploration.
        for state in reversed(candidates):
            stack.append(state)

    return {
        "cost": best_cost,
        "route": best_route,
        "nodes_explored": explored,
        "nodes_pruned": pruned,
        "lower_bound_at_root": root_reduction,
        "execution_time": perf_counter() - began,
    }


def _path_cost(path, matrix):
    return sum(matrix[a][b] for a, b in zip(path, path[1:]))
