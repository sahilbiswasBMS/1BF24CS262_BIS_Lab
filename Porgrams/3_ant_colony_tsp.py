import random

random.seed(42)

# 1. Define the problem: a set of cities with their coordinates
n = int(input("Enter number of cities: "))

cities = []
print("Enter city coordinates:")
for _ in range(n):
    x, y = map(float, input().split())
    cities.append((x, y))

# 2. Initialize parameters
ants = int(input("Enter number of ants: "))
T = int(input("Enter iterations: "))

alpha = 1      # importance of pheromone
beta = 2       # importance of heuristic information (1/distance)
rho = 0.5      # evaporation rate
Q = 1          # pheromone deposit constant

# Distance matrix using the Euclidean formula
D = [[0.0] * n for _ in range(n)]
for i in range(n):
    for j in range(n):
        x1, y1 = cities[i]
        x2, y2 = cities[j]
        D[i][j] = ((x1 - x2)**2 + (y1 - y2)**2) ** 0.5

# Initial pheromone value on every edge
tau = [[1.0] * n for _ in range(n)]

best_path = []
best_length = float('inf')

# 5. Iterate
for _ in range(T):

    tours = []

    # 3. Construct solutions: each ant builds a tour
    for _ in range(ants):

        path = [0]                         # start from city 0
        unvisited = list(range(1, n))

        while unvisited:
            i = path[-1]

            # weight = (pheromone ^ alpha) * ((1/distance) ^ beta)
            weights = [
                tau[i][j]**alpha * (1 / D[i][j])**beta
                for j in unvisited
            ]

            # probability = weight / sum of weights
            probabilities = [w / sum(weights) for w in weights]

            # choose the next city probabilistically
            j = random.choices(unvisited, weights=probabilities, k=1)[0]

            path.append(j)
            unvisited.remove(j)

        # Return to the starting city
        path.append(0)

        # Tour length = sum of distances between consecutive cities
        length = sum(D[path[k]][path[k + 1]] for k in range(n))

        tours.append((path, length))

        # Keep track of the best solution found
        if length < best_length:
            best_length = length
            best_path = path[:]

    # 4. Update pheromones
    # a) Evaporation: tau = (1 - rho) * tau
    for i in range(n):
        for j in range(n):
            tau[i][j] *= (1 - rho)

    # b) Deposit: each ant adds Q / length on the edges of its tour
    for path, length in tours:
        for k in range(n):
            i, j = path[k], path[k + 1]
            tau[i][j] += Q / length
            tau[j][i] += Q / length

# 6. Output the best solution
print("Best path:", end=" ")
print(*[i + 1 for i in best_path], sep=" -> ")
print("Minimum distance:", round(best_length, 4))
print("\n1BF24CS262 SAHIL BISWAS\n")