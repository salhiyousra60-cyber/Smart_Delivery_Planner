
#sorting the items by the time of end (the one that finishes first is the first one)
def merge_sort(items, key):
    if len(items) <= 1:
        return items

    mid = len(items) // 2

    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result
#the result is the sorted array of items


#
def interval_scheduling(appointments):
    appointments = merge_sort(
        appointments, key=lambda x: x[1]
    )

    selected = []
    last_finish = float('-inf')

    for start, finish in appointments:
        if start >= last_finish:
            selected.append((start, finish))
            last_finish = finish

    return selected


appointments = [
    (1, 4), (3, 5), (0, 6),
    (5, 7), (8, 9), (5, 9)
]

result = interval_scheduling(appointments)

print("Selected appointments:", result)
print("Maximum number:", len(result))
