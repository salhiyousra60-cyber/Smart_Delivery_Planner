# Smart Delivery Planner - Module A

## Setup (Windows PowerShell)

From the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Run tests

```powershell
python -m pytest module_A/tests -v
```

## Use the algorithms

```python
from module_A.closest_pair import closest_pair_divide_conquer
from module_A.sorting import merge_sort, quick_sort
from module_A.inversions import count_inversions

points = [(0, 0), (3, 4), (1, 1)]
pair, distance = closest_pair_divide_conquer(points)

orders = [
    {"id": "order-1", "deadline": 30},
    {"id": "order-2", "deadline": 10},
]
by_deadline = merge_sort(orders, key=lambda order: order["deadline"], threshold=16)

inversion_total = count_inversions([3, 1, 2])
```

## Run benchmarks

```powershell
python -m benchmarks.module_A.benchmark_module_a
```

Benchmark results and graphs are written to `reports/module_A/results/`.
The brute-force closest-pair benchmark intentionally uses smaller input sizes.
