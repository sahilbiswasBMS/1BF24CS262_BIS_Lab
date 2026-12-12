import random

random.seed(42)

# 1. Define the problem: minimize f(x, y) = x^2 + y^2 (minimum is 0 at (0, 0))
def fitness(p):
    return p[0]**2 + p[1]**2

# 2. Initialize parameters
n = int(input("Enter number of particles: "))
T = int(input("Enter iterations: "))

w = 0.3          # inertia weight
c1 = c2 = 2      # cognitive and social coefficients

# 3. Initialize particles with random positions and velocities
x = [[random.uniform(-10, 10) for _ in range(2)]
     for _ in range(n)]                       # positions
v = [[random.uniform(-1, 1) for _ in range(2)]
     for _ in range(n)]                       # velocities

pbest = [p[:] for p in x]                     # personal best of each particle
gbest = min(pbest, key=fitness)[:]            # global best of the swarm

# 6. Iterate
for _ in range(T):
    for i in range(n):
        for j in range(2):

            r1 = random.random()
            r2 = random.random()

            # 5. Update velocity using pbest and gbest
            v[i][j] = (
                w * v[i][j]
                + c1 * r1 * (pbest[i][j] - x[i][j])
                + c2 * r2 * (gbest[j] - x[i][j])
            )

            # 5. Update position (kept within bounds [-10, 10])
            x[i][j] = max(-10, min(10, x[i][j] + v[i][j]))

        # 4. Evaluate fitness and update personal best
        if fitness(x[i]) < fitness(pbest[i]):
            pbest[i] = x[i][:]

    # Update global best
    gbest = min(pbest, key=fitness)[:]

# 7. Output the best solution
print("Best x:", format(gbest[0], ".6e"))
print("Best y:", format(gbest[1], ".6e"))
print("Minimum fitness:", format(fitness(gbest), ".6e"))
print("\n1BF24CS262 SAHIL BISWAS\n")