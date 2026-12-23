"""Stable merge sort and in-place-partition quicksort with insertion cutoffs."""

from typing import Callable, Iterable, TypeVar

T = TypeVar("T")
K = TypeVar("K")


def _insertion_sort_range(items, low, high, key):
    """Sort the inclusive range [low, high] using insertion sort."""
    for i in range(low + 1, high + 1):
        current = items[i]
        current_key = key(current)
        j = i - 1
        while j >= low and key(items[j]) > current_key:
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = current


def merge_sort(values: Iterable[T], key: Callable[[T], K] = lambda x: x,
               threshold: int = 16) -> list[T]:
    """Return a sorted copy using merge sort and insertion sort for small runs.

    Average and worst-case time: O(n log n). Auxiliary space: O(n).
    The merge is stable.
    """
    if threshold < 1:
        raise ValueError("threshold must be at least 1")
    items = list(values)
    n = len(items)
    if n < 2:
        return items

    def sort_range(low, high):
        if high - low + 1 <= threshold:
            _insertion_sort_range(items, low, high, key)
            return

        middle = (low + high) // 2
        sort_range(low, middle)
        sort_range(middle + 1, high)

        left = items[low:middle + 1]
        right = items[middle + 1:high + 1]
        i = j = 0
        out = low

        while i < len(left) and j < len(right):
            if key(left[i]) <= key(right[j]):
                items[out] = left[i]
                i += 1
            else:
                items[out] = right[j]
                j += 1
            out += 1

        while i < len(left):
            items[out] = left[i]
            i += 1
            out += 1
        while j < len(right):
            items[out] = right[j]
            j += 1
            out += 1

    sort_range(0, n - 1)
    return items


def quick_sort(values: Iterable[T], key: Callable[[T], K] = lambda x: x,
               threshold: int = 16) -> list[T]:
    """Return a sorted copy using iterative three-way quicksort.

    Median-of-three pivot selection and three-way partitioning handle many
    practical inputs well, including inputs with repeated keys. The insertion
    cutoff sorts small partitions. Average time is O(n log n); worst case is
    O(n^2). Auxiliary stack space is O(log n) on balanced partitions.
    This quicksort is not stable.
    """
    if threshold < 1:
        raise ValueError("threshold must be at least 1")
    items = list(values)
    if len(items) < 2:
        return items

    def median_key(a, b, c):
        ka, kb, kc = key(a), key(b), key(c)
        if ka < kb:
            if kb < kc:
                return b
            return c if ka < kc else a
        if ka < kc:
            return a
        return c if kb < kc else b

    stack = [(0, len(items) - 1)]
    while stack:
        low, high = stack.pop()
        if high - low + 1 <= threshold:
            _insertion_sort_range(items, low, high, key)
            continue

        middle = (low + high) // 2
        pivot = median_key(items[low], items[middle], items[high])
        pivot_key = key(pivot)

        # Dutch-national-flag partition:
        # [low, lt) < pivot, [lt, i) == pivot, (gt, high] > pivot.
        lt, i, gt = low, low, high
        while i <= gt:
            current_key = key(items[i])
            if current_key < pivot_key:
                items[lt], items[i] = items[i], items[lt]
                lt += 1
                i += 1
            elif current_key > pivot_key:
                items[i], items[gt] = items[gt], items[i]
                gt -= 1
            else:
                i += 1

        left = (low, lt - 1)
        right = (gt + 1, high)

        # Push larger partition first so smaller partition is processed next;
        # this keeps the explicit stack small on unbalanced partitions.
        left_size = left[1] - left[0] + 1
        right_size = right[1] - right[0] + 1
        if left_size > 1 and right_size > 1:
            if left_size > right_size:
                stack.append(left)
                stack.append(right)
            else:
                stack.append(right)
                stack.append(left)
        elif left_size > 1:
            stack.append(left)
        elif right_size > 1:
            stack.append(right)

    return items
