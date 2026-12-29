
def assign_drivers(drivers, zones, forbidden):
    # Build possible drivers for each zone
    possible = {}

    for zone in zones:
        possible[zone] = []

        for driver in drivers:

            hours_ok = (
                zones[zone]["hours"]
                <= drivers[driver]["max_hours"]
            )

            capacity_ok = (
                zones[zone]["weight"]
                <= drivers[driver]["capacity"]
            )

            pair_allowed = (driver, zone) not in forbidden

            if hours_ok and capacity_ok and pair_allowed:
                possible[zone].append(driver)

    # Most constrained first
    ordered_zones = sorted(
        zones,
        key=lambda z: len(possible[z])
    )

    assignment = {}
    used_drivers = set()

    def search(index):

        # All zones assigned
        if index == len(ordered_zones):
            return True

        zone = ordered_zones[index]

        # Try possible drivers
        for driver in possible[zone]:

            if driver not in used_drivers:

                assignment[zone] = driver
                used_drivers.add(driver)

                if search(index + 1):
                    return True

                # Backtrack
                del assignment[zone]
                used_drivers.remove(driver)

        return False

    if search(0):
        return assignment

    return None


drivers = {
    "D1": {"max_hours": 8, "capacity": 100},
    "D2": {"max_hours": 6, "capacity": 80},
    "D3": {"max_hours": 10, "capacity": 120}
}

zones = {
    "A": {"hours": 7, "weight": 90},
    "B": {"hours": 5, "weight": 70},
    "C": {"hours": 9, "weight": 110}
}

forbidden = {
    ("D1", "C"),
    ("D2", "A")
}

result = assign_drivers(drivers, zones, forbidden)

if result is None:
    print("No feasible assignment")
else:
    print("Assignment:", result)
