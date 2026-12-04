import numpy as np

rng = np.random.default_rng(12)
n = 200000
dt = 0.25
dW = np.sqrt(dt) * rng.standard_normal(n)

for alpha in [0.5, 0.3]:
    Y = np.sqrt(alpha * (1 - alpha) * dt) * rng.standard_normal(n)
    left = alpha * dW + Y                # W(new point) - W(t_i)
    right = (1 - alpha) * dW - Y         # W(t_i+1) - W(new point)
    a, b, c = np.sum(left**2) / n, np.sum(right**2) / n, np.sum(left * right) / n
    print(alpha, f"{a:.3f} {b:.3f} {c:.4f}")
