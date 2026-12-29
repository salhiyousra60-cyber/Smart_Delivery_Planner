
import random
import heapq
import statistics
import math


# 1. Dijkstra algorithm
def dijkstra(graph, start, destination):

    distances = {node: float("inf") for node in graph}
    distances[start] = 0

    priority_queue = [(0, start)]

    while priority_queue:

        current_cost, current = heapq.heappop(priority_queue)

        if current_cost > distances[current]:
            continue

        if current == destination:
            return current_cost

        for neighbour, travel_time in graph[current]:

            new_cost = current_cost + travel_time

            if new_cost < distances[neighbour]:

                distances[neighbour] = new_cost

                heapq.heappush(
                    priority_queue,
                    (new_cost, neighbour)
                )

    return float("inf")


# 2. Generate a random road network
def generate_random_graph():

    roads = {
        "A": [("B", 10, 2), ("C", 15, 3)],
        "B": [("A", 10, 2), ("D", 12, 4)],
        "C": [("A", 15, 3), ("D", 10, 2)],
        "D": [("B", 12, 4), ("C", 10, 2)]
    }

    graph = {node: [] for node in roads}

    for node, connections in roads.items():

        for neighbour, average, deviation in connections:

            travel_time = random.gauss(average, deviation)

            while travel_time < 0:
                travel_time = random.gauss(average, deviation)

            graph[node].append((neighbour, travel_time))

    return graph


# 3. Calculate average-road graph
def average_graph():

    return {
        "A": [("B", 10), ("C", 15)],
        "B": [("A", 10), ("D", 12)],
        "C": [("A", 15), ("D", 10)],
        "D": [("B", 12), ("C", 10)]
    }


# 4. Run the experiment
def experiment():

    random.seed(42)

    number_of_simulations = 10000

    costs = []

    for i in range(number_of_simulations):

        graph = generate_random_graph()

        cost = dijkstra(graph, "A", "D")

        costs.append(cost)

    # Expected shortest-path cost
    expected_cost = statistics.mean(costs)

    # Standard deviation
    standard_deviation = statistics.stdev(costs)

    # 95% confidence interval for the mean
    margin = (
        1.96 * standard_deviation
        / math.sqrt(number_of_simulations)
    )

    lower = expected_cost - margin
    upper = expected_cost + margin

    # Ordinary Dijkstra using average road times
    normal_cost = dijkstra(average_graph(), "A", "D")

    print("PROBABILISTIC ROAD NETWORK")
    print("--------------------------")
    print("Number of simulations:", number_of_simulations)
    print("Expected shortest-path cost:", round(expected_cost, 2))
    print("95% confidence interval:",
          round(lower, 2), "-", round(upper, 2))
    print("Standard deviation:", round(standard_deviation, 2))
    print("Ordinary Dijkstra cost:", round(normal_cost, 2))


if __name__ == "__main__":
    experiment()
