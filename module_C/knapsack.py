
from functools import lru_cache


def knapsack_bottom_up(weights, values, capacity):
    """
    Solve 0/1 Knapsack using bottom-up dynamic programming.

    Returns:
        maximum_value, selected_item_indices
    """
    if len(weights) != len(values):
        raise ValueError("weights and values must have the same length.")

    if capacity < 0 or any(w < 0 for w in weights):
        raise ValueError("Capacity and weights must be non-negative.")

    n = len(weights)

    # dp[i][c] = maximum value using the first i items
    # with a capacity of c.
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        weight = weights[i - 1]
        value = values[i - 1]

        for c in range(capacity + 1):
            # Option 1: do not take the current item.
            dp[i][c] = dp[i - 1][c]

            # Option 2: take the current item if it fits.
            if weight <= c:
                dp[i][c] = max(
                    dp[i][c],
                    value + dp[i - 1][c - weight]
                )

    # Reconstruct selected items.
    selected_items = []
    c = capacity

    for i in range(n, 0, -1):
        if dp[i][c] != dp[i - 1][c]:
            selected_items.append(i - 1)
            c -= weights[i - 1]

    selected_items.reverse()

    return dp[n][capacity], selected_items


def knapsack_top_down(weights, values, capacity):
    """
    Solve 0/1 Knapsack using recursion and memoization.

    Returns:
        maximum_value, selected_item_indices
    """
    if len(weights) != len(values):
        raise ValueError("weights and values must have the same length.")

    if capacity < 0 or any(w < 0 for w in weights):
        raise ValueError("Capacity and weights must be non-negative.")

    n = len(weights)

    @lru_cache(maxsize=None)
    def solve(i, remaining_capacity):
        if i == n:
            return 0

        # Do not take the current item.
        best = solve(i + 1, remaining_capacity)

        # Take the current item if it fits.
        if weights[i] <= remaining_capacity:
            best = max(
                best,
                values[i] + solve(
                    i + 1,
                    remaining_capacity - weights[i]
                )
            )

        return best

    maximum_value = solve(0, capacity)

    # Reconstruct selected items.
    selected_items = []
    remaining_capacity = capacity

    for i in range(n):
        without_item = solve(i + 1, remaining_capacity)

        if weights[i] <= remaining_capacity:
            with_item = (
                values[i]
                + solve(i + 1, remaining_capacity - weights[i])
            )

            if with_item > without_item:
                selected_items.append(i)
                remaining_capacity -= weights[i]

    return maximum_value, selected_items


def knapsack_1d(weights, values, capacity):
    """
    Memory-optimized 0/1 Knapsack.

    Returns only the maximum value.
    Time: O(nW)
    Space: O(W)
    """
    if len(weights) != len(values):
        raise ValueError("weights and values must have the same length.")

    if capacity < 0 or any(w < 0 for w in weights):
        raise ValueError("Capacity and weights must be non-negative.")

    dp = [0] * (capacity + 1)

    for weight, value in zip(weights, values):
        # Iterate backwards to avoid using an item more than once.
        for c in range(capacity, weight - 1, -1):
            dp[c] = max(
                dp[c],
                value + dp[c - weight]
            )

    return dp[capacity]
