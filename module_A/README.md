Module A – Divide and Conquer

## Overview

Module A implements algorithms based on Divide and Conquer and sorting techniques.

It includes:

- Closest Pair of Points.
- Merge Sort.
- Quick Sort.
- Inversion Counting.

## Algorithms

### A1 – Closest Pair of Points

Finds the two closest points in a 2D plane using the Divide and Conquer approach.

The algorithm divides the points into smaller subsets, solves each subset, and combines the results.

### A2 – Merge Sort

A sorting algorithm that recursively divides an array into smaller parts, sorts them, and merges the sorted results.

### A3 – Quick Sort

A comparison-based sorting algorithm that uses partitioning around a pivot.

### A4 – Inversion Counting

Counts the number of inversions in an array using a modified Merge Sort approach.

An inversion is a pair of indices (i, j) where i is less than j but A[i] is greater than A[j].

## Usage Example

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

by_deadline = merge_sort(
    orders,
    key=lambda order: order["deadline"],
    threshold=16
)

inversion_total = count_inversions([3, 1, 2])
```

## Testing

```powershell
python -m pytest module_A/tests -v
```

## Benchmarks

```powershell
python -m benchmarks.module_A.benchmark_module_a
```

Benchmark results and graphs are saved in:

`reports/module_A/results/`

The brute-force closest-pair benchmark intentionally uses smaller input sizes.

---

# 3. Module B

Module B is a separate project component.

Its implementation and documentation are maintained by its assigned contributor.
