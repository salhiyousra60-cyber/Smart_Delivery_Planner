
def tsp_backtracking(distances):
    n = len(distances)

    visited = [False] * n
    visited[0] = True

    path = [0]

    best_cost = float('inf')
    best_path = []

    nodes_explored = 0

    def search(current, current_cost):
        nonlocal best_cost, best_path, nodes_explored

        nodes_explored += 1

        # Pruning
        if current_cost >= best_cost:
            return

        # All cities visited
        if len(path) == n:

            total_cost = current_cost + distances[current][0]

            if total_cost < best_cost:
                best_cost = total_cost
                best_path = path[:] + [0]

            return

        # Try every unvisited city
        for next_city in range(1, n):

            if not visited[next_city]:

                visited[next_city] = True
                path.append(next_city)

                new_cost = (
                    current_cost + distances[current][next_city]
                )

                search(next_city, new_cost)

                # Backtrack
                path.pop()
                visited[next_city] = False

    search(0, 0)

    return best_path, best_cost, nodes_explored


distances = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

path, cost, nodes = tsp_backtracking(distances)

print("Best path:", path)
print("Minimum cost:", cost)
print("Nodes explored:", nodes)
