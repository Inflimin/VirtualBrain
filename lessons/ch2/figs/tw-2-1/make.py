import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False})
def save(fig,name):
    fig.savefig(name+".png",dpi=150,bbox_inches="tight"); plt.close(fig)

# a: one path, four marked times, five different paths (seed 21 is the reader's path)
T=1.0; L=1000; dt=T/L
t=np.linspace(0,T,L+1)
s,tt,u,v=0.10,0.35,0.60,0.85
for k,seed in enumerate([21,22,23,24,25],1):
    rng=np.random.default_rng(seed)
    W=np.concatenate([[0],np.cumsum(np.sqrt(dt)*rng.standard_normal(L))])
    fig,ax=plt.subplots(figsize=(6,4))
    ax.plot(t,W,"k",lw=1)
    for a,b in [(s,tt),(u,v)]:
        ia,ib=int(round(a*L)),int(round(b*L))
        ax.plot([a,a],[0,W[ia]],"k:",lw=.7); ax.plot([b,b],[0,W[ib]],"k:",lw=.7)
        ax.plot([a,b+0.04],[W[ia],W[ia]],"k--",lw=.7)
        ax.annotate("",xy=(b+0.03,W[ib]),xytext=(b+0.03,W[ia]),arrowprops=dict(arrowstyle="<->",lw=1))
    ax.axhline(0,color="k",lw=.5)
    ax.set_xticks([0,s,tt,u,v,T]); ax.set_xticklabels(["0","$s$","$t$","$u$","$v$","$T$"])
    ax.set_xlabel("$t$"); ax.set_ylabel("$W(t)$")
    ax.set_title(f"path {k}: increments from s to t and from u to v",fontsize=10)
    save(fig,f"path-{k}")
    print(k,seed,[round(W[int(round(x*L))],3) for x in (s,tt,u,v)])

# c: E[W(t)W(s)] = min(s,t)
for sv in (0.25,0.5,0.75):
    fig,ax=plt.subplots(figsize=(6,4))
    tg=np.linspace(0,2,401); ax.plot(tg,np.minimum(sv,tg),"k",lw=1.6)
    ax.plot([sv,sv],[0,sv],"k:",lw=.8); ax.plot([0,sv],[sv,sv],"k:",lw=.8)
    ax.set_xticks([0,sv,1,1.5,2]); ax.set_xticklabels(["0","$s$","1","1.5","2"])
    ax.set_yticks([0,sv]); ax.set_yticklabels(["0","$s$"])
    ax.set_ylim(0,1.0); ax.set_xlabel("$t$"); ax.set_ylabel(r"average of $W(t)W(s)$")
    ax.set_title(f"s = {sv}",fontsize=10)
    save(fig,f"min-{int(sv*100)}")

# d: the computer experiment (reader's code, seed 7)
rng=np.random.default_rng(7); n=200000
for (sv,tv) in [(0.5,1.0),(0.25,0.75)]:
    Ws=np.sqrt(sv)*rng.standard_normal(n); jump=np.sqrt(tv-sv)*rng.standard_normal(n); Wt=Ws+jump
    avg=np.sum(Ws*Wt)/n
    print(sv,tv,f"{avg:.2f}",min(sv,tv))
    fig,ax=plt.subplots(figsize=(6,4))
    ax.plot(Ws[:1500],Wt[:1500],"k.",ms=2.5)
    ax.axhline(0,color="k",lw=.5); ax.axvline(0,color="k",lw=.5)
    ax.set_xlim(-3,3); ax.set_ylim(-3.5,3.5)
    ax.set_xlabel(f"$W(s)$, with s = {sv}"); ax.set_ylabel(f"$W(t)$, with t = {tv}")
    ax.set_title(f"1500 of the 200000 pairs; average of the product {avg:.2f}",fontsize=10)
    save(fig,f"pairs-{int(sv*100)}-{int(tv*100)}")
