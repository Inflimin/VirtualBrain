import numpy as np

T, dt, sigma, nruns = 5.0, 0.001, 0.3, 5
n = int(round(T / dt))
rng = np.random.default_rng(11)
add = np.empty((nruns, n + 1)); add[:, 0] = 1.0
mul = np.empty((nruns, n + 1)); mul[:, 0] = 1.0
for k in range(n):
    z = rng.standard_normal(nruns)
    add[:, k + 1] = add[:, k] - add[:, k] * dt + sigma * np.sqrt(dt) * z
    mul[:, k + 1] = mul[:, k] - mul[:, k] * dt - sigma * mul[:, k] * np.sqrt(dt) * z

t = np.linspace(0, T, n + 1)
i3 = int(round(3 / dt))
print("exp(-1) =", round(np.exp(-1), 3), " exp(-5) =", round(np.exp(-5), 4))
print("additive, x(5) of the five runs:", np.round(add[:, -1], 2))
print("additive, first time below zero:", np.round([t[np.argmax(r < 0)] for r in add], 2))
print("additive, spread at t = 3:", round(add[:, i3].std(), 2))
print("fluctuating rate, x(5):", np.round(mul[:, -1], 4))
print("fluctuating rate, spread at t = 3:", round(mul[:, i3].std(), 3))
print("fluctuating rate, minimum over all runs:", round(mul.min(), 4))
