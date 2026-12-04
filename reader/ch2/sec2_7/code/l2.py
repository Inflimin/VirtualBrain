import numpy as np

t = 0.5
phi = lambda s: np.cos(s)            # a smooth function
print("phi(t) =", round(phi(t), 4))

def spike(s, h):                     # the tent: height 1/h at t, zero beyond t-h and t+h
    return np.maximum(0.0, (h - abs(s - t)) / h**2)

for h in [0.5, 0.1, 0.01, 0.001]:
    n = 2000                         # thin strips between t-h and t+h
    ds = 2 * h / n                   # width of one strip
    area, total = 0.0, 0.0
    for k in range(n):
        s = t - h + (k + 0.5) * ds   # the middle of strip number k
        area = area + spike(s, h) * ds
        total = total + spike(s, h) * phi(s) * ds
    print(f"h = {h:5.3f}  area = {area:.4f}  integral with phi = {total:.4f}")
