# Module E – Branch and Bound

This module implements five tasks from the Smart Delivery Planner project.

## Algorithms

- **E1:** TSP branch and bound with reduced cost matrix lower bounds.
- **E2:** Symmetric TSP with a 1-tree root bound and MST completion bound.
- **E3:** Assignment problem with a row-minimum lower bound.
- **E4:** 0/1 knapsack with fractional-relaxation upper bound.
- **E5:** DFS, BFS and best-first exploration with no, greedy and 2-opt incumbents.

## Run tests

From the repository root, activate the project virtual environment and run:

```powershell
python -m pytest module_E/tests -q
```

Run the complete project suite with:

```powershell
python -m pytest -q
```

## API examples

```python
from module_E.tsp_reduced_matrix import tsp_branch_and_bound
from module_E.tsp_one_tree import tsp_one_tree_branch_and_bound
from module_E.assignment import assignment_branch_and_bound
from module_E.knapsack import knapsack_branch_and_bound
from module_E.strategies import compare_tsp_strategies
```

TSP matrices are square. `None` represents a missing edge. E2 requires a symmetric matrix.
