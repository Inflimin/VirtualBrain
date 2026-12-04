import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False})
def save(fig,name):
    fig.savefig(f"../figs/{name}.png",dpi=200,bbox_inches="tight"); fig.savefig(f"../figs/{name}.pdf",bbox_inches="tight"); plt.close(fig)
L=2**20; dt=1.0/L
rng=np.random.default_rng(25)
xi=rng.standard_normal(L)
W=np.concatenate([[0],np.cumsum(np.sqrt(dt)*xi)]); t=np.arange(L+1)*dt
# a: whole path
fig,ax=plt.subplots(figsize=(6.2,3.4))
ax.plot(t[::64],W[::64],"k",lw=0.9); ax.axhline(0,color="k",lw=.5)
ax.set_xlabel("$t$"); ax.set_ylabel("$W(t)$"); ax.set_xticks([0,0.5,1])
save(fig,"s25_a")
# b: the first 1/256 of the time
m=L//256
fig,ax=plt.subplots(figsize=(6.2,3.4))
ax.plot(t[:m+1],W[:m+1],"k",lw=0.9); ax.axhline(0,color="k",lw=.5)
ax.set_xlabel("$t$"); ax.set_ylabel("$W(t)$"); ax.set_xticks([0,2**-9,2**-8]); ax.set_xticklabels(["0","$2^{-9}$","$2^{-8}$"])
save(fig,"s25_b")
# c: chord slopes from the origin
ks=np.arange(1,21); hs=2.0**(-ks); q=np.array([W[int(round(h/dt))]/h for h in hs])
fig,ax=plt.subplots(figsize=(6.2,3.6))
ax.plot(ks,q,"k-o",ms=3.5,lw=0.8); ax.plot(ks,np.sin(hs)/hs,"k--",lw=1.1); ax.axhline(0,color="k",lw=.5)
ax.set_xticks([1,5,10,15,20]); ax.set_xlabel("$k$, where $h=2^{-k}$"); ax.set_ylabel("$W(h)/h$")
ax.annotate(r"$\sin(h)/h$",xy=(4,1),xytext=(2.5,-250),arrowprops=dict(arrowstyle="->",lw=.8))
save(fig,"s25_c")
print("quotients",np.round(q,2))
# d: bell with narrow bands
x=np.linspace(-3,3,600); p=np.exp(-x**2/2)/np.sqrt(2*np.pi)
fig,ax=plt.subplots(figsize=(6.2,3.4))
ax.plot(x,p,"k",lw=1.2)
for a,ls,lab in [(0.5,"--","$n=2$"),(0.1,":","$n=10$")]:
    for s in (-a,a): ax.plot([s,s],[0,np.exp(-a**2/2)/np.sqrt(2*np.pi)],"k",ls=ls,lw=1)
ax.set_xticks([-2,-1,0,1,2]); ax.set_xlabel("$x$"); ax.set_ylabel("density of $W(1)$"); ax.set_yticks([0,0.2,0.4])

save(fig,"s25_d")
