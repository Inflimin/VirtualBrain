import numpy as np, matplotlib, os
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size":12,"axes.spines.top":False,"axes.spines.right":False})
OUT=os.path.dirname(os.path.abspath(__file__))
def save(fig,name):
    fig.tight_layout(); fig.savefig(f"{OUT}/{name}.png",dpi=150); plt.close(fig)

def path(T,L,seed):
    dt=T/L; rng=np.random.default_rng(seed); W=[0.0]
    for i in range(L): W.append(W[i]+np.sqrt(dt)*rng.standard_normal())
    return np.array(W)

# ruler for L = 4, 10, 20
for L in [4,10,20]:
    fig,ax=plt.subplots(figsize=(6,4))
    x=np.linspace(0,1,L+1)
    ax.plot([0,1],[0,0],"k",lw=1.4); ax.plot(x,np.zeros(L+1),"k|",ms=22,mew=1.4)
    ax.annotate("",xy=(x[1],0.35),xytext=(0,0.35),arrowprops=dict(arrowstyle="<->",lw=1.2))
    ax.text(x[1]/2,0.45,r"$\Delta t$",ha="center",va="bottom",fontsize=13)
    if L<=10:
        for i in range(L+1):
            lab={0:r"$t_0=0$",L:r"$t_L=T$"}.get(i,rf"$t_{{{i}}}$")
            if L==10 and i not in (0,1,2,9,10): 
                if i==5: ax.text(x[i],-0.35,r"$\cdots$",ha="center",va="top")
                continue
            ax.text(x[i],-0.35,lab,ha="center",va="top",fontsize=11)
    else:
        for i,lab in [(0,r"$t_0=0$"),(20,r"$t_L=T$")]:
            ax.text(x[i],-0.35,lab,ha="center",va="top",fontsize=11)
        ax.text(0.5,-0.35,r"$\cdots$",ha="center",va="top")
    ax.set_xlim(-0.06,1.06); ax.set_ylim(-0.9,0.9); ax.axis("off")
    ax.set_title(rf"$L={L}$ stretches, $\Delta t={1/L:g}$ for $T=1$")
    save(fig,f"ruler-{L}")

# dots drawn on their own: seed 8, the times of the fine ruler
for N in [20,100,1000]:
    t=np.linspace(0,1,N+1); rng=np.random.default_rng(8)
    Wd=np.sqrt(t)*rng.standard_normal(N+1)
    fig,ax=plt.subplots(figsize=(6,4))
    ax.plot(t,Wd,"k.",ms=5 if N<1000 else 2.5); ax.axhline(0,color="k",lw=.5)
    ax.set_ylim(-3,3); ax.set_xticks([0,0.5,1]); ax.set_xticklabels(["0","0.5","$T$"]); ax.set_yticks([-2,0,2])
    ax.set_xlabel("$t$"); ax.set_ylabel("$W$"); ax.set_title(f"{N+1} dots, each drawn on its own")
    save(fig,f"cloud-{N}")

# coarse path L=10, seed 5 (listing 1) and other seeds, arrow on the second stretch
t=np.linspace(0,1,11)
for seed in [5,4,12,3]:
    W=path(1.0,10,seed)
    fig,ax=plt.subplots(figsize=(6,4))
    ax.plot(t,W,"k",lw=1); ax.plot(t,W,"ko",ms=5); ax.axhline(0,color="k",lw=.5)
    i=1; xa=t[i+1]+0.035
    ax.annotate("",xy=(xa,W[i+1]),xytext=(xa,W[i]),arrowprops=dict(arrowstyle="<->",lw=1.1))
    ax.text(xa+0.015,(W[i]+W[i+1])/2,r"$\Delta W_1$",va="center",fontsize=12)
    ax.set_ylim(-1.5,1.5); ax.set_xlim(-0.03,1.1)
    ax.set_xticks([0,0.5,1]); ax.set_xticklabels(["0","0.5","$T$"]); ax.set_yticks([-1,0,1])
    ax.set_xlabel("$t$"); ax.set_ylabel("$W$"); ax.set_title(rf"$L=10$ steps, seed {seed}")
    save(fig,f"path-{seed}")
    if seed==5: print("seed5",[round(w,3) for w in W])

# fine path seed 8 and its dots every k-th value
Wf=path(1.0,1000,8); tf=np.linspace(0,1,1001)
for step,n in [(200,5),(100,10),(50,20),(20,50)]:
    idx=list(range(0,1001,step))
    fig,ax=plt.subplots(figsize=(6,4))
    ax.plot(tf,Wf,"k",lw=.7)
    ax.plot(tf[idx],Wf[idx],"k--",lw=.9); ax.plot(tf[idx],Wf[idx],"ko",ms=5 if n<=20 else 3.5)
    ax.axhline(0,color="k",lw=.5)
    ax.set_ylim(-1.1,1.1); ax.set_xticks([0,0.5,1]); ax.set_xticklabels(["0","0.5","$T$"]); ax.set_yticks([-1,0,1])
    ax.set_xlabel("$t$"); ax.set_ylabel("$W$"); ax.set_title(rf"1000 steps, dots on a ruler of {n} stretches")
    save(fig,f"fine-{n}")
    print(n,"max dots",round(Wf[idx].max(),3))
print("W(T)",round(Wf[-1],3),"max",round(Wf.max(),3))
