
def fractional_knapsack(items, capacity):
    items = merge_sort(
        items,
        key=lambda item: -(item[1] / item[0])
    )

    total_value = 0
    selected = []

    for weight, value in items:

        if capacity == 0:
            break

        if weight <= capacity:
            selected.append((weight, 1))
            total_value += value
            capacity -= weight

        else:
            fraction = capacity / weight

            selected.append((weight, fraction))
            total_value += value * fraction

            capacity = 0

    return selected, total_value


items = [
    (5, 50),
    (4, 40),
    (6, 30)
]

selected, value = fractional_knapsack(items, 10)

print("Selected items:", selected)
print("Maximum value:", value)
