import numpy as np

T, L = 1.0, 1000
dt = T / L                            # one thousandth
rng = np.random.default_rng(8)

W = [0.0]
for i in range(L):
    W.append(W[i] + np.sqrt(dt) * rng.standard_normal())

dots = [W[i] for i in range(0, L + 1, 100)]       # every hundredth value: 11 dots, 0.1 apart
print("sqrt(dt) =", round(np.sqrt(dt), 4))
print("W(T) =", round(W[L], 3))
print("largest value of the whole path =", round(max(W), 3))
print("largest of the eleven dots      =", round(max(dots), 3))
