import random

def fitness(x, y):
    return x**2 + y**2

n = 10
iterations = 50
w = 0.5
c1 = 1.5
c2 = 1.5

particles = []

for i in range(n):
    x = random.uniform(-10, 10)
    y = random.uniform(-10, 10)

    vx = random.uniform(-1, 1)
    vy = random.uniform(-1, 1)

    particles.append([x, y, vx, vy, x, y])

gbest = max(particles, key=lambda p: fitness(p[4], p[5]))[:]

for t in range(iterations):

    for p in particles:

        x, y, vx, vy, px, py = p

        r1 = random.random()
        r2 = random.random()

        vx = w * vx + c1 * r1 * (px - x) + c2 * r2 * (gbest[4] - x)
        vy = w * vy + c1 * r1 * (py - y) + c2 * r2 * (gbest[5] - y)

        x = x + vx
        y = y + vy

        if fitness(x, y) > fitness(px, py):
            px, py = x, y

        p[:] = [x, y, vx, vy, px, py]

        if fitness(px, py) > fitness(gbest[4], gbest[5]):
            gbest = p[:]

print("Best X:", gbest[4])
print("Best Y:", gbest[5])
print("Maximum Fitness:", fitness(gbest[4], gbest[5]))