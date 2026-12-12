import random
random.seed(42)

# 1. Define the problem: maximize f(x) = -x^2 + 10x, x in [0, 15]
def fitness(chromosome):
    x = int(chromosome, 2)
    return -x * x + 10 * x

# 2. Initialize parameters
n = int(input("Enter population size: "))
T = int(input("Enter generations: "))
pc = 0.8      # crossover rate
pm = 0.05     # mutation rate

# 3. Create initial population (4-bit binary chromosomes)
population = [format(random.randrange(16), '04b') for _ in range(n)]
best = max(population, key=fitness)

for _ in range(T):
    new_population = [best]                      # elitism: keep the best
    while len(new_population) < n:
        # 5. Selection: tournament of size 2
        p1 = max(random.sample(population, 2), key=fitness)
        p2 = max(random.sample(population, 2), key=fitness)

        # 6. Crossover: single point
        child = p1
        if random.random() < pc:
            k = random.randint(1, 3)
            child = p1[:k] + p2[k:]

        # 7. Mutation: bit flip
        child = ''.join(str(1 - int(b)) if random.random() < pm else b
                        for b in child)
        new_population.append(child)

    population = new_population                  # 8. Next generation
    candidate = max(population, key=fitness)     # 4. Evaluate fitness
    if fitness(candidate) > fitness(best):
        best = candidate

# 9. Output the best solution
print("Best chromosome:", best)
print("Best value of x:", int(best, 2))
print("Maximum fitness:", fitness(best))
print("\n1BF24CS262 SAHIL BISWAS\n")