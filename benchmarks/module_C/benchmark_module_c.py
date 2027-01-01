"""Reproducible Module C benchmarks with repeated timings and graphs.

Run from the repository root:
    python -m benchmarks.module_C.benchmark_module_c
"""

import csv
import math
import random
import statistics
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from module_C.knapsack import knapsack_bottom_up, knapsack_top_down, knapsack_1d
from module_C.shortest_paths import floyd_warshall, repeated_dijkstra
from module_C.edit_distance import (
    levenshtein_distance,
    load_addresses_from_csv,
    find_duplicate_addresses,
)
from module_C.weighted_interval import weighted_interval_scheduling
from module_C.tsp import held_karp_tsp

REPORT_DIR = ROOT / "reports" / "module_C"
DATA_FILE = ROOT / "data" / "module_C" / "noisy_addresses.csv"
SEED = 20270101
WARMUPS = 1
REPEATS = 5


def timed_call(function, *args):
    start = time.perf_counter()
    result = function(*args)
    return result, time.perf_counter() - start


def measure_repeated(function, args, warmups=WARMUPS, repeats=REPEATS):
    """Return result plus mean, median, population stdev and raw timings."""
    for _ in range(warmups):
        function(*args)

    timings = []
    result = None
    for _ in range(repeats):
        result, elapsed = timed_call(function, *args)
        timings.append(elapsed)

    return result, {
        "mean_seconds": statistics.mean(timings),
        "median_seconds": statistics.median(timings),
        "stdev_seconds": statistics.pstdev(timings),
        "min_seconds": min(timings),
        "max_seconds": max(timings),
        "repeats": repeats,
    }


def save_csv(filename, rows):
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    if not rows:
        return
    path = REPORT_DIR / filename
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {path.relative_to(ROOT)}")


def save_plot(filename, title, x_label, y_label, series, log_x=False, log_y=False):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(8, 5))
    for label, xs, ys in series:
        ax.plot(xs, ys, marker="o", linewidth=2, label=label)
    if log_x:
        ax.set_xscale("log", base=2)
    if log_y:
        ax.set_yscale("log")
    ax.set_title(title)
    ax.set_xlabel(x_label)
    ax.set_ylabel(y_label)
    ax.grid(True, which="both", linestyle="--", alpha=0.4)
    ax.legend()
    fig.tight_layout()
    output = REPORT_DIR / filename
    fig.savefig(output, dpi=160)
    plt.close(fig)
    print(f"Saved {output.relative_to(ROOT)}")


