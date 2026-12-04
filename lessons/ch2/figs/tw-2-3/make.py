import numpy as np, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
OUT = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.size": 11, "mathtext.fontset": "cm", "font.family": "serif", "axes.linewidth": 0.8})

T, L = 1.0, 4
dt = T / L
rng = np.random.default_rng(3)
xi0 = None
W = np.zeros(L + 1)
for i in range(L):
    z = rng.standard_normal()
    if i == 0: xi0 = z
    W[i + 1] = W[i] + np.sqrt(dt) * z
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
levels = {4: W, 8: W8}
Wc, dtc = W8, dt / 2
for Lc in (16, 32, 64, 128, 256, 512):
    Wc = refine(Wc, dtc, rng); dtc /= 2
    levels[Lc] = Wc
mid = 0.5 * (W[:-1] + W[1:]); tm = 0.5 * (t4[:-1] + t4[1:])

def style(ax, ylim=(-1.0, 1.35)):
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.set_xlim(-0.03, 1.05)
    ax.set_xticks(t4); ax.set_xticklabels(["$t_0$", "$t_1$", "$t_2$", "$t_3$", "$t_4$"])
    ax.set_yticks([0]); ax.axhline(0, color="black", lw=0.5)
    ax.set_xlabel("time"); ax.set_ylabel("$W$", rotation=0, labelpad=10)
    ax.set_ylim(*ylim)

def newfig():
    return plt.subplots(figsize=(6, 4))

def save(fig, name):
    fig.tight_layout(); fig.savefig(os.path.join(OUT, name), dpi=150); plt.close(fig)

print("xi0", xi0, "W", np.round(W, 3), "W8", np.round(W8, 3))
print("first dot of a fresh 8-step run, seed 3:", np.sqrt(dt/2) * xi0)

# 1) fresh runs with 8 steps against the old four dots
for k, seed in enumerate([3, 4, 5, 6], 1):
    r = np.random.default_rng(seed)
    d8 = T / 8
    F = np.concatenate([[0], np.cumsum(np.sqrt(d8) * r.standard_normal(8))])
    fig, ax = newfig()
    ax.plot(t4, W, "-", color="black", lw=1.8)
    ax.plot(t4, W, "o", color="black", ms=6)
    ax.plot(t8, F, "--", color="black", lw=1.0)
    ax.plot(t8, F, "s", mfc="white", mec="black", ms=5)
    style(ax, (-1.5, 2.3))
    ax.text(0.02, 2.12, "filled dots: the path we have", fontsize=9, va="center")
    ax.text(0.02, 1.9, "open squares: a new run with 8 steps", fontsize=9, va="center")
    save(fig, f"rerun-{k}.png")
    print("rerun", k, "seed", seed, "first dot", round(float(F[1]), 3), "t_1 value of new run at 1/4:", round(float(F[2]), 3))

# 2) average alone, refined again and again
def polygon_pts(k):
    n = L * 2**k
    return np.linspace(0, T, n + 1), np.interp(np.linspace(0, T, n + 1), t4, W)
for k in range(4):
    fig, ax = newfig()
    ax.plot(t4, W, "-", color="black", lw=1.4)
    tt, ww = polygon_pts(k)
    if k > 0:
        ax.plot(tt, ww, "o", color="black", ms=3.2)
    if k == 0:
        ax.plot(tm, mid, "o", mfc="white", mec="black", ms=7, mew=1.3)
        ax.annotate("average of the two neighbours", xy=(tm[0], mid[0]), xytext=(0.0, 1.2),
                    arrowprops=dict(arrowstyle="-", lw=0.8), fontsize=10)
    ax.plot(t4, W, "o", color="black", ms=6.5)
    style(ax)
    save(fig, f"avg-{k}.png")

# 3) the shifts, in stages
sh = W8[1::2] - mid
print("averages", np.round(mid, 3), "shifts", np.round(sh, 3), "typical", 0.5 * np.sqrt(dt), "ratio", round(float(sh[2] / (0.5*np.sqrt(dt))), 3))
for stage in (1, 2, 3):
    fig, ax = newfig()
    ax.plot(t4, W, "-", color="black", lw=1.0, alpha=0.5 if stage > 1 else 1.0)
    if stage == 3:
        ax.plot(t8, W8, "-", color="black", lw=1.4)
    ax.plot(t4, W, "o", color="black", ms=6)
    ax.plot(tm, mid, "o", mfc="white", mec="black", ms=7, mew=1.3)
    if stage >= 2:
        for x, a, b in zip(tm, mid, W8[1::2]):
            ax.annotate("", xy=(x, b), xytext=(x, a), arrowprops=dict(arrowstyle="->", lw=1.0, shrinkA=5, shrinkB=2))
    if stage == 3:
        ax.plot(tm, W8[1::2], "s", color="black", ms=6)
        ax.annotate("shift %.3f" % sh[2], xy=(tm[2], W8[3 + 2] if False else W8[5]), xytext=(0.80, -0.80),
                    fontsize=10, ha="center")
    style(ax)
    save(fig, f"shift-{stage}.png")

