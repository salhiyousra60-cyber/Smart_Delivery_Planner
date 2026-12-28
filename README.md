# Smart Delivery Planner

An algorithmic project focused on solving delivery-planning and optimization problems using efficient algorithms and data structures.

The project explores sorting, divide and conquer, dynamic programming, graph algorithms, string processing, and combinatorial optimization.

---

# 1. Project Setup

## Requirements

- Python 3
- pip
- pytest

## Installation (Windows PowerShell)

Clone the repository and navigate to its root directory.

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

---

# 2. Module A – Divide and Conquer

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

---

# 4. Module C – Advanced Algorithms and Dynamic Programming

## Overview

Module C implements five algorithms for solving optimization, shortest-path, scheduling, and string-comparison problems.

These algorithms are useful for:

- Selecting valuable parcels while respecting vehicle capacity.
- Finding shortest paths between delivery depots.
- Detecting potentially duplicated customer addresses.
- Selecting compatible delivery jobs with maximum total value.
- Finding optimal routes through multiple cities.

| ID | Algorithm | Main Purpose |
|---|---|---|
| C1 | 0/1 Knapsack | Parcel selection |
| C2 | Floyd-Warshall | All-pairs shortest paths |
| C3 | Levenshtein Distance | Address comparison |
| C4 | Weighted Interval Scheduling | Job selection |
| C5 | Held-Karp TSP | Optimal city tour |

## C1 – 0/1 Knapsack

### Problem

A delivery vehicle has a maximum capacity W. Each parcel has a weight and a value.

The objective is to maximize the total value without exceeding the vehicle's capacity.

Each parcel can be selected at most once.

### Dynamic Programming State

`dp[i][c]`

Represents the maximum value obtainable using the first i items with capacity c.

### Recurrence

If the current item is too heavy:

`dp[i][c] = dp[i-1][c]`

Otherwise:

`dp[i][c] = max(dp[i-1][c], value[i-1] + dp[i-1][c-weight[i-1]])`

### Base Case

`dp[0][c] = 0`

No items means zero total value.

### Implementations

- Bottom-up Dynamic Programming with reconstruction.
- Top-down recursion with memoization.
- Memory-optimized 1D Dynamic Programming.

The 1D implementation processes capacities backwards to avoid selecting the same item more than once.

### Complexity

| Implementation | Time | Space |
|---|---|---|
| Bottom-up | O(nW) | O(nW) |
| Top-down | O(nW) worst case | O(nW) |
| 1D optimized | O(nW) | O(W) |

Knapsack has pseudo-polynomial complexity because its running time depends on the numerical capacity W.

---

## C2 – All-Pairs Shortest Paths

### Problem

Find the shortest distance between every pair of vertices in a weighted graph.

This is useful for planning routes between delivery depots.

### Floyd-Warshall

The state:

`dist[i][j]`

Represents the shortest known distance from vertex i to vertex j.

### Recurrence

For each possible intermediate vertex k:

`dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])`

### Initialization

- Direct edges are initialized with their weights.
- The distance from a vertex to itself is zero.
- Missing edges are represented by infinity.

### Path Reconstruction

A next-hop matrix records the next vertex to visit when following a shortest path.

### Complexity

- Time: O(V³)
- Space: O(V²)

### Repeated Dijkstra

Repeated Dijkstra runs Dijkstra's algorithm from every vertex to calculate all-pairs shortest paths.

With a binary heap and adjacency-list representation:

- Time: O(V × (E + V) log V)
- Space: Depends on the graph representation and stored results.

### Comparison

Floyd-Warshall is often attractive for dense graphs, while repeated Dijkstra can be more efficient for sparse graphs with non-negative edge weights.

The benchmark compares their execution times using different graph sizes and densities.

---

## C3 – Levenshtein Edit Distance

### Problem

Customer addresses may contain spelling mistakes, missing characters, or extra characters.

Levenshtein distance calculates the minimum number of operations required to transform one string into another.

### Allowed Operations

1. Insertion.
2. Deletion.
3. Substitution.

### Dynamic Programming State

`dp[i][j]`

Represents the minimum edit distance between the first i characters of the source string and the first j characters of the target string.

### Recurrence

If the characters match:

`dp[i][j] = dp[i-1][j-1]`

Otherwise:

`dp[i][j] = 1 + min(deletion, insertion, substitution)`

### Base Cases

`dp[i][0] = i`

`dp[0][j] = j`

### Additional Features

- String alignment.
- Address normalization.
- Potential duplicate detection.

Addresses are normalized before comparison. Two addresses can be flagged as potential duplicates when their edit distance is less than or equal to a selected threshold.

### Complexity

For strings of lengths m and n:

- Time: O(m × n)
- Space: O(m × n)

---

## C4 – Weighted Interval Scheduling

### Problem

Each delivery job has:

- A start time.
- A