# figures for section 2.4: one path, seed 14, L = 4096 steps on [0,1]
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size":11,"mathtext.fontset":"cm","font.family":"serif"})
L=4096; seed=14
rng=np.random.default_rng(seed)
W=np.concatenate([[0],np.cumsum(np.sqrt(1/L)*rng.standard_normal(L))])
t=np.linspace(0,1,L+1)
q=L//4
tq=t[:q+1]*4            # time stretched by 4: grid j/1024 on [0,1]
V=2*W[:q+1]             # height stretched by 2
M=4*W[:q+1]             # height stretched by 4
YL=(-1.6,2.5)
def axes(ax,xt,xl):
    for s in ("top","right"): ax.spines[s].set_visible(False)
    ax.axhline(0,color="k",lw=0.5,ls=(0,(1,3)))
    ax.set_xticks(xt); ax.set_xticklabels(xl); ax.set_yticks([-1,0,1,2]); ax.set_yticklabels(["-1","0","1","2"])
    ax.set_ylim(*YL); ax.set_xlim(0,1.0)
    ax.tick_params(length=3)
def save(fig,name):
    fig.savefig(f"../figs/{name}.png",dpi=200,bbox_inches="tight"); fig.savefig(f"../figs/{name}.pdf",bbox_inches="tight"); plt.close(fig)
# a
fig,ax=plt.subplots(figsize=(6,3.0))
ax.plot(t,W,"k",lw=0.7); ax.plot(t[:q+1],W[:q+1],"k",lw=2.2)

axes(ax,[0.25,1.0],["1/4","1"]); ax.set_xlabel("$t$",loc="right",labelpad=2); ax.set_ylabel("$W(t)$",rotation=0,labelpad=22,y=0.9)
save(fig,"s24_a")
# (this block is c)
fig,ax=plt.subplots(figsize=(6,3.0))
ax.plot(tq,V,"k",lw=1.0)
axes(ax,[1.0],["1"]); ax.set_xlabel("$t$",loc="right",labelpad=2); ax.set_ylabel("$V(t)$",rotation=0,labelpad=22,y=0.9)
save(fig,"s24_c")
# (this block is b)
fig,ax=plt.subplots(figsize=(6,3.0))
ax.plot(tq,M,"k",lw=1.0)
axes(ax,[1.0],["1"]); ax.set_xlabel("$t$",loc="right",labelpad=2); ax.set_ylabel(r"$4W(t/4)$",rotation=0,labelpad=26,y=0.9)
save(fig,"s24_b")
print("W(1/4)",W[q],"V(1)",V[-1],"max|a| quarter",abs(W[:q+1]).max(),"b",abs(V).max(),"c",abs(M).max(), "W range",W.min(),W.max())
