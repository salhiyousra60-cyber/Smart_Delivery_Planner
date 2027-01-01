"""Command-line entry point for Smart Delivery Planner."""

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

MODULES = {
    "A": "Sorting, closest-pair search and inversion counting",
    "B": "Greedy algorithms: interval scheduling, MST and fractional knapsack",
    "C": "Dynamic programming: knapsack, shortest paths, edit distance, scheduling and TSP",
    "D": "Delivery-driver assignment, TSP and time-window planning",
    "E": "Branch and Bound: TSP, assignment and knapsack",
    "F": "Randomized algorithms, probabilistic methods and heuristics",
}


def show_overview():
    print("\nSMART DELIVERY PLANNER")
    print("=" * 60)
    print("This repository contains six algorithm modules:")
    for key, description in MODULES.items():
        print(f"  Module {key}: {description}")
    print("\nUseful commands:")
    print("  python main.py --tests")
    print("  python main.py --benchmark C")
    print("  python main.py --benchmark E")
    print("  python main.py --list")
    print("=" * 60)


def run_tests():
    return subprocess.call([sys.executable, "-m", "pytest", "-q"], cwd=ROOT)


def run_benchmark(module):
    if module not in {"A", "C", "E"}:
        print(f"No standardized benchmark entry point is configured for Module {module}.")
        print("Run that module's documented experiment directly, if available.")
        return 2
    module_path = {
        "A": "benchmarks.module_A.benchmark_module_a",
        "C": "benchmarks.module_C.benchmark_module_c",
        "E": "benchmarks.module_E.benchmark_module_e",
    }[module]
    return subprocess.call([sys.executable, "-m", module_path], cwd=ROOT)


def main():
    parser = argparse.ArgumentParser(description="Smart Delivery Planner project launcher")
    parser.add_argument("--list", action="store_true", help="list project modules")
    parser.add_argument("--tests", action="store_true", help="run the complete pytest suite")
    parser.add_argument("--benchmark", choices=["A", "C", "E"],
                        help="run the available module benchmark")
    args = parser.parse_args()

    if args.tests:
        return run_tests()
    if args.benchmark:
        return run_benchmark(args.benchmark)
    show_overview()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
