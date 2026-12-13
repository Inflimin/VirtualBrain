def euler(f, x0, T, h):
    n = int(round(T / h))
    x, t = x0, 0.0
    for _ in range(n):
        x = x + h * f(x, t)
        t = t + h
    return x

f = lambda x, t: t - x**2
reference = euler(f, 0.0, 2.0, 0.0001)
print("reference x(2) =", round(reference, 4))
print("  h        steps   Euler x(2)   error")
for h in (0.25, 0.1, 0.01, 0.001):
    xe = euler(f, 0.0, 2.0, h)
    print(f"{h:6.3f} {int(round(2/h)):8d} {xe:12.4f} {xe - reference:+9.4f}")
