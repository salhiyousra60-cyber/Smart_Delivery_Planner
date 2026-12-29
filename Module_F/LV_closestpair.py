
import random
import math
import time
import statistics


# 1. Calculate the distance between two points
def distance(point1, point2):

    x1, y1 = point1
    x2, y2 = point2

    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


# 2. Randomized Closest Pair
def randomized_closest_pair(points):

    # Make a copy and shuffle the points randomly
    points = points.copy()
    random.shuffle(points)

    # If there are fewer than two points
    if len(points) < 2:
        return None, float("inf")

    # Initial closest pair
    best_pair = (points[0], points[1])
    best_distance = distance(points[0], points[1])

    # Check whether duplicate points exist
    for i in range(len(points)):
        for j in range(i + 1, len(points)):

            current_distance = distance(points[i], points[j])

            if current_distance == 0:
                return (points[i], points[j]), 0

    # Grid: each cell contains points
    grid = {}

    # Cell size is based on the current minimum distance
    cell_size = best_distance

    def get_cell(point):

        x, y = point

        cell_x = math.floor(x / cell_size)
        cell_y = math.floor(y / cell_size)

        return (cell_x, cell_y)

    # Put the first two points into the grid
    for point in points[:2]:

        cell = get_cell(point)

        if cell not in grid:
            grid[cell] = []

        grid[cell].append(point)

    # Examine the remaining points
    for point in points[2:]:

        cell_x, cell_y = get_cell(point)

        # Check nearby cells
        for x in range(cell_x - 2, cell_x + 3):
            for y in range(cell_y - 2, cell_y + 3):

                cell = (x, y)

                if cell in grid:

                    for other_point in grid[cell]:

                        current_distance = distance(
                            point, other_point
                        )

                        if current_distance < best_distance:

                            best_distance = current_distance
                            best_pair = (point, other_point)

                            # Rebuild the grid with the new cell size
                            cell_size = best_distance
                            grid = {}

                            for old_point in points:
                                old_cell = get_cell(old_point)

                                if old_cell not in grid:
                                    grid[old_cell] = []

                                grid[old_cell].append(old_point)

                            break

                    if best_distance == 0:
                        return best_pair, best_distance

        # Insert the current point into the grid
        cell = get_cell(point)

        if cell not in grid:
            grid[cell] = []

        grid[cell].append(point)

    return best_pair, best_distance


# 3. Brute Force: used to check the answer
def brute_force(points):

    best_pair = None
    best_distance = float("inf")

    for i in range(len(points)):
        for j in range(i + 1, len(points)):

            current_distance = distance(points[i], points[j])

            if current_distance < best_distance:

                best_distance = current_distance
                best_pair = (points[i], points[j])

    return best_pair, best_distance


# 4. Experiment: run 1000 times
def experiment():

    points = [
        (2, 3),
        (5, 4),
        (1, 1),
        (8, 7),
        (3, 3),
        (6, 5),
        (9, 2),
        (4, 8)
    ]

    execution_times = []

    # Warm-up
    randomized_closest_pair(points)

    for i in range(1000):

        start = time.perf_counter()

        pair, minimum_distance = randomized_closest_pair(points)

        end = time.perf_counter()

        execution_times.append(end - start)

        # Verify the answer using brute force
        correct_pair, correct_distance = brute_force(points)

        assert math.isclose(
            minimum_distance,
            correct_distance
        )

    # Calculate statistics
    average_time = statistics.mean(execution_times)
    standard_deviation = statistics.stdev(execution_times)

    print("RANDOMIZED CLOSEST PAIR")
    print("-----------------------")
    print("Points:", points)
    print("Closest pair:", pair)
    print("Minimum distance:", minimum_distance)
    print("Number of runs:", 1000)
    print("Average execution time:", average_time)
    print("Standard deviation:", standard_deviation)


# 5. Run the experiment
if __name__ == "__main__":
    experiment()
