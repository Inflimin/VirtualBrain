import numpy as np

# area under f(x(s), s) = -exp(-s) from 0 to 1, midpoint rule, 1000 strips
n = 1000
width = 1.0 / n
mid = (np.arange(n) + 0.5) * width
area = np.sum(-np.exp(-mid)) * width
print("area  =", round(area, 4))
print("1 + area =", round(1 + area, 4))

# Euler for dx/dt = -x, x(0) = 1, step 0.0001
h = 0.0001
x = 1.0
for _ in range(10000):
    x = x + h * (-x)
print("Euler x(1) =", round(x, 4))
