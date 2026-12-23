import random
import pytest

from module_A.sorting import merge_sort, quick_sort


@pytest.mark.parametrize("algorithm", [merge_sort, quick_sort])
@pytest.mark.parametrize("threshold", [1, 8, 16, 32])
@pytest.mark.parametrize("values", [
    [],
    [1],
    [3, 1, 2],
    [1, 2, 3, 4, 5],
    [5, 4, 3, 2, 1],
    [4, 1, 4, 2, 4, 0, 2],
    [7, 7, 7, 7, 7],
    [-5, 0, 8, -2, 3],
])
def test_sorts_match_python_reference(algorithm, threshold, values):
    original = list(values)
    assert algorithm(values, threshold=threshold) == sorted(values)
    assert values == original  # API returns a sorted copy.


def test_random_lists():
    rng = random.Random(12345)
    for n in (0, 1, 2, 10, 100, 1000):
        values = [rng.randint(-50, 50) for _ in range(n)]
        assert merge_sort(values) == sorted(values)
        assert quick_sort(values) == sorted(values)


def test_sort_orders_by_deadline():
    orders = [
        {"id": "A", "deadline": 30},
        {"id": "B", "deadline": 10},
        {"id": "C", "deadline": 20},
    ]
    expected_ids = ["B", "C", "A"]
    key = lambda order: order["deadline"]
    assert [x["id"] for x in merge_sort(orders, key=key)] == expected_ids
    assert [x["id"] for x in quick_sort(orders, key=key)] == expected_ids


def test_merge_sort_is_stable():
    records = [("first", 2), ("second", 1), ("third", 2), ("fourth", 1)]
    result = merge_sort(records, key=lambda item: item[1], threshold=1)
    assert result == [("second", 1), ("fourth", 1),
                      ("first", 2), ("third", 2)]


@pytest.mark.parametrize("algorithm", [merge_sort, quick_sort])
def test_invalid_threshold(algorithm):
    with pytest.raises(ValueError):
        algorithm([3, 2, 1], threshold=0)
