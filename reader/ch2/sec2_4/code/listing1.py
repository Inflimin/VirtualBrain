import numpy as np

rng = np.random.default_rng(24)
n = 200000                          # how many pairs we draw

# W(1/8), and W(1/4) = W(1/8) plus an independent step of variance 1/8
W8 = np.sqrt(1/8) * rng.standard_normal(n)
W4 = W8 + np.sqrt(1/8) * rng.standard_normal(n)

V_half = 2 * W8                     # V(1/2), with V(t) = 2 W(t/4)
V_one = 2 * W4                      # V(1)
M_one = 4 * W4                      # the equal magnification, 4 W(1/4)

print("variance of V(1):   ", f"{np.sum(V_one**2) / n:.2f}")
print("average V(1/2)V(1): ", f"{np.sum(V_half * V_one) / n:.2f}")
print("variance of 4W(1/4):", f"{np.sum(M_one**2) / n:.2f}")