def benchmark_knapsack():
    print("\n[C1] 0/1 Knapsack: item count scaling")
    rng = random.Random(SEED)
    rows = []
    series = {"Bottom-up": ([], []), "Top-down": ([], []), "1D optimized": ([], [])}
    algorithms = [
        ("Bottom-up", knapsack_bottom_up),
        ("Top-down", knapsack_top_down),
        ("1D optimized", knapsack_1d),
    ]

    for n in [20, 40, 60, 80, 100, 120]:
        weights = [rng.randint(1, 30) for _ in range(n)]
        values = [rng.randint(5, 100) for _ in range(n)]
        capacity = max(30, sum(weights) // 3)
        expected = None
        for name, algorithm in algorithms:
            result, stats = measure_repeated(algorithm, (weights, values, capacity))
            maximum = result[0] if isinstance(result, tuple) else result
            if expected is None:
                expected = maximum
            elif maximum != expected:
                raise AssertionError(f"Knapsack implementations disagree for n={n}")
            rows.append({"items": n, "capacity": capacity, "algorithm": name,
                         "maximum_value": maximum, **stats})
            series[name][0].append(n)
            series[name][1].append(stats["mean_seconds"])
            print(f"n={n:3d} {name:14s} mean={stats['mean_seconds']:.6f}s")

    save_csv("knapsack_benchmark.csv", rows)
    save_plot("knapsack_runtime.png", "Knapsack runtime vs number of items",
              "Number of items", "Mean execution time (seconds)",
              [(k, *v) for k, v in series.items()], log_y=True)


def generate_connected_graph(n, target_density, seed):
    """Create a connected undirected graph and matching matrix/list forms."""
    rng = random.Random(seed)
    possible_edges = n * (n - 1) // 2
    target_edges = max(n - 1, round(target_density * possible_edges))
    edges = {(i, i + 1) for i in range(n - 1)}
    candidates = [(i, j) for i in range(n) for j in range(i + 1, n)
                  if (i, j) not in edges]
    rng.shuffle(candidates)
    for edge in candidates[:max(0, target_edges - len(edges))]:
        edges.add(edge)

    matrix = [[0 if i == j else None for j in range(n)] for i in range(n)]
    graph = {i: [] for i in range(n)}
    for i, j in edges:
        weight = rng.randint(1, 30)
        matrix[i][j] = matrix[j][i] = weight
        graph[i].append((j, weight))
        graph[j].append((i, weight))
    actual_density = len(edges) / possible_edges if possible_edges else 0
    return matrix, graph, actual_density


def benchmark_shortest_paths():
    print("\n[C2] Floyd-Warshall vs repeated Dijkstra")
    rows = []
    series = {}
    for density in [0.10, 0.50, 0.90]:
        label = f"Density {density:.0%}"
        series[label] = ([], [], [])
        for n in [10, 20, 40, 60, 80]:
            matrix, graph, actual_density = generate_connected_graph(
                n, density, SEED + n + int(density * 1000))
            fw_result, fw = measure_repeated(floyd_warshall, (matrix,))
            dj_result, dj = measure_repeated(repeated_dijkstra, (graph,))
            # Verify the two implementations compute the same all-pairs distances.
            fw_distances = fw_result[0]
            for source in range(n):
                for target in range(n):
                    if not math.isclose(fw_distances[source][target],
                                        dj_result[source][target], rel_tol=1e-9, abs_tol=1e-9):
                        raise AssertionError("Shortest-path implementations disagree")
            rows.append({"vertices": n, "requested_density": density,
                         "actual_density": actual_density,
                         "floyd_warshall_mean_seconds": fw["mean_seconds"],
                         "floyd_warshall_stdev_seconds": fw["stdev_seconds"],
                         "repeated_dijkstra_mean_seconds": dj["mean_seconds"],
                         "repeated_dijkstra_stdev_seconds": dj["stdev_seconds"],
                         "repeats": REPEATS})
            series[label][0].append(n)
            series[label][1].append(fw["mean_seconds"])
            series[label][2].append(dj["mean_seconds"])
            print(f"V={n:2d}, density={actual_density:.2f}: FW={fw['mean_seconds']:.6f}s, "
                  f"Dijkstra={dj['mean_seconds']:.6f}s")

    save_csv("shortest_paths_benchmark.csv", rows)
    for density_label, values in series.items():
        save_plot(f"shortest_paths_{density_label.split()[-1]}.png",
                  f"All-pairs shortest paths ({density_label.lower()})",
                  "Number of vertices", "Mean execution time (seconds)",
                  [("Floyd-Warshall", values[0], values[1]),
                   ("Repeated Dijkstra", values[0], values[2])], log_y=True)


def benchmark_edit_distance():
    print("\n[C3] Levenshtein distance: string-length scaling and real addresses")
    rng = random.Random(SEED)
    rows = []
    lengths = [16, 32, 64, 128, 256, 512]
    for length in lengths:
        alphabet = "abcdefghijklmnopqrstuvwxyz0123456789 "
        first = "".join(rng.choice(alphabet) for _ in range(length))
        second = first[:length // 2] + "X" + first[length // 2 + 1:]
        distance, stats = measure_repeated(levenshtein_distance, (first, second))
        rows.append({"test_type": "synthetic_length", "string_length_1": len(first),
                     "string_length_2": len(second), "distance": distance, **stats})
        print(f"length={length:3d}: mean={stats['mean_seconds']:.6f}s")

    if DATA_FILE.exists():
        addresses = load_addresses_from_csv(DATA_FILE)
        duplicate_pairs, duplicate_stats = measure_repeated(
            find_duplicate_addresses, (addresses, 2))
        save_csv("address_duplicate_detection.csv", [{
            "dataset": DATA_FILE.name, "number_of_addresses": len(addresses),
            "threshold": 2, "potential_duplicate_pairs": len(duplicate_pairs),
            **duplicate_stats,
        }])
        for i in range(len(addresses) - 1):
            distance, stats = measure_repeated(
                levenshtein_distance, (addresses[i], addresses[i + 1]))
            rows.append({"test_type": "real_address_pair", "string_length_1": len(addresses[i]),
                         "string_length_2": len(addresses[i + 1]), "distance": distance,
                         **stats})
    save_csv("edit_distance_benchmark.csv", rows)
    synthetic = [r for r in rows if r["test_type"] == "synthetic_length"]
    save_plot("edit_distance_runtime.png", "Levenshtein runtime vs string length",
              "Length of each string (characters)", "Mean execution time (seconds)",
              [("Levenshtein distance", [r["string_length_1"] for r in synthetic],
                [r["mean_seconds"] for r in synthetic])], log_x=True, log_y=True)


def benchmark_weighted_interval():
    print("\n[C4] Weighted interval scheduling: job-count scaling")
    rows = []
    series = ([], [])
    for n in [100, 500, 1000, 2000, 4000, 8000]:
        rng = random.Random(SEED + n)
        jobs = []
        for _ in range(n):
            start = rng.randint(0, n * 2)
            jobs.append({"start": start, "finish": start + rng.randint(1, 30),
                         "value": rng.randint(10, 100)})
        (value, selected), stats = measure_repeated(weighted_interval_scheduling, (jobs,))
        rows.append({"number_of_jobs": n, "maximum_value": value,
                     "selected_jobs": len(selected), **stats})
        series[0].append(n)
        series[1].append(stats["mean_seconds"])
        print(f"jobs={n:4d}: mean={stats['mean_seconds']:.6f}s")
    save_csv("weighted_interval_benchmark.csv", rows)
    save_plot("weighted_interval_runtime.png", "Weighted interval scheduling runtime",
              "Number of jobs", "Mean execution time (seconds)",
              [("Weighted interval scheduling", *series)], log_x=True, log_y=True)


def benchmark_tsp():
    print("\n[C5] Held-Karp TSP: city-count scaling")
    rows = []
    series = ([], [])
    for n in [8, 10, 12, 14, 16]:
        rng = random.Random(SEED + n)
        matrix = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j] = matrix[j][i] = rng.randint(1, 100)
        (cost, route), stats = measure_repeated(held_karp_tsp, (matrix,))
        if not route or not math.isfinite(cost):
            raise AssertionError(f"TSP failed to find a tour for n={n}")
        rows.append({"cities": n, "minimum_cost": cost,
                     "route_length": len(route), **stats})
        series[0].append(n)
        series[1].append(stats["mean_seconds"])
        print(f"cities={n:2d}: mean={stats['mean_seconds']:.6f}s")
    save_csv("tsp_benchmark.csv", rows)
    save_plot("tsp_runtime.png", "Held-Karp TSP runtime vs number of cities",
              "Number of cities", "Mean execution time (seconds)",
              [("Held-Karp", *series)], log_y=True)


def main():
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    print("=" * 55)
    print("MODULE C — REPEATED PERFORMANCE BENCHMARKS")
    print(f"Warm-ups: {WARMUPS} | Measured runs: {REPEATS} | Seed: {SEED}")
    print("=" * 55)
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Missing address dataset: {DATA_FILE}")
    benchmark_knapsack()
    benchmark_shortest_paths()
    benchmark_edit_distance()
    benchmark_weighted_interval()
    benchmark_tsp()
    print("\nModule C benchmark suite completed. CSV files and graphs are in reports/module_C/.")


if __name__ == "__main__":
    main()
