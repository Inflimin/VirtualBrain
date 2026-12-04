import math, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,"figure.facecolor":"white"})
OUT = "."
L = 2**20; dt = 1.0/L
rng = np.random.default_rng(25)
xi = rng.standard_normal(L)
W = np.concatenate([[0], np.cumsum(np.sqrt(dt)*xi)])
t = np.arange(L+1)*dt

def save(fig, name):
    fig.savefig(f"{OUT}/{name}.png", dpi=150); plt.close(fig)

# zoom frames: the first 1/z of the time
for z in [1, 4, 16, 64, 256]:
    m = L//z
    stride = max(1, m//16384)
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(t[:m+1:stride], W[:m+1:stride], "k", lw=0.8)
    ax.axhline(0, color="k", lw=0.5)
    ax.set_xlabel("t"); ax.set_ylabel("W(t)")
    ax.set_title("the first 1/%d of the time, 0 to %.4g" % (z, m*dt) if z > 1 else "the whole time, 0 to 1")
    fig.tight_layout(); save(fig, f"zoom-{z}")
    print("zoom", z, "max |W| on piece", round(float(np.abs(W[:m+1]).max()), 4), "range", round(float(W[:m+1].min()),4), round(float(W[:m+1].max()),4))

# chord slopes at h = 2^-k, k = 1..20, shown up to k
ks = np.arange(1, 21); hs = 2.0**(-ks)
q = np.array([W[int(round(h/dt))]/h for h in hs])
print("chord slopes", np.round(q, 2))
for K in [4, 8, 12, 16, 20]:
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(ks[:K], q[:K], "k-o", ms=3.5, lw=0.8, label="W(h)/h, the path")
    ax.plot(ks[:K], np.sin(hs[:K])/hs[:K], "k--", lw=1.1, label="sin(h)/h")
    ax.axhline(0, color="k", lw=0.5)
    ax.set_xlim(0, 21); ax.set_ylim(-700, 700)
    ax.set_xticks([1, 5, 10, 15, 20]); ax.set_xlabel("k, where h = 2^(-k)"); ax.set_ylabel("chord slope from the origin")
    ax.legend(loc="upper left", frameon=False)
    fig.tight_layout(); save(fig, f"chord-{K}")

# bell with the band of half width 1/n
x = np.linspace(-3, 3, 600); p = np.exp(-x**2/2)/np.sqrt(2*np.pi)
for n in [2, 4, 10, 50]:
    a = 1.0/n
    prob_out = math.erfc(a/math.sqrt(2))
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(x, p, "k", lw=1.2)
    xs = np.linspace(-a, a, 200)
    ax.fill_between(xs, np.exp(-xs**2/2)/np.sqrt(2*np.pi), color="0.8", hatch="///", edgecolor="k", lw=0.5)
    ax.set_xlabel("x"); ax.set_ylabel("density of W(1)")
    ax.set_xticks([-2, -1, 0, 1, 2]); ax.set_yticks([0, 0.2, 0.4]); ax.set_ylim(0, 0.45)
    ax.set_title("n = %d: band from -1/%d to 1/%d, area outside %.4f" % (n, n, n, prob_out))
    fig.tight_layout(); save(fig, f"bell-{n}")
    print("bell", n, "outside", round(prob_out, 4), "bound", round(1-math.sqrt(2/math.pi)/n, 4))
print("2/sqrt(2pi)", math.sqrt(2/math.pi))
print("P(|Y|>1)", math.erfc(1/math.sqrt(2)))
for n in [2,10,100,1000]: print(n, round(math.erfc(1/n/math.sqrt(2)),4))
