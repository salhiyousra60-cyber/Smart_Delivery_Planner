
# 0/1 Knapsack counter-example

items = [
    (10, 60),
    (20, 100),
    (30, 120)
]

capacity = 50

# Greedy by value/weight ratio
items_sorted = merge_sort(
    items,
    key=lambda item: -(item[1] / item[0])
)

remaining = capacity
greedy_value = 0

for weight, value in items_sorted:
    if weight <= remaining:
        greedy_value += value
        remaining -= weight

# Optimal solution for this example
optimal_value = 220

ratio = greedy_value / optimal_value

print("0/1 Knapsack")
print("Greedy:", greedy_value)
print("Optimal:", optimal_value)
print("Ratio:", ratio)


# Weighted Interval Scheduling counter-example

appointments = [
    (1, 2, 50),
    (2, 4, 50),
    (1, 4, 150)
]

# Greedy by earliest finish
appointments = merge_sort(
    appointments,
    key=lambda item: item[1]
)

last_finish = float('-inf')
greedy_value = 0

for start, finish, value in appointments:
    if start >= last_finish:
        greedy_value += value
        last_finish = finish

# Optimal solution: choose appointment C
optimal_value = 150

ratio = greedy_value / optimal_value

print("\nWeighted Interval Scheduling")
print("Greedy:", greedy_value)
print("Optimal:", optimal_value)
print("Ratio:", ratio)
