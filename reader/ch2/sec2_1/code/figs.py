import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False})
def save(fig,name):
    fig.savefig(f"../figs/{name}.png",dpi=200,bbox_inches="tight"); fig.savefig(f"../figs/{name}.pdf",bbox_inches="tight"); plt.close(fig)
# a: one path with two non overlapping stretches
T=1.0; L=1000; dt=T/L
rng=np.random.default_rng(21)
W=np.concatenate([[0],np.cumsum(np.sqrt(dt)*rng.standard_normal(L))]); t=np.linspace(0,T,L+1)
fig,ax=plt.subplots(figsize=(6.2,3.6))
ax.plot(t,W,"k",lw=1)
s,tt,u,v=0.10,0.35,0.60,0.85
for a,b in [(s,tt),(u,v)]:
    ia,ib=int(round(a*L)),int(round(b*L))
    ax.plot([a,a],[0,W[ia]],"k:",lw=.7); ax.plot([b,b],[0,W[ib]],"k:",lw=.7)
    ax.plot([a,b+0.04],[W[ia],W[ia]],"k--",lw=.7)
    ax.annotate("",xy=(b+0.03,W[ib]),xytext=(b+0.03,W[ia]),arrowprops=dict(arrowstyle="<->",lw=1))
ax.axhline(0,color="k",lw=.5)
ticks=[0,s,tt,u,v,T]; ax.set_xticks(ticks); ax.set_xticklabels(["0","$s$","$t$","$u$","$v$","$T$"])
ax.set_xlabel("$t$"); ax.set_ylabel("$W(t)$"); ax.set_yticks([])
print("path values",[round(W[int(round(x*L))],3) for x in (s,tt,u,v,T)])
save(fig,"s21_a")
# b: densities of W(t)
x=np.linspace(-5,5,600)
fig,ax=plt.subplots(figsize=(6.2,3.4))
for tv,ls in [(0.25,"-"),(1,"--"),(4,":")]:
    ax.plot(x,np.exp(-x**2/(2*tv))/np.sqrt(2*np.pi*tv),"k",ls=ls,lw=1.2)
ax.text(0.55,0.68,"$t=0.25$"); ax.text(1.1,0.30,"$t=1$"); ax.text(2.2,0.14,"$t=4$")
ax.set_xlabel("$x$"); ax.set_ylabel("density of $W(t)$"); ax.set_yticks([0,0.2,0.4,0.6,0.8])
save(fig,"s21_b")
# c: min(s,t)
fig,ax=plt.subplots(figsize=(5.6,3.3))
tg=np.linspace(0,2,200); ax.plot(tg,np.minimum(0.5,tg),"k",lw=1.4)
ax.plot([0.5,0.5],[0,0.5],"k:",lw=.7); ax.plot([0,0.5],[0.5,0.5],"k:",lw=.7)
ax.set_xticks([0,0.5,1,1.5,2]); ax.set_xticklabels(["0","$s$","1","1.5","2"]); ax.set_yticks([0,0.5]); ax.set_yticklabels(["0","$s$"])
ax.set_xlabel("$t$"); ax.set_ylabel(r"$\mathbb{E}[W(t)W(s)]$")
save(fig,"s21_c")
