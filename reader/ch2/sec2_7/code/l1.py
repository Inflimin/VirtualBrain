import numpy as np

rng = np.random.default_rng(3)
n = 200000                 # how many runs we draw
dt = 0.05                  # W is drawn on a grid with this step
h = 0.1                    # two grid steps
t = 0.5

# W at the times 0, 0.05, 0.10, ..., 1.00, one row for each run
steps = np.sqrt(dt) * rng.standard_normal((n, 20))
W = np.concatenate([np.zeros((n, 1)), np.cumsum(steps, axis=1)], axis=1)

i = round(t / dt)          # position of t on the grid
D_t = (W[:, i + 2] - W[:, i]) / h          # (W(t+h) - W(t)) / h
print("variance of the quotient:", round(np.sum(D_t**2) / n, 2), " 1/h =", round(1 / h, 2))
for s in [0.5, 0.45, 0.4, 0.3]:
    j = round(s / dt)
    D_s = (W[:, j + 2] - W[:, j]) / h      # (W(s+h) - W(s)) / h
    print(f"s = {s:4.2f}  average of the product = {np.sum(D_t * D_s) / n:5.2f}")
