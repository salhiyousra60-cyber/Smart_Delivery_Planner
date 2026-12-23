"""Reproducible Module A benchmarks.

Run from the repository root:
    python -m benchmarks.module_A.benchmark_module_a

The brute-force closest-pair benchmark is deliberately limited to small n.
Large n is used for the O(n log n) implementation and sorting/inversions.
"""
import csv
import math
import random
import statistics
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from module_A.closest_pair import closest_pair_bruteforce, closest_pair_divide_conquer
from module_A.sorting import merge_sort, quick_sort
from module_A.inversions import count_inversions


OUT = ROOT / "reports" / "module_A" / "results"
OUT.mkdir(parents=True, exist_ok=True)
SEED = 20261223


def measure(function, repeats=3):
    function()  # warm-up
    samples = []
    for _ in range(repeats):
        start = time.perf_counter()
        function()
        samples.append(time.perf_counter() - start)
    return statistics.mean(samples), statistics.stdev(samples) if len(samples) > 1 else 0.0


def main():
    rng = random.Random(SEED)
    rows = []

    # Closest pair: quadratic reference only on small instances.
    for n in (100, 250, 500, 1000, 2000):
        points = [(rng.random(), rng.random()) for _ in range(n)]
        mean, sd = measure(lambda: closest_pair_bruteforce(points), repeats=3)
        rows.append(["closest_pair_bruteforce", n, mean, sd, SEED])

    # D&C closest pair scales to larger sizes.
    for n in (1000, 10000, 100000, 1000000):
        points = [(rng.random(), rng.random()) for _ in range(n)]
        mean, sd = measure(lambda: closest_pair_divide_conquer(points), repeats=3)
        rows.append(["closest_pair_divide_conquer", n, mean, sd, SEED])

    # Sorting and inversion counting.
    for n in (1000, 10000, 100000, 1000000):
        values = [rng.randrange(0, n * 10) for _ in range(n)]
        for threshold in (8, 16, 32):
            for name, algorithm in (("merge_sort", merge_sort), ("quick_sort", quick_sort)):
                mean, sd = measure(
                    lambda a=algorithm, v=values, t=threshold: a(v, threshold=t),
                    repeats=3,
                )
                rows.append([f"{name}_threshold_{threshold}", n, mean, sd, SEED])

        # Inversion counting at the same sizes.
        mean, sd = measure(lambda: count_inversions(values), repeats=3)
        rows.append(["count_inversions", n, mean, sd, SEED])

    csv_path = OUT / "module_a_benchmarks.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["algorithm", "n", "mean_seconds", "stdev_seconds", "seed"])
        writer.writerows(rows)

    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Matplotlib is not installed; CSV saved, graphs skipped.")
        print(csv_path)
        return

    # One chart per algorithm family; use log-log axes.
    families = {
        "closest_pair": [r for r in rows if r[0].startswith("closest_pair_")],
        "sorting": [r for r in rows if r[0].startswith(("merge_sort", "quick_sort"))],
        "inversions": [r for r in rows if r[0] == "count_inversions"],
    }

    for family, family_rows in families.items():
        plt.figure()
        names = sorted({r[0] for r in family_rows})
        for name in names:
            subset = sorted((r for r in family_rows if r[0] == name), key=lambda r: r[1])
            plt.plot([r[1] for r in subset], [r[2] for r in subset], marker="o", label=name)
        plt.xscale("log")
        plt.yscale("log")
        plt.xlabel("Input size n (items)")
        plt.ylabel("Mean execution time (seconds)")
        plt.title(f"Module A: {family.replace('_', ' ').title()} benchmark")
        plt.grid(True, which="both", linestyle=":")
        plt.legend(fontsize="small")
        plt.tight_layout()
        plt.savefig(OUT / f"{family}_loglog.png", dpi=160)
        plt.close()

    print(f"Benchmark data and graphs saved in: {OUT}")


if __name__ == "__main__":
    main()
