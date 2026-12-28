
import csv
import random
import sys
import time
from pathlib import Path

# Add project root to Python's import path.
ROOT = Path(__file__).resolve().parents[2]

if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from module_C.knapsack import (
    knapsack_bottom_up,
    knapsack_top_down,
    knapsack_1d
)

from module_C.shortest_paths import (
    floyd_warshall,
    repeated_dijkstra
)

from module_C.edit_distance import (
    levenshtein_distance,
    load_addresses_from_csv,
    find_duplicate_addresses
)

from module_C.weighted_interval import weighted_interval_scheduling

from module_C.tsp import held_karp_tsp


REPORT_DIR = ROOT / "reports" / "module_C"
DATA_FILE = ROOT / "data" / "module_C" / "noisy_addresses.csv"


def measure(function, *args):
    """Measure execution time in seconds."""
    start = time.perf_counter()
    result = function(*args)
    elapsed = time.perf_counter() - start

    return result, elapsed


def save_csv(filename, rows, fieldnames):
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = REPORT_DIR / filename

    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Saved: {output_file}")


def benchmark_knapsack():
    print("\n--- C1: Knapsack Benchmark ---")

    weights = [2, 3, 4, 5, 6, 7, 8, 9]
    values = [3, 4, 5, 6, 7, 8, 9, 10]
    capacity = 25

    algorithms = [
        ("Bottom-up", knapsack_bottom_up),
        ("Top-down", knapsack_top_down),
        ("1D optimized", knapsack_1d)
    ]

    rows = []

    for name, algorithm in algorithms:
        result, elapsed = measure(
            algorithm, weights, values, capacity
        )

        maximum_value = result[0] if isinstance(result, tuple) else result

        rows.append({
            "algorithm": name,
            "maximum_value": maximum_value,
            "time_seconds": elapsed
        })

        print(f"{name}: value={maximum_value}, time={elapsed:.8f}s")

    save_csv(
        "knapsack_benchmark.csv",
        rows,
        ["algorithm", "maximum_value", "time_seconds"]
    )


def generate_graph(n, density, seed=42):
    """Generate a connected undirected weighted graph."""
    rng = random.Random(seed + n)

    matrix = [[None] * n for _ in range(n)]
    graph = {i: [] for i in range(n)}

    for i in range(n):
        matrix[i][i] = 0

    # First create a connected chain.
    for i in range(n - 1):
        weight = rng.randint(1, 20)

        matrix[i][i + 1] = weight
        matrix[i + 1][i] = weight

        graph[i].append((i + 1, weight))
        graph[i + 1].append((i, weight))

    # Add extra edges according to the requested density.
    for i in range(n):
        for j in range(i + 2, n):
            if rng.random() < density:
                weight = rng.randint(1, 20)

                matrix[i][j] = weight
                matrix[j][i] = weight

                graph[i].append((j, weight))
                graph[j].append((i, weight))

    return matrix, graph


def benchmark_shortest_paths():
    print("\n--- C2: Floyd-Warshall vs Repeated Dijkstra ---")

    rows = []

    graph_sizes = [10, 20, 30, 40]
    densities = [0.10, 0.50, 0.90]

    for density in densities:
        for n in graph_sizes:

            matrix, graph = generate_graph(n, density)

            _, floyd_time = measure(
                floyd_warshall, matrix
            )

            _, dijkstra_time = measure(
                repeated_dijkstra, graph
            )

            rows.append({
                "vertices": n,
                "density": density,
                "floyd_warshall_seconds": floyd_time,
                "repeated_dijkstra_seconds": dijkstra_time
            })

            print(
                f"V={n}, density={density}: "
                f"Floyd={floyd_time:.6f}s, "
                f"Repeated Dijkstra={dijkstra_time:.6f}s"
            )

    save_csv(
        "shortest_paths_benchmark.csv",
        rows,
        [
            "vertices",
            "density",
            "floyd_warshall_seconds",
            "repeated_dijkstra_seconds"
        ]
    )


def benchmark_edit_distance():
    print("\n--- C3: Levenshtein Benchmark ---")

    addresses = load_addresses_from_csv(DATA_FILE)

    rows = []

    for i in range(len(addresses) - 1):
        first = addresses[i]
        second = addresses[i + 1]

        distance, elapsed = measure(
            levenshtein_distance,
            first,
            second
        )

        rows.append({
            "address_1": first,
            "address_2": second,
            "distance": distance,
            "time_seconds": elapsed
        })

    duplicates, duplicate_time = measure(
        find_duplicate_addresses,
        addresses,
        2
    )

    save_csv(
        "edit_distance_benchmark.csv",
        rows,
        [
            "address_1",
            "address_2",
            "distance",
            "time_seconds"
        ]
    )

    print(f"Addresses loaded: {len(addresses)}")
    print(f"Potential duplicate pairs: {len(duplicates)}")
    print(f"Duplicate detection time: {duplicate_time:.8f}s")


def benchmark_weighted_interval():
    print("\n--- C4: Weighted Interval Benchmark ---")

    rng = random.Random(42)

    jobs = []

    for _ in range(1000):
        start = rng.randint(0, 500)
        duration = rng.randint(1, 20)

        jobs.append({
            "start": start,
            "finish": start + duration,
            "value": rng.randint(10, 100)
        })

    (value, selected), elapsed = measure(
        weighted_interval_scheduling,
        jobs
    )

    rows = [{
        "number_of_jobs": len(jobs),
        "maximum_value": value,
        "selected_jobs": len(selected),
        "time_seconds": elapsed
    }]

    save_csv(
        "weighted_interval_benchmark.csv",
        rows,
        [
            "number_of_jobs",
            "maximum_value",
            "selected_jobs",
            "time_seconds"
        ]
    )

    print(
        f"Jobs={len(jobs)}, maximum value={value}, "
        f"selected={len(selected)}, time={elapsed:.8f}s"
    )


def benchmark_tsp():
    print("\n--- C5: Held-Karp TSP Benchmark ---")

    rng = random.Random(42)

    rows = []

    # Small sizes first because Held-Karp is exponential.
    for n in [8, 10, 12, 14]:

        matrix = [[0] * n for _ in range(n)]

        for i in range(n):
            for j in range(i + 1, n):
                weight = rng.randint(1, 100)
                matrix[i][j] = weight
                matrix[j][i] = weight

        (cost, route), elapsed = measure(
            held_karp_tsp, matrix
        )

        rows.append({
            "cities": n,
            "minimum_cost": cost,
            "time_seconds": elapsed
        })

        print(
            f"Cities={n}, cost={cost}, time={elapsed:.6f}s"
        )

    save_csv(
        "tsp_benchmark.csv",
        rows,
        ["cities", "minimum_cost", "time_seconds"]
    )


def main():
    print("====================================")
    print(" MODULE C - PERFORMANCE BENCHMARKS")
    print("====================================")

    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_FILE}"
        )

    benchmark_knapsack()
    benchmark_shortest_paths()
    benchmark_edit_distance()
    benchmark_weighted_interval()
    benchmark_tsp()

    print("\nAll Module C benchmarks completed.")


if __name__ == "__main__":
    main()
