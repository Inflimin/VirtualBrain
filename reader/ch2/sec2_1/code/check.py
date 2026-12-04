import numpy as np

rng = np.random.default_rng(7)
n = 200000                         # how many pairs we draw

for s, t in [(0.5, 1.0), (0.25, 0.75)]:
    Ws = np.sqrt(s) * rng.standard_normal(n)              # W(s), a normal variable with variance s
    jump = np.sqrt(t - s) * rng.standard_normal(n)        # the rest, independent of W(s)
    Wt = Ws + jump                                        # W(t)
    print(s, t, f"{np.sum(Ws * Wt) / n:.2f}", min(s, t))
