# Smart Delivery Planner

A Python project that studies algorithms used in delivery planning, including sorting, route optimization, scheduling, resource allocation, exact optimization, and randomized methods.

## Project modules

| Module | Main topics | Folder |
|---|---|---|
| A | Sorting, closest pair, inversion counting | `module_A/` |
| B | Greedy methods, interval scheduling, minimum spanning trees, fractional knapsack | `module_B/` |
| C | Dynamic programming: 0/1 knapsack, all-pairs shortest paths, edit distance, weighted interval scheduling, Held-Karp TSP | `module_C/` |
| D | Driver-zone assignment, TSP and time-window planning | `module_D/` |
| E | Branch and Bound for TSP, assignment and 0/1 knapsack; search strategies | `module_E/` |
| F | Randomized algorithms, Monte Carlo simulation, Bloom filters, Markov chains and heuristics | `module_F/` |

Each module contains its own implementation. Module-specific documentation and tests are kept in the corresponding module folder where available.

## Requirements

- Python 3.10 or newer
- `pytest` for tests
- `matplotlib` for benchmark graphs

Install dependencies from the repository root:

```bash
python -m pip install -r requirements.txt
```

## Run the project

The root launcher displays the module overview:

```bash
python main.py
```

List modules:

```bash
python main.py --list
```

Run all automated tests:

```bash
python -m pytest -q
```

Or use the launcher:

```bash
python main.py --tests
```

## Run benchmarks

Available benchmark entry points:

```bash
python -m benchmarks.module_A.benchmark_module_a
python -m benchmarks.module_C.benchmark_module_c
python -m benchmarks.module_E.benchmark_module_e
```

The Module C benchmark performs one warm-up and five measured runs per configuration. It reports mean, median, standard deviation, minimum and maximum execution times. Its CSV results and generated PNG graphs are saved in `reports/module_C/`.

Module C benchmark command:

```bash
python main.py --benchmark C
```

Module E benchmark command:

```bash
python main.py --benchmark E
```

Run a module's tests individually, for example:

```bash
python -m pytest module_C/tests -q
python -m pytest module_E/tests -q
```

## Repository structure

```text
Smart_Delivery_Planner/
├── benchmarks/          # Benchmark scripts
├── data/                # Input CSV files and generated instances
├── module_A/            # Sorting and divide-and-conquer algorithms
├── module_B/            # Greedy algorithms
├── module_C/            # Dynamic programming algorithms
├── module_D/            # Delivery planning algorithms
├── module_E/            # Branch and Bound algorithms
├── module_F/            # Randomized and probabilistic algorithms
├── reports/             # Benchmark CSV files, graphs and reports
├── shared/              # Reusable helpers and synthetic-data generators
├── main.py              # Root command-line launcher
└── requirements.txt
```

## Data notes

- `data/module_C/noisy_addresses.csv` is the sample address dataset used by Module C's address-comparison benchmark. It must contain an `address` column.
- `data/customers.csv` is currently an empty placeholder. No customer-column schema is assumed by the current algorithms; populate it only when the team agrees on the required fields and a module consumes it.
- `data/instances/` is reserved for generated or prepared problem instances. The generators currently create instances in memory; save files there only when a benchmark or module needs persistent input data.

## Reproducibility

Benchmark scripts use fixed random seeds so that generated inputs are repeatable. Execution times depend on the computer, Python version, and system load; compare trends on the same machine rather than treating timings as universal values.

## Notes

The repository is an algorithm-focused academic project. The root launcher provides a common entry point for project information, tests, and the benchmark scripts that have standardized runners. It does not claim to provide a complete graphical delivery application.
