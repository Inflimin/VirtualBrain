import numpy as np

rng = np.random.default_rng(5)
T, n = 1.0, 20000                    # n sampled paths
print("L     mean    variance   2 T dt   P(|S-T|>=0.1)   Chebyshev")
for L in [100, 1000]:
    dt = T / L
    dW = np.sqrt(dt) * rng.standard_normal((n, L))   # one row of L increments per path
    S = np.sum(dW**2, axis=1)                        # sum of squared increments, one per path
    outside = np.sum(np.abs(S - T) >= 0.1) / n       # fraction of paths with S at least 0.1 from T
    print(L, round(np.mean(S), 3), round(np.var(S), 5), 2 * T * dt, outside, round(2 * T * dt / 0.1**2, 2))
