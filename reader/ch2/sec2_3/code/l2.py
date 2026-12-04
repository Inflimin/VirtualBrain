import numpy as np

rng = np.random.default_rng(5)
n = 200000                               # how many times we repeat the experiment
dt = 0.25

dW = np.sqrt(dt) * rng.standard_normal(n)     # the old increment, N(0, dt)
Y = 0.5 * np.sqrt(dt) * rng.standard_normal(n)  # the random shift, N(0, dt/4)

for name, shift in [("average only", 0.0), ("with shift", Y)]:
    left = 0.5 * dW + shift              # W(middle) - W(t_i)
    right = 0.5 * dW - shift             # W(t_i+1) - W(middle)
    a, b, c = np.sum(left**2) / n, np.sum(right**2) / n, np.sum(left * right) / n
    print(name, f"{a:.3f} {b:.3f} {c:.4f}")
