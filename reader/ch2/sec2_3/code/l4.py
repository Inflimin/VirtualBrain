import numpy as np

rng = np.random.default_rng(2)
n = 200000                               # number of coarse paths

W = [np.zeros(n)]                        # the coarse path, four steps of length 1/4
for i in range(4):
    W.append(W[i] + 0.5 * rng.standard_normal(n))

W3 = 0.5 * (W[1] + W[2]) + 0.5 * 0.5 * rng.standard_normal(n)   # W(3/8)
W5 = 0.5 * (W[2] + W[3]) + 0.5 * 0.5 * rng.standard_normal(n)   # W(5/8)

a, b, c = np.sum(W3 * W3) / n, np.sum(W5 * W5) / n, np.sum(W3 * W5) / n
print(f"{a:.3f} {b:.3f} {c:.3f}")
