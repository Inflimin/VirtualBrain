import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({"font.size": 11, "text.usetex": False, "mathtext.fontset": "cm",
                     "font.family": "serif", "axes.linewidth": 0.8})

rng = np.random.default_rng(3)
T, L = 1.0, 4
dt = T / L
W = np.zeros(L + 1)
for i in range(L):
    W[i + 1] = W[i] + np.sqrt(dt) * rng.standard_normal()
t4 = np.linspace(0, T, L + 1)

def refine(W, dt, rng):
    Lc = len(W) - 1
    out = np.zeros(2 * Lc + 1)
    for i in range(Lc):
        eta = rng.standard_normal()
        out[2 * i] = W[i]
        out[2 * i + 1] = 0.5 * (W[i] + W[i + 1]) + 0.5 * np.sqrt(dt) * eta
    out[2 * Lc] = W[Lc]
    return out

W8 = refine(W, dt, rng)
t8 = np.linspace(0, T, 9)
levels = {4: (t4, W), 8: (t8, W8)}
Wc, dtc = W8, dt / 2
for Lc in (16, 32, 64, 128, 256, 512):
    Wc = refine(Wc, dtc, rng)
    dtc /= 2
    levels[Lc] = (np.linspace(0, T, Lc + 1), Wc)

def style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xlim(-0.03, 1.05)
    ax.set_xticks(t4)
    ax.set_xticklabels(["$t_0$", "$t_1$", "$t_2$", "$t_3$", "$t_4$"])
    ax.set_yticks([0])
    ax.axhline(0, color="black", lw=0.5)
    ax.set_xlabel("time")
    ax.set_ylabel("$W$", rotation=0, labelpad=10)
    ax.set_ylim(-1.0, 1.35)

mid = 0.5 * (W[:-1] + W[1:])
tm = 0.5 * (t4[:-1] + t4[1:])

# a: the average lies on the chord
fig, ax = plt.subplots(figsize=(6.2, 3.6))
ax.plot(t4, W, "-", color="black", lw=1.2)
ax.plot(t4, W, "o", color="black", ms=5.5)
ax.plot(tm, mid, "o", mfc="white", mec="black", ms=6.5, mew=1.2)
ax.annotate("average of the two neighbours", xy=(tm[0], mid[0]), xytext=(0.0, 1.2),
            arrowprops=dict(arrowstyle="-", lw=0.8), fontsize=10)
style(ax)
fig.tight_layout()
fig.savefig("../figs/s23_a.png", dpi=200); fig.savefig("../figs/s23_a.pdf")
plt.close(fig)

# b: the shifts
fig, ax = plt.subplots(figsize=(6.2, 3.6))
ax.plot(t8, W8, "-", color="black", lw=1.2)
ax.plot(t4, W, "o", color="black", ms=5.5)
ax.plot(tm, mid, "o", mfc="white", mec="black", ms=6.5, mew=1.2)
ax.plot(tm, W8[1::2], "s", color="black", ms=5.5)
for x, a, b in zip(tm, mid, W8[1::2]):
    ax.annotate("", xy=(x, b), xytext=(x, a), arrowprops=dict(arrowstyle="->", lw=0.9, shrinkA=4, shrinkB=4))
ax.text(tm[2], -0.92, "random shift", fontsize=10, ha="center", va="center")
style(ax)
fig.tight_layout()
fig.savefig("../figs/s23_b.png", dpi=200); fig.savefig("../figs/s23_b.pdf")
plt.close(fig)

# c: the same path at several resolutions
fig, ax = plt.subplots(figsize=(6.2, 3.6))
ax.plot(*levels[512], "-", color="black", lw=0.7)
ax.plot(*levels[32], "--", color="black", lw=1.0)
ax.plot(*levels[4], "-", color="black", lw=1.6)
ax.plot(t4, W, "o", color="black", ms=5.5)
style(ax)
ax.text(1.0, W[-1] - 0.25, "", fontsize=10)
fig.tight_layout()
fig.savefig("../figs/s23_c.png", dpi=200); fig.savefig("../figs/s23_c.pdf")
plt.close(fig)
print(np.round(W,3), np.round(W8,3))
print([ (k, round(float(v[1].max()),3), round(float(v[1].min()),3)) for k,v in levels.items()])
