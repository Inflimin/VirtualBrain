import numpy as np, matplotlib, os
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False})
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"tw-2-6"); os.makedirs(OUT,exist_ok=True)
def save(fig,name):
    fig.tight_layout(); fig.savefig(f"{OUT}/{name}.png",dpi=150); plt.close(fig)
T=1.0
# running path of the reader: default_rng(11), 2^14 steps
Lf=2**14
rng=np.random.default_rng(11)
dW=np.sqrt(T/Lf)*rng.standard_normal(Lf); W=np.concatenate(([0.0],np.cumsum(dW))); tf=np.linspace(0,T,Lf+1)
# 1. the sine, grid of L steps
t=np.linspace(0,T,400)
for L in [4,10,50,250]:
    tg=np.linspace(0,T,L+1); fg=np.sin(2*np.pi*tg); s=np.abs(np.diff(fg)).sum()
    fig,ax=plt.subplots(figsize=(6,4))
    ax.plot(t,np.sin(2*np.pi*t),"k",lw=1.2)
    ax.plot(tg,fg,"k--",lw=.8)
    if L<=50: ax.plot(tg,fg,"ko",ms=3.5)
    ax.axhline(0,color="k",lw=.5)
    ax.set_xticks([0,T]); ax.set_xticklabels(["0","$T$"]); ax.set_ylim(-1.4,1.4)
    ax.set_xlabel("$t$"); ax.set_ylabel("$f(t)$")
    ax.set_title(f"$L={L}$ steps, sum of absolute moves {s:.4f}")
    save(fig,f"sine-{L}")
# 2. the path with a grid of L steps
for L in [4,16,64,256,1024]:
    step=Lf//L
    fig,ax=plt.subplots(figsize=(6,4))
    ax.plot(tf,W,"k",lw=.5,alpha=.6)
    ax.plot(tf[::step],W[::step],"k--",lw=.9)
    if L<=64: ax.plot(tf[::step],W[::step],"ko",ms=3.5)
    ax.axhline(0,color="k",lw=.5)
    ax.set_xticks([0,T]); ax.set_xticklabels(["0","$T$"])
    ax.set_xlabel("$t$"); ax.set_ylabel("$W(t)$"); ax.set_title(f"the path and its walk on a grid of $L={L}$ steps")
    save(fig,f"path-{L}")
# 3. sum of squares of 100 paths on a grid of L steps
for L in [10,30,100,300,1000]:
    rng=np.random.default_rng(3)
    S=np.sum((np.sqrt(T/L)*rng.standard_normal((100,L)))**2,axis=1)
    fig,ax=plt.subplots(figsize=(6,4))
    ax.plot(rng.uniform(-.3,.3,100),S,"ko",ms=3,mfc="none",mew=.7)
    ax.axhline(T,color="k",lw=.9); ax.text(.36,T+.04,"$T$")
    ax.set_xlim(-.5,.5); ax.set_ylim(0,3); ax.set_xticks([])
    ax.set_ylabel("sum of squared increments"); ax.set_xlabel(f"100 paths, each on a grid of $L={L}$ steps")
    print("squares",L,round(S.min(),3),round(S.max(),3))
    save(fig,f"squares-{L}")
# 4. the increments of the running path on a grid of L steps
for L in [16,64,256,1024,4096]:
    Wc=W[::Lf//L]; d=np.abs(np.diff(Wc)); tc=np.linspace(0,T,L+1)[:-1]
    fig,ax=plt.subplots(figsize=(6,4))
    ax.vlines(tc,0,d,color="k",lw=max(0.3,min(3,150/L)))
    ax.axhline(d.max(),color="k",ls="--",lw=.8)
    ax.set_ylim(0,0.9); ax.set_xticks([0,T]); ax.set_xticklabels(["0","$T$"])
    ax.set_xlabel("$t_i$"); ax.set_ylabel("$|\\Delta W_i|$")
    ax.set_title(f"$L={L}$: largest {d.max():.3f}, sum of squares {np.sum(d**2):.3f}")
    print("incr",L,round(d.max(),3),round(np.sum(d**2),3))
    save(fig,f"incr-{L}")
# 5. sum of absolute increments against L, points revealed up to L
Ls=[4,16,64,256,1024,4096,16384]
V=[np.sum(np.abs(np.diff(W[::Lf//L]))) for L in Ls]
Vf=[np.sum(np.abs(np.diff(np.sin(2*np.pi*np.linspace(0,T,L+1))))) for L in Ls]
for k,Lk in enumerate(Ls):
    fig,ax=plt.subplots(figsize=(6,4))
    ax.loglog(Ls[:k+1],V[:k+1],"k-o",ms=4,lw=1,label="the path $W$")
    ax.loglog(Ls[:k+1],Vf[:k+1],"k--s",ms=4,lw=1,label="smooth $f$")
    ax.set_xlim(3,25000); ax.set_ylim(1,200)
    ax.set_yticks([1,4,10,100]); ax.set_yticklabels(["1","4","10","100"])
    ax.set_xticks([4,64,1024,16384]); ax.set_xticklabels(["4","64","1024","16384"]); ax.minorticks_off()
    ax.set_xlabel("number of steps $L$"); ax.set_ylabel("sum of absolute increments")
    ax.legend(frameon=False,loc="upper left")
    ax.set_title(f"$L={Lk}$: path {V[k]:.2f}, smooth {Vf[k]:.2f}")
    save(fig,f"abs-{Lk}")
