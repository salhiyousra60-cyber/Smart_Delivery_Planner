
import random
import statistics
import math
import matplotlib.pyplot as plt


# 1. Simulate one delivery
def simulate_delivery():

    # Generate a random travel time
    travel_time = random.gauss(35, 8)

    # Travel time cannot be negative
    while travel_time < 0:
        travel_time = random.gauss(35, 8)

    return travel_time


# 2. Run Monte Carlo simulation
def monte_carlo_simulation(number_of_simulations):

    late_deliveries = 0

    deadline = 40

    for i in range(number_of_simulations):

        travel_time = simulate_delivery()

        if travel_time > deadline:
            late_deliveries += 1

    probability = late_deliveries / number_of_simulations

    return probability


# 3. Calculate 95% confidence interval
def confidence_interval(probability, number_of_simulations):

    z = 1.96

    denominator = 1 + (z ** 2 / number_of_simulations)

    center = (
        probability + z ** 2 / (2 * number_of_simulations)
    ) / denominator

    margin = (
        z * math.sqrt(
            probability * (1 - probability) / number_of_simulations
            + z ** 2 / (4 * number_of_simulations ** 2)
        )
    ) / denominator

    lower = center - margin
    upper = center + margin

    return lower, upper


# 4. Experiment with different numbers of simulations
def experiment():

    random.seed(42)

    simulation_numbers = [
        100, 500, 1000, 5000, 10000, 50000
    ]

    interval_widths = []

    print("MONTE CARLO SIMULATION")
    print("----------------------")

    for number in simulation_numbers:

        probability = monte_carlo_simulation(number)

        lower, upper = confidence_interval(
            probability, number
        )

        width = upper - lower

        interval_widths.append(width)

        print("\nNumber of simulations:", number)
        print("Estimated late probability:", round(probability * 100, 2), "%")
        print("95% confidence interval:",
              round(lower * 100, 2), "% -",
              round(upper * 100, 2), "%")
        print("Interval width:", round(width * 100, 2), "%")

    # 5. Plot confidence interval width
    plt.plot(
        simulation_numbers,
        interval_widths,
        marker="o"
    )

    plt.xlabel("Number of simulations")
    plt.ylabel("95% confidence interval width")
    plt.title("Effect of simulations on estimation accuracy")

    plt.grid(True)
    plt.show()


# 6. Run the experiment
if __name__ == "__main__":
    experiment()
