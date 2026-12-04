import numpy as np

rng = np.random.default_rng(25)
L = 2**20                       # 1048576 steps on [0, 1]
dt = 1.0 / L
xi = rng.standard_normal(L)     # one standard normal per step

W = 0.0
at = {}                         # position of the path at the times we need
for i in range(L):
    W = W + np.sqrt(dt) * xi[i]
    at[i + 1] = W

print(" n        h        W(h)    W(h)/h   sin(h)/h")
for n in [2, 4, 8, 16, 32]:
    h = 1.0 / n**4
    w = at[round(h / dt)]
    print(f"{n:2d} {h:11.7f} {w:9.5f} {w / h:9.2f} {np.sin(h) / h:9.6f}")
