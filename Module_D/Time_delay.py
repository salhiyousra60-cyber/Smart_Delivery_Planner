
def time_to_minutes(time):
    """Convert HH:MM into minutes."""
    hours, minutes = map(int, time.split(":"))
    return hours * 60 + minutes


def minutes_to_time(total_minutes):
    """Convert minutes into HH:MM."""
    hours = total_minutes // 60
    minutes = total_minutes % 60
    return f"{hours:02d}:{minutes:02d}"


def tsp_time_windows(distances, windows, start_time):
    n = len(distances)

    # Check that each city has a time window
    if len(windows) != n:
        raise ValueError(
            "The number of time windows must equal the number of cities."
        )

    # Convert time windows into minutes
    windows_minutes = []

    for opening, closing in windows:
        windows_minutes.append((
            time_to_minutes(opening),
            time_to_minutes(closing)
        ))

    current_start = time_to_minutes(start_time)

    visited = [False] * n
    visited[0] = True

    path = [0]
    arrival_times = [current_start]

    best_cost = float("inf")
    best_path = []
    best_arrival_times = []

    nodes_explored = 0

    def search(current, current_time, current_cost):
        nonlocal best_cost, best_path
        nonlocal best_arrival_times, nodes_explored

        nodes_explored += 1

        # Prune routes that cannot improve the best distance
        if current_cost >= best_cost:
            return

        # If all customers have been visited
        if len(path) == n:

            # Return to the depot
            return_travel = distances[current][0]
            return_time = current_time + return_travel
            total_cost = current_cost + return_travel

            if total_cost < best_cost:
                best_cost = total_cost
                best_path = path.copy() + [0]
                best_arrival_times = (
                    arrival_times.copy() + [return_time]
                )

            return

        # Try every unvisited customer
        for next_customer in range(1, n):

            if not visited[next_customer]:

                travel = distances[current][next_customer]

                arrival = current_time + travel

                opening = windows_minutes[next_customer][0]
                closing = windows_minutes[next_customer][1]

                # If we arrive early, wait until opening
                arrival = max(arrival, opening)

                # If we arrive after closing, skip this customer
                if arrival > closing:
                    continue

                # Choose this customer
                visited[next_customer] = True
                path.append(next_customer)
                arrival_times.append(arrival)

                search(
                    next_customer,
                    arrival,
                    current_cost + travel
                )

                # Backtrack: undo the choice
                visited[next_customer] = False
                path.pop()
                arrival_times.pop()

    # Check that the depot start time is valid
    depot_opening, depot_closing = windows_minutes[0]

    if not (depot_opening <= current_start <= depot_closing):
        raise ValueError("Start time is outside the depot time window.")

    search(0, current_start, 0)

    if not best_path:
        return None, float("inf"), [], nodes_explored

    # Convert arrival times into HH:MM
    formatted_times = [
        minutes_to_time(t) for t in best_arrival_times
    ]

    return best_path, best_cost, formatted_times, nodes_explored


# ==========================================
# TEST
# ==========================================

distances = [
    [0, 20, 40, 50],
    [20, 0, 20, 40],
    [40, 20, 0, 20],
    [50, 40, 20, 0]
]

# Index 0 = Depot
# Index 1 = Customer A
# Index 2 = Customer B
# Index 3 = Customer C

windows = [
    ("00:00", "23:59"),
    ("09:00", "11:00"),
    ("10:00", "13:00"),
    ("11:00", "15:00")
]

path, cost, arrival_times, nodes = tsp_time_windows(
    distances,
    windows,
    "09:00"
)

print("Best path:", path)
print("Minimum distance:", cost)
print("Arrival times:", arrival_times)
print("Nodes explored:", nodes)
