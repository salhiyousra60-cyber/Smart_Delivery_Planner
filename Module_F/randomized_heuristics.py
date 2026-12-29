
import random
import math
import statistics


# Distance between two cities
def distance(matrix, city1, city2):
    return matrix[city1][city2]


# Calculate the total route distance
def route_cost(route, matrix):

    total = 0

    for i in range(len(route) - 1):
        total += distance(matrix, route[i], route[i + 1])

    return total


# 1. Nearest Neighbour
def nearest_neighbour(matrix, start=0):

    number_of_cities = len(matrix)

    route = [start]
    unvisited = set(range(number_of_cities))
    unvisited.remove(start)

    current = start

    while unvisited:

        next_city = min(
            unvisited,
            key=lambda city: matrix[current][city]
        )

        route.append(next_city)
        unvisited.remove(next_city)
        current = next_city

    route.append(start)

    return route


# 2. 2-opt
def two_opt(route, matrix):

    best_route = route[:]
    best_cost = route_cost(best_route, matrix)

    improved = True

    while improved:

        improved = False

        for i in range(1, len(best_route) - 2):

            for j in range(i + 1, len(best_route) - 1):

                new_route = (
                    best_route[:i]
                    + best_route[i:j + 1][::-1]
                    + best_route[j + 1:]
                )

                new_cost = route_cost(new_route, matrix)

                if new_cost < best_cost:

                    best_route = new_route
                    best_cost = new_cost
                    improved = True

    return best_route


# 3. Random Restarts
def random_restarts(matrix, runs=30):

    number_of_cities = len(matrix)

    best_route = None
    best_cost = float("inf")

    for i in range(runs):

        start = random.randrange(number_of_cities)

        route = nearest_neighbour(matrix, start)
        route = two_opt(route, matrix)

        cost = route_cost(route, matrix)

        if cost < best_cost:

            best_cost = cost
            best_route = route

    return best_route, best_cost


# 4. Simulated Annealing
def simulated_annealing(matrix):

    number_of_cities = len(matrix)

    current_route = list(range(number_of_cities))
    random.shuffle(current_route)
    current_route.append(current_route[0])

    current_cost = route_cost(current_route, matrix)

    best_route = current_route[:]
    best_cost = current_cost

    temperature = 1000
    cooling_rate = 0.995

    while temperature > 0.1:

        i, j = sorted(
            random.sample(range(1, number_of_cities), 2)
        )

        new_route = (
            current_route[:i]
            + current_route[i:j + 1][::-1]
            + current_route[j + 1:]
        )

        new_cost = route_cost(new_route, matrix)

        difference = new_cost - current_cost

        if difference < 0:

            current_route = new_route
            current_cost = new_cost

        else:

            probability = math.exp(-difference / temperature)

            if random.random() < probability:

                current_route = new_route
                current_cost = new_cost

        if current_cost < best_cost:

            best_route = current_route[:]
            best_cost = current_cost

        temperature *= cooling_rate

    return best_route, best_cost


# 5. Exact solution for small examples
def exact_tsp(matrix):

    number_of_cities = len(matrix)

    best_cost = float("inf")
    best_route = None

    def search(route, remaining):

        nonlocal best_cost, best_route

        if not remaining:

            complete_route = route + [route[0]]
            cost = route_cost(complete_route, matrix)

            if cost < best_cost:

                best_cost = cost
                best_route = complete_route

            return

        for city in remaining:

            search(
                route + [city],
                [x for x in remaining if x != city]
            )

    search([0], list(range(1, number_of_cities)))

    return best_route, best_cost


# 6. Experiment
def experiment():

    random.seed(42)

    matrix = [
        [0, 10, 15, 20, 12],
        [10, 0, 35, 25, 18],
        [15, 35, 0, 30, 14],
        [20, 25, 30, 0, 16],
        [12, 18, 14, 16, 0]
    ]

    exact_route, exact_cost = exact_tsp(matrix)

    print("EXACT OPTIMUM:", exact_cost)
    print("EXACT ROUTE:", exact_route)

    methods = {
        "Nearest Neighbour": [],
        "2-opt": [],
        "Random Restarts": [],
        "Simulated Annealing": []
    }

    for run in range(30):

        route = nearest_neighbour(matrix)
        methods["Nearest Neighbour"].append(
            route_cost(route, matrix)
        )

        improved = two_opt(route, matrix)
        methods["2-opt"].append(
            route_cost(improved, matrix)
        )

        _, restart_cost = random_restarts(matrix, 30)
        methods["Random Restarts"].append(restart_cost)

        _, annealing_cost = simulated_annealing(matrix)
        methods["Simulated Annealing"].append(annealing_cost)

    print("\nRESULTS OVER 30 RUNS")

    for name, costs in methods.items():

        print("\nMethod:", name)
        print("Average cost:", round(statistics.mean(costs), 2))
        print("Best cost:", min(costs))
        print("Standard deviation:",
              round(statistics.stdev(costs), 2))
        print("Difference from optimum:",
              round(statistics.mean(costs) - exact_cost, 2))


if __name__ == "__main__":
    experiment()
