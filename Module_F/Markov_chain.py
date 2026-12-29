
import numpy as np


# 1. Transition matrix
# Rows = current traffic state
# Columns = next traffic state

transition_matrix = np.array([

    [0.7, 0.2, 0.1],
    [0.3, 0.4, 0.3],
    [0.2, 0.3, 0.5]

])


# 2. Initial probabilities
# Initially, traffic is certainly free

current_probabilities = np.array([1.0, 0.0, 0.0])


# 3. Simulate traffic for several steps
def simulate_traffic(number_of_steps):

    probabilities = current_probabilities.copy()

    for step in range(number_of_steps):

        probabilities = probabilities @ transition_matrix

        print("\nStep:", step + 1)

        print("Free traffic:",
              round(probabilities[0], 4))

        print("Normal traffic:",
              round(probabilities[1], 4))

        print("Heavy traffic:",
              round(probabilities[2], 4))

    return probabilities


# 4. Find stationary distribution
def stationary_distribution():

    probabilities = current_probabilities.copy()

    for i in range(10000):

        new_probabilities = probabilities @ transition_matrix

        if np.allclose(
            probabilities,
            new_probabilities,
            atol=1e-12
        ):
            break

        probabilities = new_probabilities

    return probabilities


# 5. Run the program
if __name__ == "__main__":

    print("TRAFFIC MARKOV CHAIN")
    print("--------------------")

    print("\nTraffic evolution:")

    simulate_traffic(5)

    print("\nStationary distribution:")

    result = stationary_distribution()

    print("Free:", round(result[0], 4))
    print("Normal:", round(result[1], 4))
    print("Heavy:", round(result[2], 4))
