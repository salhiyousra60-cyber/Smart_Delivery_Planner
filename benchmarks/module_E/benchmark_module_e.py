"""Reproducible CSV and graph benchmark for Module E."""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from module_E.instance_generator import generate_tsp_instance
from module_E.tsp_reduced_matrix import tsp_branch_and_bound
from module_E.tsp_one_tree import tsp_one_tree_branch_and_bound
from module_E.strategies import compare_tsp_strategies


def run_benchmarks(output_dir="reports/module_E", sizes=(4, 5, 6, 7, 8), seed=42):
    output = ROOT / output_dir
    output.mkdir(parents=True, exist_ok=True)
    rows = []
    for n in sizes:
        matrix = generate_tsp_instance(n, seed=seed + n)
        for name, function in (
            ("E1_reduced_matrix", tsp_branch_and_bound),
            ("E2_one_tree", tsp_one_tree_branch_and_bound),
        ):
            result = function(matrix)
            rows.append({
                "n": n, "algorithm": name, "cost": result["cost"],
                "nodes_explored": result["nodes_explored"],
                "nodes_pruned": result["nodes_pruned"],
                "execution_time": result["execution_time"],
            })
        for result in compare_tsp_strategies(matrix):
            rows.append({
                "n": n,
                "algorithm": result["strategy"] + "_" + result["initial_bound"],
                "cost": result["cost"],
                "nodes_explored": result["nodes_explored"],
                "nodes_pruned": result["nodes_pruned"],
                "execution_time": result["execution_time"],
            })

    csv_path = output / "module_e_benchmarks.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    try:
        import matplotlib.pyplot as plt
        algorithms = sorted({row["algorithm"] for row in rows})
        for metric, ylabel, filename in (
            ("nodes_explored", "Nodes explored", "nodes_explored.png"),
            ("execution_time", "Execution time (seconds)", "execution_time.png"),
        ):
            plt.figure()
            for algorithm in algorithms:
                subset = [r for r in rows if r["algorithm"] == algorithm]
                plt.plot([r["n"] for r in subset],
                         [r[metric] for r in subset], marker="o",
                         label=algorithm)
            plt.xlabel("Number of cities (n)")
            plt.ylabel(ylabel)
            plt.title("Module E: " + ylabel)
            plt.legend(fontsize="small")
            plt.grid(True)
            plt.tight_layout()
            plt.savefig(output / filename)
            plt.close()
    except ImportError:
        print("matplotlib not installed; CSV created without graphs.")

    return csv_path


if __name__ == "__main__":
    print(run_benchmarks())
