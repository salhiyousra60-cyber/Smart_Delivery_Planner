import random
import pytest

from module_A.closest_pair import (
    closest_pair_bruteforce,
    closest_pair_divide_conquer,
)


@pytest.mark.parametrize("points", [
    [(0, 0), (3, 4)],
    [(0, 0), (1, 0), (5, 5)],
    [(0, 0), (0, 0), (4, 4)],
    [(-2, -3), (-1, -3), (10, 10), (2, 8)],
    [(0.1, 0.2), (0.2, 0.2), (9.0, 9.0)],
    [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)],
])
def test_divide_conquer_matches_bruteforce(points):
    _, expected = closest_pair_bruteforce(points)
    _, actual = closest_pair_divide_conquer(points)
    assert actual == pytest.approx(expected)


def test_random_instances_match_reference():
    rng = random.Random(2026)
    for n in range(2, 60):
        points = [(rng.uniform(-100, 100), rng.uniform(-100, 100))
                  for _ in range(n)]
        _, expected = closest_pair_bruteforce(points)
        _, actual = closest_pair_divide_conquer(points)
        assert actual == pytest.approx(expected)


@pytest.mark.parametrize("points", [[], [(1, 2)]])
def test_requires_at_least_two_points(points):
    with pytest.raises(ValueError):
        closest_pair_divide_conquer(points)


def test_invalid_point_shape():
    with pytest.raises(ValueError):
        closest_pair_bruteforce([(0, 0), (1, 2, 3)])


def test_pair_belongs_to_input():
    points = [(0, 0), (1, 0), (8, 8)]
    pair, distance = closest_pair_divide_conquer(points)
    assert pair[0] in points and pair[1] in points
    assert distance == pytest.approx(1.0)