# 4) one path at several resolutions
for Lc in (4, 8, 16, 32, 128, 512):
    fig, ax = newfig()
    ax.plot(t4, W, "-", color="black", lw=1.8)
    ax.plot(np.linspace(0, T, Lc + 1), levels[Lc], "-", color="black", lw=0.8)
    ax.plot(t4, W, "o", color="black", ms=6.5)
    style(ax, (-1.0, 1.35))
    save(fig, f"levels-{Lc}.png")
print("level extremes", {k: (round(float(v.max()), 3), round(float(v.min()), 3)) for k, v in levels.items()})
for Lc in (4, 8, 16, 32): print("shift sd at level", Lc, "->", round(0.5*np.sqrt(T/Lc), 3))

# 5) counts: left half against right half
def scatter(left, right, name, title, nums):
    fig, ax = newfig()
    ax.plot(left[:1500], right[:1500], ".", color="black", ms=2.5)
    ax.axhline(0, color="black", lw=0.4); ax.axvline(0, color="black", lw=0.4)
    ax.set_xlim(-1.3, 1.3); ax.set_ylim(-1.3, 1.3); ax.set_aspect("equal")
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.set_xlabel(r"left half  $\bar W_i - W_i$"); ax.set_ylabel(r"right half  $W_{i+1}-\bar W_i$")
    ax.set_title(title + "\n" + nums.replace("\n", ", "), fontsize=9)
    save(fig, name)

r = np.random.default_rng(5); n = 200000; d = 0.25
dW = np.sqrt(d) * r.standard_normal(n); Y = 0.5 * np.sqrt(d) * r.standard_normal(n)
res = {}
for nm, shift in [("average only", 0.0), ("with shift", Y)]:
    l = 0.5 * dW + shift; rr = 0.5 * dW - shift
    a, b, c = np.sum(l**2)/n, np.sum(rr**2)/n, np.sum(l*rr)/n
    print(nm, f"{a:.3f} {b:.3f} {c:.4f}")
    res[nm] = (l, rr, a, b, c)
l, rr, a, b, c = res["average only"]
scatter(l, rr, "count-1.png", "average only, 1500 of 200000 pairs", f"second moments {a:.3f}, {b:.3f}\naverage of product {c:.4f}")
l, rr, a, b, c = res["with shift"]
scatter(l, rr, "count-2.png", "average plus shift, the middle of the stretch", f"second moments {a:.3f}, {b:.3f}\naverage of product {c:.4f}")
r = np.random.default_rng(12); dW = np.sqrt(d) * r.standard_normal(n)
for alpha in [0.5, 0.3]:
    Y = np.sqrt(alpha * (1 - alpha) * d) * r.standard_normal(n)
    l = alpha * dW + Y; rr = (1 - alpha) * dW - Y
    a, b, c = np.sum(l**2)/n, np.sum(rr**2)/n, np.sum(l*rr)/n
    print(alpha, f"{a:.3f} {b:.3f} {c:.4f}")
    if alpha == 0.3:
        scatter(l, rr, "count-3.png", "average plus shift, 0.3 of the way along (alpha = 0.3)", f"second moments {a:.3f}, {b:.3f}\naverage of product {c:.4f}")

# W(3/8), W(5/8) check
r = np.random.default_rng(2)
Wl = [np.zeros(n)]
for i in range(4): Wl.append(Wl[i] + 0.5 * r.standard_normal(n))
W3 = 0.5*(Wl[1]+Wl[2]) + 0.25*r.standard_normal(n); W5 = 0.5*(Wl[2]+Wl[3]) + 0.25*r.standard_normal(n)
print("3/8 5/8", f"{np.sum(W3*W3)/n:.3f} {np.sum(W5*W5)/n:.3f} {np.sum(W3*W5)/n:.3f}")

# numbers for questions
print("var avg-only half", 0.25 * dt, " fresh-draw right half", dt + dt/2, " v alpha=.3", 0.3*0.7*dt, "alpha dt", 0.3*dt, "(1-a)dt", 0.7*dt, "0.25*dt", 0.25*dt)
print("typical shift 0.5 sqrt dt", 0.5*np.sqrt(dt), "dt/8 level", 0.5*np.sqrt(dt/2), 0.5*np.sqrt(dt/4))
