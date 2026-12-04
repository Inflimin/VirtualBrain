import numpy as np

rng = np.random.default_rng(3)
T, L = 1.0, 4
dt = T / L

W = np.zeros(L + 1)                      # W[i] is W(t_i), and W[0] = 0
for i in range(L):
    W[i + 1] = W[i] + np.sqrt(dt) * rng.standard_normal()

Wfine = np.zeros(2 * L + 1)              # the finer path has 2L steps
for i in range(L):
    eta = rng.standard_normal()          # a fresh sample, N(0,1)
    Wfine[2 * i] = W[i]                  # the old dot stays where it is
    Wfine[2 * i + 1] = 0.5 * (W[i] + W[i + 1]) + 0.5 * np.sqrt(dt) * eta
Wfine[2 * L] = W[L]

print(np.round(W, 3))
print(np.round(Wfine, 3))
