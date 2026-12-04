import numpy as np

T = 1.0
for L in [10, 50, 250]:
    dt = T / L
    t = dt * np.arange(L + 1)                   # the points t_0, ..., t_L
    f = np.sin(2 * np.pi * t)                   # f(t_i)
    jumps = np.abs(f[1:] - f[:-1])              # |f(t_(i+1)) - f(t_i)|
    print(L, round(np.sum(jumps), 4), round(np.sum(jumps**2), 4))
print("bound T max|f'| =", round(2 * np.pi, 4))
