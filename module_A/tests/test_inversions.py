import random
import pytest

from module_A.inversions import count_inversions


@pytest.mark.parametrize(("values", "expected"), [
    ([], 0),
    ([1], 0),
    ([1, 2, 3], 0),
    ([3, 2, 1], 3),
    ([1, 3, 2], 1),
    ([2, 4, 1, 3, 5], 3),
    ([1, 1, 1], 0),
    ([2, 1, 1], 2),
    ([5, 4, 3, 2, 1], 10),
])
def test_known_inversion_counts(values, expected):
    assert count_inversions(values) == expected


def test_random_lists_against_quadratic_reference():
    rng = random.Random(777)
    for n in range(40):
        values = [rng.randint(-10, 10) for _ in range(n)]
        expected = sum(
            1 for i in range(n) for j in range(i + 1, n)
            if values[i] > values[j]
        )
        assert count_inversions(values) == expected


def test_input_is_not_modified():
    values = [4, 1, 3, 2]
    original = values.copy()
    count_inversions(values)
    assert values == original


def test_result_is_integer():
    assert isinstance(count_inversions([3, 1, 2]), int)
