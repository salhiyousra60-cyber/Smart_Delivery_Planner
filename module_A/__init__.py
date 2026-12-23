"""Module A: divide-and-conquer algorithms for Smart Delivery Planner."""

from .closest_pair import closest_pair_bruteforce, closest_pair_divide_conquer
from .sorting import merge_sort, quick_sort
from .inversions import count_inversions

__all__ = [
    "closest_pair_bruteforce",
    "closest_pair_divide_conquer",
    "merge_sort",
    "quick_sort",
    "count_inversions",
]
