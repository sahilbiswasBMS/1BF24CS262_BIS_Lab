import random

random.seed(42)

# 1. Define the problem: minimize f(x) = x^2 (minimum is 0 at x = 0)
def fitness(x):
    return x*x

# 2. Initialize parameters
n = int(input("Enter number of wolves: "))
T = int(input("Enter iterations: "))

# 3. Initialize population: wolves with random positions
wolves = [random.uniform(-10, 10) for _ in range(n)]

# 4. Evaluate fitness
best = min(wolves, key=fitness)

for t in range(T):          # 6. Iterate

    # Identify alpha, beta and delta (the 3 best wolves)
    wolves.sort(key=fitness)
    leaders = wolves[:3]

    # a decreases linearly from 2 to 0
    a = 2 * (1 - t/max(1, T-1))

    new_wolves = []

    # 5. Update positions of all wolves
    for x in wolves:

        positions = []

        for leader in leaders:

            r1 = random.random()
            r2 = random.random()

            A = 2*a*r1 - a          # A = 2a*r1 - a
            C = 2*r2                # C = 2*r2

            D = abs(C*leader - x)   # distance from leader: D = |C*Xp - X|

            X_new = leader - A*D    # hunting equation: X = Xp - A*D

            positions.append(X_new)

        # Average position guided by alpha, beta and delta
        x = sum(positions)/3

        # Boundary handling
        x = max(-10, min(10, x))

        new_wolves.append(x)

    wolves = new_wolves

    # Update best solution
    current = min(wolves, key=fitness)
    if fitness(current) < fitness(best):
        best = current

# 7. Output the best solution
print("Best solution:", format(best, ".6e"))
print("Minimum fitness:", format(fitness(best), ".6e"))
print("\n1BF24CS262 SAHIL BISWAS\n")