"""Inversion counting using a modified merge sort."""


def count_inversions(values):
    """Return the number of pairs (i, j) with i < j and values[i] > values[j].

    Equal values are not inversions. The input is not modified.
    Time: O(n log n). Auxiliary space: O(n).
    """
    items = list(values)

    def sort_and_count(sequence):
        size = len(sequence)
        if size <= 1:
            return sequence, 0

        middle = size // 2
        left, left_count = sort_and_count(sequence[:middle])
        right, right_count = sort_and_count(sequence[middle:])

        merged = []
        i = j = 0
        split_count = 0

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                split_count += len(left) - i
                j += 1

        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged, left_count + right_count + split_count

    _, total = sort_and_count(items)
    return total
