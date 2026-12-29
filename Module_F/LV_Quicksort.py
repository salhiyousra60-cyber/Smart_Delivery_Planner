
import random
import time
import statistics


# 1. Randomized Quick Sort
def randomized_quick_sort(numbers):

    # Base case: a list with 0 or 1 element is already sorted
    if len(numbers) <= 1:
        return numbers

    # Choose a random pivot
    pivot = random.choice(numbers)

    # Divide the numbers into three groups
    smaller = []
    equal = []
    greater = []

    for number in numbers:

        if number < pivot:
            smaller.append(number)

        elif number == pivot:
            equal.append(number)

        else:
            greater.append(number)

    # Sort the smaller and greater groups
    sorted_smaller = randomized_quick_sort(smaller)
    sorted_greater = randomized_quick_sort(greater)

    # Combine the three groups
    return sorted_smaller + equal + sorted_greater


# 2. Experiment: run the algorithm 1000 times
def experiment():

    numbers = [45, 12, 30, 8, 25, 60, 10, 35]

    execution_times = []

    # Warm-up run
    randomized_quick_sort(numbers.copy())

    for i in range(1000):

        data = numbers.copy()

        start = time.perf_counter()

        result = randomized_quick_sort(data)

        end = time.perf_counter()

        execution_times.append(end - start)

        # Check that the result is correctly sorted
        assert result == sorted(numbers)

    # Calculate statistics
    average_time = statistics.mean(execution_times)
    standard_deviation = statistics.stdev(execution_times)

    print("RANDOMIZED QUICK SORT")
    print("---------------------")
    print("Original list:", numbers)
    print("Sorted list:", randomized_quick_sort(numbers))
    print("Number of runs:", 1000)
    print("Average execution time:", average_time)
    print("Standard deviation:", standard_deviation)


# 3. Run the experiment
if __name__ == "__main__":
    experiment()
