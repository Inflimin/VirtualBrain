import numpy as np

def inside(a):
    # area under the standard bell between -a and a, in 1000 thin strips
    ds = 2 * a / 1000                # width of one strip
    s = -a + ds / 2                  # middle of the first strip
    total = 0.0
    for k in range(1000):
        total = total + np.exp(-s**2 / 2) / np.sqrt(2 * np.pi) * ds
        s = s + ds
    return total

print("band of half width 1:", f"{1 - inside(1.0):.4f}")
for n in [2, 10, 100, 1000]:
    print(n, f"{1 - inside(1 / n):.4f}", f"{1 - 0.7979 / n:.4f}")
