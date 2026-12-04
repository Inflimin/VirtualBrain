import numpy as np
L=4096
for seed in range(1,40):
    rng=np.random.default_rng(seed)
    W=np.concatenate([[0],np.cumsum(np.sqrt(1/L)*rng.standard_normal(L))])
    q=W[:L//4+1]
    print(seed, round(W[L//4],3), round(W.min(),2), round(W.max(),2), round(q.min(),2), round(q.max(),2), round(W[-1],2))
