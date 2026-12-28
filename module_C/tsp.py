
from array import array
import math


def held_karp_tsp(distance_matrix, start=0):
    """
    Solve the Traveling Salesperson Problem using Held-Karp DP.

    distance_matrix:
        Square matrix where None represents no direct edge.

    Returns:
        minimum_cost, optimal_route

    The route includes the starting city at both ends.
    Supports up to 20 cities.
    """
    n = len(distance_matrix)

    if n == 0:
        return 0, []

    if n > 20:
        raise ValueError("Held-Karp implementation supports at most 20 cities.")

    if any(len(row) != n for row in distance_matrix):
        raise ValueError("Distance matrix must be square.")

    if not 0 <= start < n:
        raise ValueError("Invalid starting city.")

    if n == 1:
        return 0, [start, start]

    # Validate edge weights.
    for i in range(n):
        for j in range(n):
            weight = distance_matrix[i][j]

            if weight is not None and weight < 0:
                raise ValueError("TSP edge weights must be non-negative.")

    # Map city numbers to compact bit positions.
    cities = [city for city in range(n) if city != start]
    k = len(cities)

    total_masks = 1 << k
    total_cells = total_masks * k

    # dp[mask, last] = minimum cost to start at start,
    # visit cities in mask, and finish at last.
    dp = array("d", [math.inf]) * total_cells

    # parent[mask, last] stores the previous city position.
    parent = array("b", [-1]) * total_cells

    def index(mask, last):
        return mask * k + last

    # Base cases: travel directly from start to each city.
    for j in range(k):
        city = cities[j]
        weight = distance_matrix[start][city]

        if weight is not None:
            mask = 1 << j
            dp[index(mask, j)] = weight

    # Build solutions for larger subsets.
    for mask in range(1, total_masks):

        for last in range(k):

            last_bit = 1 << last

            if not mask & last_bit:
                continue

            previous_mask = mask ^ last_bit

            if previous_mask == 0:
                continue

            last_city = cities[last]
            best_cost = math.inf
            best_previous = -1

            # Try every possible previous city.
            for previous in range(k):

                if not previous_mask & (1 << previous):
                    continue

                previous_city = cities[previous]
                edge = distance_matrix[previous_city][last_city]

                if edge is None:
                    continue

                previous_cost = dp[
                    index(previous_mask, previous)
                ]

                candidate = previous_cost + edge

                if candidate < best_cost:
                    best_cost = candidate
                    best_previous = previous

            dp[index(mask, last)] = best_cost
            parent[index(mask, last)] = best_previous

    # Find the best complete tour, including return to start.
    full_mask = total_masks - 1
    minimum_cost = math.inf
    best_last = -1

    for last in range(k):
        last_city = cities[last]
        return_edge = distance_matrix[last_city][start]

        if return_edge is None:
            continue

        candidate = (
            dp[index(full_mask, last)] + return_edge
        )

        if candidate < minimum_cost:
            minimum_cost = candidate
            best_last = last

    if best_last == -1 or math.isinf(minimum_cost):
        return math.inf, []

    # Reconstruct the optimal route.
    route = []
    mask = full_mask
    last = best_last

    while last != -1:
        route.append(cities[last])

        previous = parent[index(mask, last)]

        mask ^= 1 << last
        last = previous

    route.reverse()

    optimal_route = [start] + route + [start]

    return minimum_cost, optimal_route
