"""Closest-pair algorithms for 2D points.

Public functions return (pair, distance), where pair is a tuple containing
the two original input points. Points may be tuples/lists with x and y values.
"""

from math import hypot
from typing import Sequence


def _validate_points(points: Sequence[tuple[float, float]]) -> list[tuple[float, float]]:
    if points is None:
        raise TypeError("points must be a sequence, not None")

    result = []
    for point in points:
        if len(point) != 2:
            raise ValueError("every point must contain exactly two coordinates")
        x, y = point
        result.append((x, y))

    if len(result) < 2:
        raise ValueError("at least two points are required")
    return result


def closest_pair_bruteforce(points):
    """Return the closest pair and Euclidean distance in O(n^2) time."""
    pts = _validate_points(points)
    best_distance = float("inf")
    best_pair = None

    for i in range(len(pts) - 1):
        for j in range(i + 1, len(pts)):
            distance = hypot(pts[i][0] - pts[j][0], pts[i][1] - pts[j][1])
            if distance < best_distance:
                best_distance = distance
                best_pair = (pts[i], pts[j])

    return best_pair, best_distance


def closest_pair_divide_conquer(points):
    """Return the closest pair in O(n log n) time.

    The points are sorted once by x and y. Each recursive call receives
    x-sorted and y-sorted views. The strip is scanned in y-order, comparing
    at most the next seven points for each point.
    """
    pts = _validate_points(points)
    indexed = [(point[0], point[1], index) for index, point in enumerate(pts)]
    by_x = sorted(indexed, key=lambda p: (p[0], p[1], p[2]))
    by_y = sorted(indexed, key=lambda p: (p[1], p[0], p[2]))

    def solve(x_sorted, y_sorted):
        size = len(x_sorted)
        if size <= 3:
            best = float("inf")
            best_pair_ids = None
            for i in range(size - 1):
                for j in range(i + 1, size):
                    a, b = x_sorted[i], x_sorted[j]
                    d = hypot(a[0] - b[0], a[1] - b[1])
                    if d < best:
                        best, best_pair_ids = d, (a[2], b[2])
            return best, best_pair_ids

        middle = size // 2
        left_x = x_sorted[:middle]
        right_x = x_sorted[middle:]
        left_ids = {p[2] for p in left_x}
        left_y = [p for p in y_sorted if p[2] in left_ids]
        right_y = [p for p in y_sorted if p[2] not in left_ids]

        left_best, left_pair = solve(left_x, left_y)
        right_best, right_pair = solve(right_x, right_y)

        if left_best <= right_best:
            best, best_pair = left_best, left_pair
        else:
            best, best_pair = right_best, right_pair

        dividing_x = right_x[0][0]
        strip = [p for p in y_sorted if abs(p[0] - dividing_x) < best]

        for i in range(len(strip)):
            # Geometric packing argument: at most seven following points
            # can need inspection in the strip.
            for j in range(i + 1, min(i + 8, len(strip))):
                if strip[j][1] - strip[i][1] >= best:
                    break
                a, b = strip[i], strip[j]
                distance = hypot(a[0] - b[0], a[1] - b[1])
                if distance < best:
                    best = distance
                    best_pair = (a[2], b[2])

        return best, best_pair

    distance, pair_ids = solve(by_x, by_y)
    return (pts[pair_ids[0]], pts[pair_ids[1]]), distance
