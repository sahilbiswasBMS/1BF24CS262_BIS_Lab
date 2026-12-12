import random
import math

random.seed(42)

# 1. Define the problem: minimize f(x) = x^2 (minimum is 0 at x = 0)
def fitness(x):
    return x*x

# 2. Initialize parameters
n = int(input("Enter number of nests: "))
T = int(input("Enter iterations: "))

pa = 0.25      # probability of discovering a cuckoo egg
alpha = 1      # step size
lam = 1.5      # Levy exponent

# Mantegna's standard deviation for Levy steps
sigma = (
    (math.gamma(1+lam) * math.sin(math.pi*lam/2))
    /
    (math.gamma((1+lam)/2) * lam * 2**((lam-1)/2))
)**(1/lam)

def levy_flight():
    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)

    while v == 0:
        v = random.gauss(0, 1)

    return u / abs(v)**(1/lam)

# 3. Initialize population: nests with random positions
nests = [random.uniform(-10, 10) for _ in range(n)]

# 4. Evaluate fitness
best = min(nests, key=fitness)

for _ in range(T):          # 7. Iterate

    # 5. Generate a new solution using Levy flight: x_new = x + alpha * Levy(lambda)
    x = random.choice(nests)
    candidate = x + alpha * levy_flight()
    candidate = max(-10, min(10, candidate))

    # Select a random host nest and replace it if the new egg is better
    j = random.randrange(n)
    if fitness(candidate) < fitness(nests[j]):
        nests[j] = candidate

    # Rank nests according to fitness
    nests.sort(key=fitness)

    # 6. Abandon the worst nests and replace them with new random positions
    k = int(pa*n)
    for i in range(n-k, n):
        nests[i] = random.uniform(-10, 10)

    # Update best solution
    current = min(nests, key=fitness)
    if fitness(current) < fitness(best):
        best = current

# 8. Output the best solution
print("Best solution:", format(best, ".6f"))
print("Minimum fitness:", format(fitness(best), ".6f"))
print("\n1BF24CS262 SAHIL BISWAS\n")