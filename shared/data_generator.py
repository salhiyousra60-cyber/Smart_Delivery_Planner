"""Deterministic synthetic-data generators for experiments and tests."""

import random


def generate_knapsack_instance(number_of_items, seed=42,
                               min_weight=1, max_weight=30,
                               min_value=5, max_value=100,
                               capacity_ratio=1 / 3):
    if number_of_items < 0:
        raise ValueError("number_of_items must be non-negative")
    if min_weight < 1 or max_weight < min_weight:
        raise ValueError("Invalid weight range")
    if min_value < 0 or max_value < min_value:
        raise ValueError("Invalid value range")
    if not 0 < capacity_ratio <= 1:
        raise ValueError("capacity_ratio must be in (0, 1]")
    rng = random.Random(seed)
    weights = [rng.randint(min_weight, max_weight) for _ in range(number_of_items)]
    values = [rng.randint(min_value, max_value) for _ in range(number_of_items)]
    capacity = max(1, int(sum(weights) * capacity_ratio)) if weights else 0
    return weights, values, capacity


def generate_weighted_jobs(number_of_jobs, seed=42,
                            horizon=None, max_duration=30,
                            min_value=10, max_value=100):
    if number_of_jobs < 0 or max_duration < 1:
        raise ValueError("Invalid number of jobs or duration")
    rng = random.Random(seed)
    horizon = horizon if horizon is not None else max(1, number_of_jobs * 2)
    if horizon < 1:
        raise ValueError("horizon must be positive")
    jobs = []
    for _ in range(number_of_jobs):
        start = rng.randint(0, horizon)
        jobs.append({
            "start": start,
            "finish": start + rng.randint(1, max_duration),
            "value": rng.randint(min_value, max_value),
        })
    return jobs


def generate_connected_weighted_graph(number_of_vertices, density=0.2, seed=42,
                                       min_weight=1, max_weight=30):
    """Return (adjacency_matrix, adjacency_list, actual_density).

    The graph is undirected and connected. Matrix uses None for missing edges.
    """
    n = number_of_vertices
    if n < 1:
        raise ValueError("number_of_vertices must be at least 1")
    if not 0 <= density <= 1:
        raise ValueError("density must be between 0 and 1")
    rng = random.Random(seed)
    possible = n * (n - 1) // 2
    target = max(n - 1, round(density * possible)) if n > 1 else 0
    edges = {(i, i + 1) for i in range(n - 1)}
    candidates = [(i, j) for i in range(n) for j in range(i + 1, n)
                  if (i, j) not in edges]
    rng.shuffle(candidates)
    edges.update(candidates[:max(0, target - len(edges))])
    matrix = [[0 if i == j else None for j in range(n)] for i in range(n)]
    adjacency = {i: [] for i in range(n)}
    for i, j in edges:
        weight = rng.randint(min_weight, max_weight)
        matrix[i][j] = matrix[j][i] = weight
        adjacency[i].append((j, weight))
        adjacency[j].append((i, weight))
    actual = len(edges) / possible if possible else 0.0
    return matrix, adjacency, actual


def generate_tsp_instance(number_of_cities, seed=42,
                          min_weight=1, max_weight=100):
    if number_of_cities < 1:
        raise ValueError("number_of_cities must be at least 1")
    rng = random.Random(seed)
    matrix = [[0] * number_of_cities for _ in range(number_of_cities)]
    for i in range(number_of_cities):
        for j in range(i + 1, number_of_cities):
            matrix[i][j] = matrix[j][i] = rng.randint(min_weight, max_weight)
    return matrix
