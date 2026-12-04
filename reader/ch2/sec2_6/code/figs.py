import numpy as np, matplotlib, os
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False})
OUT="/tmp/s26/figs"
def save(fig,name):
    fig.savefig(f"{OUT}/{name}.png",dpi=200,bbox_inches="tight"); fig.savefig(f"{OUT}/{name}.pdf",bbox_inches="tight"); plt.close(fig)
T=1.0
# a: smooth function, grid of ten steps
t=np.linspace(0,T,400); L=10; tg=np.linspace(0,T,L+1)
fig,ax=plt.subplots(figsize=(6.2,3.4))
ax.plot(t,np.sin(2*np.pi*t),"k",lw=1.2)
ax.plot(tg,np.sin(2*np.pi*tg),"k--",lw=.7)
ax.plot(tg,np.sin(2*np.pi*tg),"ko",ms=3.5)
ax.axhline(0,color="k",lw=.5)
ax.set_xticks([0,T]); ax.set_xticklabels(["0","$T$"]); ax.set_yticks([])
ax.set_xlabel("$t$"); ax.set_ylabel("$f(t)$")
save(fig,"s26_a")
# b: the running path, fine and on a grid of 16 steps
rng=np.random.default_rng(11); Lf=2**14
dW=np.sqrt(T/Lf)*rng.standard_normal(Lf); W=np.concatenate(([0.0],np.cumsum(dW))); tf=np.linspace(0,T,Lf+1)
step=Lf//16
fig,ax=plt.subplots(figsize=(6.2,3.4))
ax.plot(tf,W,"k",lw=.6)
ax.plot(tf[::step],W[::step],"k--",lw=.9); ax.plot(tf[::step],W[::step],"ko",ms=3.5)
ax.axhline(0,color="k",lw=.5)
ax.set_xticks([0,T]); ax.set_xticklabels(["0","$T$"]); ax.set_yticks([])
ax.set_xlabel("$t$"); ax.set_ylabel("$W(t)$")
save(fig,"s26_b")
# c: spread of the sum of squared increments over 100 paths
rng=np.random.default_rng(3)
fig,ax=plt.subplots(figsize=(6.2,3.6))
for k,L in enumerate([10,100,1000]):
    S=np.sum((np.sqrt(T/L)*rng.standard_normal((100,L)))**2,axis=1)
    ax.plot(k+rng.uniform(-.18,.18,100),S,"ko",ms=2.5,mfc="none",mew=.6)
    print(L,round(S.min(),3),round(S.max(),3))
ax.axhline(T,color="k",lw=.8); ax.text(2.45,1.02,"$T$")
ax.set_xticks([0,1,2]); ax.set_xticklabels(["$L=10$","$L=100$","$L=1000$"]); ax.set_xlim(-.5,2.7)
ax.set_ylabel("sum of squared increments")
save(fig,"s26_c")
# d: sum of absolute increments against L
rng=np.random.default_rng(11); Lf=2**14
dW=np.sqrt(T/Lf)*rng.standard_normal(Lf); W=np.concatenate(([0.0],np.cumsum(dW)))
Ls=[4,16,64,256,1024,4096,16384]
V=[np.sum(np.abs(np.diff(W[::Lf//L]))) for L in Ls]
Vf=[np.sum(np.abs(np.diff(np.sin(2*np.pi*np.linspace(0,T,L+1))))) for L in Ls]
fig,ax=plt.subplots(figsize=(6.2,3.6))
ax.loglog(Ls,V,"k-o",ms=3.5,lw=1); ax.loglog(Ls,Vf,"k--s",ms=3.5,lw=1)
ax.text(300,40,"the path $W$"); ax.text(300,5.2,"smooth $f$")
ax.set_xlabel("number of steps $L$"); ax.set_ylabel("sum of absolute increments")
ax.set_yticks([4,10,100]); ax.set_yticklabels(["4","10","100"]); ax.set_xticks([4,64,1024,16384]); ax.set_xticklabels(["4","64","1024","16384"])
ax.minorticks_off()
save(fig,"s26_d")
