import random

# Distance matrix
distance = [
    [0, 2, 9, 10, 7],
    [2, 0, 6, 4, 3],
    [9, 6, 0, 8, 5],
    [10, 4, 8, 0, 6],
    [7, 3, 5, 6, 0]
]

# ACO parameters
n = 5
ants = 5
iterations = 50
alpha = 1
beta = 2
rho = 0.5
Q = 100

# Initialize pheromone
pheromone = [[1.0 for j in range(n)] for i in range(n)]

best_tour = None
best_distance = float('inf')

# ACO iterations
for iteration in range(iterations):

    all_tours = []
    all_lengths = []

    # Each ant constructs a tour
    for ant in range(ants):

        start = random.randint(0, n - 1)
        tour = [start]
        unvisited = list(range(n))
        unvisited.remove(start)

        while unvisited:

            current = tour[-1]
            weights = []

            for city in unvisited:
                eta = 1 / distance[current][city]
                weight = (pheromone[current][city] ** alpha) * (eta ** beta)
                weights.append(weight)

            next_city = random.choices(unvisited, weights=weights)[0]

            tour.append(next_city)
            unvisited.remove(next_city)

        tour.append(start)

        # Calculate tour distance
        length = sum(
            distance[tour[i]][tour[i + 1]]
            for i in range(n)
        )

        all_tours.append(tour)
        all_lengths.append(length)

        # Update best solution
        if length < best_distance:
            best_distance = length
            best_tour = tour[:]

    # Evaporate pheromone
    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= (1 - rho)

    # Deposit pheromone
    for tour, length in zip(all_tours, all_lengths):
        for i in range(n):
            a = tour[i]
            b = tour[i + 1]

            pheromone[a][b] += Q / length
            pheromone[b][a] += Q / length

# Display result
print("Best Tour:", best_tour)
print("Shortest Distance:", best_distance)
