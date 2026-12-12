import random

random.seed(42)

# 1. Define the problem: minimize f(x) = x^2 - 4x + 4 (minimum is 0 at x = 2)
def fitness(x):
    return x*x - 4*x + 4

# 2. Initialize parameters
n = int(input("Enter grid size: "))
T = int(input("Enter iterations: "))

# 3. Initialize population: n x n grid of cells with random values
grid = [[random.uniform(-10, 10) for _ in range(n)]
        for _ in range(n)]

# 4. Evaluate fitness: best cell so far
best = min(
    (x for row in grid for x in row),
    key=fitness
)

for _ in range(T):          # 6. Iterate

    # Separate grid so that all cells update simultaneously
    new_grid = [[0.0]*n for _ in range(n)]

    for i in range(n):
        for j in range(n):

            neighbors = []

            # Moore neighborhood: the 8 surrounding cells (wrap-around grid)
            for di in [-1, 0, 1]:
                for dj in [-1, 0, 1]:

                    if di != 0 or dj != 0:

                        r = (i+di) % n
                        c = (j+dj) % n

                        neighbors.append(grid[r][c])

            # Find the best neighboring cell
            local_best = min(neighbors, key=fitness)

            # Calculate the neighborhood average
            average = sum(neighbors)/len(neighbors)

            # 5. Update state: keep the best of current cell, best neighbor, average
            candidates = [
                grid[i][j], local_best, average
            ]

            new_grid[i][j] = min(candidates, key=fitness)

    # Apply all state updates simultaneously
    grid = new_grid

    # Update best solution
    current = min(
        (x for row in grid for x in row),
        key=fitness
    )

    if fitness(current) < fitness(best):
        best = current

# 7. Output the best solution
print("Total number of cells:", n*n)
print("Best solution:", format(best, ".6f"))
print("Minimum fitness:", format(fitness(best), ".6f"))
print("\n1BF24CS262 SAHIL BISWAS\n")