import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False})
def save(fig,name):
    fig.savefig(f"../figs/{name}.png",dpi=200,bbox_inches="tight"); fig.savefig(f"../figs/{name}.pdf",bbox_inches="tight"); plt.close(fig)

# a: the grid
fig,ax=plt.subplots(figsize=(6.4,1.9))
n=8; x=np.arange(n+1)
ax.plot([0,n],[0,0],"k",lw=1.2)
ax.plot(x,np.zeros(n+1),"k|",ms=14,mew=1.2)
labels=[r"$t_0=0$",r"$t_1$",r"$t_2$",r"$t_3$",r"$\cdots$",r"$\cdots$",r"$\cdots$",r"$t_{L-1}$",r"$t_L=T$"]
for xi,lb in zip(x,labels): ax.text(xi,-0.55,lb,ha="center",va="top")
ax.annotate("",xy=(1,0.55),xytext=(0,0.55),arrowprops=dict(arrowstyle="<->",lw=1))
ax.text(0.5,0.75,r"$\Delta t$",ha="center",va="bottom")
ax.set_xlim(-0.5,n+0.5); ax.set_ylim(-1.6,1.4); ax.axis("off")
save(fig,"s22_a")

# b: the path of listing 1 (seed 5, L=10)
T,L=1.0,10; dt=T/L; rng=np.random.default_rng(5)
W=[0.0]
for i in range(L):
    xi=rng.standard_normal(); W.append(W[i]+np.sqrt(dt)*xi)
t=[i*dt for i in range(L+1)]
fig,ax=plt.subplots(figsize=(6.2,3.4))
ax.plot(t,W,"k",lw=1); ax.plot(t,W,"ko",ms=4)
ax.axhline(0,color="k",lw=.5)
i=1; xa=t[i+1]+0.03
ax.annotate("",xy=(xa,W[i+1]),xytext=(xa,W[i]),arrowprops=dict(arrowstyle="<->",lw=1))
ax.text(xa+0.015,(W[i]+W[i+1])/2,r"$\Delta W_1$",va="center")
ax.set_xticks([0,0.5,1]); ax.set_xticklabels(["0","$0.5$","$T$"]); ax.set_yticks([-0.5,0,0.5])
ax.set_xlabel("$t$"); ax.set_ylabel("$W$")
save(fig,"s22_c")
print("c path",[round(w,3) for w in W])

# c: L=1000 (seed 8) and every hundredth dot
T,L=1.0,1000; dt=T/L; rng=np.random.default_rng(8)
W=[0.0]
for i in range(L): W.append(W[i]+np.sqrt(dt)*rng.standard_normal())
t=[i*dt for i in range(L+1)]
idx=list(range(0,L+1,100))
fig,ax=plt.subplots(figsize=(6.2,3.4))
ax.plot(t,W,"k",lw=.7)
ax.plot([t[i] for i in idx],[W[i] for i in idx],"k--",lw=.9)
ax.plot([t[i] for i in idx],[W[i] for i in idx],"ko",ms=5)
ax.axhline(0,color="k",lw=.5)
ax.set_xticks([0,0.5,1]); ax.set_xticklabels(["0","$0.5$","$T$"]); ax.set_yticks([-1,0,1]); ax.set_ylim(-1.1,1.1)
ax.set_xlabel("$t$"); ax.set_ylabel("$W$")
ylim=ax.get_ylim()
save(fig,"s22_d")
print("d ylim",ylim)

# d: wrong recipe, every W(t_i) drawn on its own
rng=np.random.default_rng(8)
Wd=[np.sqrt(t[i])*rng.standard_normal() for i in range(L+1)]
fig,ax=plt.subplots(figsize=(6.2,3.4))
ax.plot(t,Wd,"k.",ms=2)
ax.axhline(0,color="k",lw=.5)
ax.set_xticks([0,0.5,1]); ax.set_xticklabels(["0","$0.5$","$T$"]); ax.set_yticks([-2,0,2]); ax.set_ylim(-3,3)
ax.set_xlabel("$t$"); ax.set_ylabel("$W$")
save(fig,"s22_b")
