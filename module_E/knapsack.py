"""E4: 0/1 knapsack branch and bound with fractional relaxation."""
from time import perf_counter
from math import inf


def knapsack_branch_and_bound(weights, values, capacity):
    """
    Maximize 0/1 knapsack value using a fractional upper bound.

    Returns value, selected_items, nodes_explored, nodes_pruned,
    and execution_time.
    """
    if len(weights) != len(values):
        raise ValueError("weights and values must have the same length.")
    if capacity < 0 or any(w < 0 for w in weights):
        raise ValueError("Capacity and weights must be non-negative.")
    if any(v < 0 for v in values):
        raise ValueError("Values must be non-negative.")

    began = perf_counter()
    n = len(weights)
    items = sorted(
        range(n),
        key=lambda i: (-(values[i] / weights[i]) if weights[i] else -inf, i)
    )
    best_value, best_items = 0, []
    explored = pruned = 0

    def upper_bound(level, weight, value):
        if weight > capacity:
            return -inf
        bound = float(value)
        room = capacity - weight
        for pos in range(level, n):
            i = items[pos]
            if weights[i] == 0:
                bound += values[i]
            elif weights[i] <= room:
                room -= weights[i]
                bound += values[i]
            else:
                bound += values[i] * room / weights[i]
                break
        return bound

    def search(level, weight, value, chosen):
        nonlocal best_value, best_items, explored, pruned
        explored += 1
        if upper_bound(level, weight, value) <= best_value:
            pruned += 1
            return
        if level == n:
            if value > best_value:
                best_value, best_items = value, chosen[:]
            return

        i = items[level]
        if weight + weights[i] <= capacity:
            chosen.append(i)
            search(level + 1, weight + weights[i],
                   value + values[i], chosen)
            chosen.pop()
        search(level + 1, weight, value, chosen)

    search(0, 0, 0, [])
    return {"value": best_value, "selected_items": sorted(best_items),
            "nodes_explored": explored, "nodes_pruned": pruned,
            "execution_time": perf_counter() - began}
