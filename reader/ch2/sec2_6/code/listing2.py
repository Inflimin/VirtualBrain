import numpy as np

rng = np.random.default_rng(4)
M = 10**6                            # a million draws
dt = 0.01
Z = rng.standard_normal(M)           # standard normal numbers
dW = np.sqrt(dt) * Z                 # increments of length dt

print("E[Z^4]  ~", round(np.sum(Z**4) / M, 2))
print("E[dW^4] ~", round(np.sum(dW**4) / M, 6), "  3 dt^2 =", round(3 * dt**2, 6))
