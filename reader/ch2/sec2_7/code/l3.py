import numpy as np

rng = np.random.default_rng(5)
sigma, dt, runs = 0.3, 0.001, 20000
x = np.ones(runs)                          # every run starts at x(0) = 1
for n in range(1000):                      # 1000 steps of length 0.001 reach t = 1
    dW = np.sqrt(dt) * rng.standard_normal(runs)   # the push: increment of W
    x = x - x * dt + sigma * dW            # Euler step with the push
mean = np.sum(x) / runs
print("average of x(1):", round(mean, 4), " e^-1 =", round(np.exp(-1), 4))
print("variance of x(1):", round(np.sum((x - mean)**2) / runs, 4))
print("sigma^2 (1 - e^-2)/2:", round(sigma**2 * (1 - np.exp(-2)) / 2, 4))
print("long time, standard deviation:", round(sigma / np.sqrt(2), 4))
