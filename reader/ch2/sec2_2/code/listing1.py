import numpy as np

T, L = 1.0, 10
dt = T / L                            # length of one step, 0.1
rng = np.random.default_rng(5)        # the random numbers start from the seed 5

W = [0.0]                             # W_0 = 0
for i in range(L):
    xi = rng.standard_normal()                # one sample xi_i of N(0,1)
    W.append(W[i] + np.sqrt(dt) * xi)         # W_{i+1} = W_i + sqrt(dt) xi_i
    print(i, round(xi, 3), round(W[i + 1], 3))
print("sqrt(dt) =", round(np.sqrt(dt), 4))
