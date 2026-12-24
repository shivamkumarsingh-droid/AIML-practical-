import random
import math

def objective(x):
    return -(x - 5) ** 2 + 25

def simulated_annealing():
    current = random.randint(0, 10)
    best = current

    temperature = 100
    cooling_rate = 0.95

    while temperature > 0.1:

        new = current + random.choice([-1, 1])
        new = max(0, min(10, new))

        change = objective(new) - objective(current)

        if change > 0:
            current = new

        else:
            probability = math.exp(change / temperature)

            if random.random() < probability:
                current = new

        if objective(current) > objective(best):
            best = current

        temperature *= cooling_rate

    return best

solution = simulated_annealing()

print("Best Solution:", solution)
print("Maximum Value:", objective(solution))
