# Module A - Divide and Conquer

## 1. Objective

Module A identifies close delivery locations, sorts delivery orders by
deadline, and measures how unsorted a sequence is using inversion counting.

## 2. Implemented Algorithms

| Task | Algorithm | Expected Time | Extra Space |
|---|---|---|---|
| A1 | Closest pair, divide and conquer | O(n log n) | O(n log n) implementation-level peak allocation |
| A2 | Closest pair, brute force | O(n^2) | O(1) auxiliary, excluding output |
| A3 | Merge sort with insertion cutoff | O(n log n) | O(n) |
| A3 | Quicksort with insertion cutoff | O(n log n) average; O(n^2) worst | O(log n) typical explicit stack |
| A4 | Modified merge sort inversion count | O(n log n) | O(n) |

## 3. Correctness Notes

### Closest Pair

The brute-force implementation examines every unordered pair and therefore
cannot miss the minimum-distance pair.

The divide-and-conquer implementation recursively solves the left and right
halves. It then checks points in the vertical strip around the dividing line.
The packing argument limits the number of following points that need checking
to seven when points are scanned in y-order.

Tests compare the divide-and-conquer result against the brute-force reference
using fixed and seeded-random inputs.

### Sorting

Merge sort recursively sorts two halves and merges them in nondecreasing order.
It chooses from the left half on equal keys, preserving stability.

Quicksort uses three-way partitioning: less than, equal to, and greater than
the pivot. Both algorithms use insertion sort for ranges whose size is at
most the selected threshold.

Tests compare results with Python's sorted function as an independent oracle.

### Inversion Counting

An inversion is a pair (i, j) where i < j and a[i] > a[j].

During merging, when a right-side item is smaller than the current left-side
item, it forms an inversion with every remaining item in the left half.
The algorithm adds the number of remaining left-side items.

Each recursion level performs linear merge work, giving O(n log n).

## 4. Recurrence Analysis

Closest pair:

T(n) = 2T(n/2) + O(n)

By the Master theorem: O(n log n).

Merge sort and inversion counting:

T(n) = 2T(n/2) + O(n)

By the Master theorem: O(n log n).

Brute-force closest pair:

T(n) = n(n-1)/2 distance checks = O(n^2).

Quicksort:

T(n) = T(k) + T(n-k-1) + O(n).

Balanced partitions give O(n log n), while repeatedly unbalanced
partitions give O(n^2).

## 5. Experimental Protocol

- Random seed: 20261223.
- Timer: Python time.perf_counter().
- One warm-up call.
- Three measured runs per data point.
- Reported measurements: mean and sample standard deviation.
- Brute-force closest pair is restricted to small inputs.
- Large inputs are used for divide-and-conquer closest pair, sorting,
  and inversion counting.
- Graphs use logarithmic x and y axes.

### Hardware and Software Environment

- Processor: 12th Gen Intel Core i5-1235U.
- RAM: 7.69 GB.
- Operating system: Microsoft Windows 11 Professionnel.
- Python: 3.14.3.

## 6. Experimental Results

All results below are taken from the generated benchmark CSV.

### Closest Pair

| Algorithm | Input Size | Mean Time (seconds) |
|---|---:|---:|
| Brute force | 100 | 0.000845 |
| Brute force | 500 | 0.021031 |
| Brute force | 1,000 | 0.092609 |
| Brute force | 2,000 | 0.643276 |
| Divide and conquer | 1,000 | 0.007404 |
| Divide and conquer | 10,000 | 0.067049 |
| Divide and conquer | 100,000 | 1.250435 |
| Divide and conquer | 1,000,000 | 28.712858 |

The brute-force implementation becomes increasingly expensive as input size
grows. Divide and conquer supports much larger input sizes.

### Sorting

At 1,000,000 elements:

| Algorithm | Threshold | Mean Time (seconds) |
|---|---:|---:|
| Merge sort | 8 | 4.819390 |
| Merge sort | 16 | 4.372969 |
| Merge sort | 32 | 4.945878 |
| Quick sort | 8 | 3.806477 |
| Quick sort | 16 | 3.663691 |
| Quick sort | 32 | 4.327120 |

Quicksort with threshold 16 achieved the lowest measured execution time
for this input size.

### Inversion Counting

| Input Size | Mean Time (seconds) |
|---:|---:|
| 1,000 | 0.001697 |
| 10,000 | 0.024765 |
| 100,000 | 0.287589 |
| 1,000,000 | 4.666497 |

The measurements show increasing execution time as input size grows.

## 7. Threshold Comparison

Three insertion-sort thresholds were evaluated: 8, 16 and 32.

For merge sort, threshold 16 gave the best measured result at 1,000,
10,000 and 1,000,000 elements. At 100,000 elements, threshold 32
was marginally faster.

For quicksort, threshold 8 performed best at 1,000, 10,000 and
100,000 elements. Threshold 16 performed best at 1,000,000 elements.

Therefore, no single threshold is universally optimal.

The results also show that runtime variability depends on the algorithm,
input size and threshold.

## 8. Limitations and Interpretation

- Quicksort is not stable; merge sort is stable.
- The closest-pair function returns one closest pair when several pairs tie.
- Runtime measurements depend on the Python interpreter, machine load,
  memory pressure and garbage collection.
- The brute-force implementation is intended for correctness checks and
  small-scale experiments, not large-scale benchmarking.
- Results describe the tested hardware and software environment and should
  not be generalized to every machine.

## 9. Generated Files

- results/module_a_benchmarks.csv
- results/closest_pair_loglog.png
- results/sorting_loglog.png
- results/inversions_loglog.png
