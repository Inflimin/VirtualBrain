# pictures for lesson 2.4: seed 14, L = 4096 steps on [0,1] (the reader's path)
import os, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 12, "mathtext.fontset": "cm", "font.family": "serif"})
OUT = os.path.dirname(os.path.abspath(__file__))
L = 4096
q = L // 4
t = np.linspace(0, 1, L + 1)

def path(seed):
    rng = np.random.default_rng(seed)
    return np.concatenate([[0], np.cumsum(np.sqrt(1 / L) * rng.standard_normal(L))])

def style(ax, xt, xl, ylim, xlabel, ylabel):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.axhline(0, color="k", lw=0.5, ls=(0, (1, 3)))
    ax.set_xticks(xt); ax.set_xticklabels(xl)
    ax.set_ylim(*ylim); ax.set_xlim(0, 1.0)
    ax.set_xlabel(xlabel); ax.set_ylabel(ylabel)

def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name + ".png"), dpi=150)
    plt.close(fig)

# whole path with the first quarter thick, three different paths (seed 14 is the reader's)
for i, seed in enumerate((14, 22, 8), 1):
    W = path(seed)
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(t, W, "k", lw=0.8)
    ax.plot(t[:q + 1], W[:q + 1], "k", lw=2.6)
    style(ax, [0.25, 1.0], ["1/4", "1"], (-1.6, 1.6), "t", "W(t)")
    ax.set_title("a path of the grain, first quarter thick")
    save(fig, f"paths-{i}")

# the thick piece: time stretched by 4, heights stretched by a
W = path(14)
lo, hi = W.min(), W.max()
for a in (1, 2, 3, 4):
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.axhline(lo, color="k", lw=0.8, ls="--")
    ax.axhline(hi, color="k", lw=0.8, ls="--")
    ax.plot(t[:q + 1] * 4, a * W[:q + 1], "k", lw=1.1)
    ax.text(0.99, hi + 0.06, "range of the whole path", ha="right", va="bottom", fontsize=10)
    style(ax, [1.0], ["1"], (-1.6, 2.6), "t", "heights stretched by %d" % a)
    ax.set_ylabel("height")
    ax.set_title("time stretched by 4, heights by %d" % a)
    save(fig, f"stretch-{a}")

# similar at every magnification: time by k, heights by sqrt(k)
for k in (1, 4, 16, 64):
    n = L // k
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(t[:n + 1] * k, np.sqrt(k) * W[:n + 1], "k", lw=1.0)
    style(ax, [1.0], ["1"], (-1.6, 1.6), "t", "height")
    ax.set_title("first 1/%d of the path: time by %d, heights by %d" % (k, k, int(round(np.sqrt(k)))) if k > 1 else "the whole path")
    save(fig, f"zoom-{k}")
