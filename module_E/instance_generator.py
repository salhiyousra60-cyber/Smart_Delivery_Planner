"""Reproducible small symmetric TSP and knapsack instance generators."""
import random


def generate_tsp_instance(n, seed=42, min_weight=1, max_weight=100):
    if n < 1:
        raise ValueError("n must be at least 1.")
    rng = random.Random(seed)
    matrix = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            weight = rng.randint(min_weight, max_weight)
            matrix[i][j] = matrix[j][i] = weight
    return matrix


def generate_knapsack_instance(n, seed=42, max_weight=20, max_value=100):
    if n < 0:
        raise ValueError("n must be non-negative.")
    rng = random.Random(seed)
    weights = [rng.randint(1, max_weight) for _ in range(n)]
    values = [rng.randint(1, max_value) for _ in range(n)]
    capacity = max(1, sum(weights) // 3)
    return weights, values, capacity
