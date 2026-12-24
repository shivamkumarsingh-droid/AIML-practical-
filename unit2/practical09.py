def objective(x):
    return -(x - 5) ** 2 + 25

def hill_climbing(start):
    current = start

    while True:
        neighbors = [current - 1, current + 1]

        best = max(neighbors, key=objective)

        if objective(best) <= objective(current):
            break

        current = best

    return current, objective(current)

solution, value = hill_climbing(0)

print("Best Solution:", solution)
print("Maximum Value:", value)
