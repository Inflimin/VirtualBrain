import numpy as np

rng = np.random.default_rng(11)
n = 100000                                  # number of paths
T = 1.0

for L in [4, 1000]:
    dt = T / L
    W = np.zeros(n)                         # n paths at once, all at 0
    for i in range(L):
        W = W + np.sqrt(dt) * rng.standard_normal(n)     # one step for every path
        if i + 1 == L // 2:
            Whalf = W                       # the n values of W(T/2)
    print(L, round(np.sum(W * W) / n, 3), round(np.sum(Whalf * W) / n, 3))

A = np.sqrt(0.5) * rng.standard_normal(n)   # W(1/2) drawn on its own
B = np.sqrt(1.0) * rng.standard_normal(n)   # W(1) drawn on its own
print("separate draws", round(np.sum(A * B) / n, 3))
