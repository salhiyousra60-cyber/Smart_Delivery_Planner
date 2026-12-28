"""E3: Exact assignment using branch and bound."""
from math import inf
from time import perf_counter


def assignment_branch_and_bound(cost_matrix):
    """
    Minimize one-to-one row/column assignment.

    Returns cost, assignment (column for each row), nodes_explored,
    nodes_pruned and execution_time. None means a forbidden assignment.
    """
    n = len(cost_matrix)
    if any(len(row) != n for row in cost_matrix):
        raise ValueError("Cost matrix must be square.")
    for row in cost_matrix:
        for value in row:
            if value is not None and value < 0:
                raise ValueError("Costs must be non-negative.")
    began = perf_counter()
    if n == 0:
        return {"cost": 0, "assignment": [], "nodes_explored": 0,
                "nodes_pruned": 0, "execution_time": 0}

    best_cost, best_assignment = inf, []
    explored = pruned = 0

    def lower_bound(row_index, used, current):
        bound = current
        for r in range(row_index, n):
            choices = [cost_matrix[r][c] for c in range(n)
                       if c not in used and cost_matrix[r][c] is not None]
            if not choices:
                return inf
            bound += min(choices)
        return bound

    def search(row_index, used, assignment, current):
        nonlocal best_cost, best_assignment, explored, pruned
        explored += 1
        bound = lower_bound(row_index, used, current)
        if bound >= best_cost:
            pruned += 1
            return
        if row_index == n:
            best_cost, best_assignment = current, assignment[:]
            return

        options = sorted(
            ((cost_matrix[row_index][c], c) for c in range(n)
             if c not in used and cost_matrix[row_index][c] is not None)
        )
        for value, col in options:
            used.add(col)
            assignment.append(col)
            search(row_index + 1, used, assignment, current + value)
            assignment.pop()
            used.remove(col)

    search(0, set(), [], 0)
    return {"cost": best_cost, "assignment": best_assignment,
            "nodes_explored": explored, "nodes_pruned": pruned,
            "execution_time": perf_counter() - began}
