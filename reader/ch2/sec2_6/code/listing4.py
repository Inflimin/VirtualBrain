import numpy as np

rng = np.random.default_rng(11)
T, Lfine = 1.0, 2**14
dW = np.sqrt(T / Lfine) * rng.standard_normal(Lfine)   # increments on the finest grid
W = np.concatenate(([0.0], np.cumsum(dW)))             # W(t_i), with W(0) = 0

print("L      sum sq   max    sum abs   sum sq/max   expected sum abs")
for L in [4, 16, 64, 256, 1024, 4096, 16384]:
    Wc = W[::Lfine // L]                 # keep every (Lfine/L)-th point: a path on the coarser grid
    d = np.abs(Wc[1:] - Wc[:-1])         # |W(t_(i+1)) - W(t_i)|
    print(L, round(np.sum(d**2), 3), round(np.max(d), 3), round(np.sum(d), 2),
          round(np.sum(d**2) / np.max(d), 2), round(np.sqrt(2 * L * T / np.pi), 2))
