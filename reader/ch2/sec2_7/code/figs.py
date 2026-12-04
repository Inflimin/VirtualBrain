import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False})
def save(fig,name):
    fig.savefig(f"/tmp/s27/figs/{name}.png",dpi=200,bbox_inches="tight"); fig.savefig(f"/tmp/s27/figs/{name}.pdf",bbox_inches="tight"); plt.close(fig)

# the running path: T = 1, step 0.0001, seed 27
T=1.0; L=10000; dt=T/L
rng=np.random.default_rng(27)
dW=np.sqrt(dt)*rng.standard_normal(L)
W=np.concatenate([[0],np.cumsum(dW)]); t=np.linspace(0,T,L+1)

# a: the path
fig,ax=plt.subplots(figsize=(6.2,3.3))
ax.plot(t,W,"k",lw=.8); ax.axhline(0,color="k",lw=.5)
ax.set_xticks([0,0.5,1]); ax.set_xticklabels(["0","0.5","$T$"]); ax.set_yticks([0,1]); ax.set_yticklabels(["0","1"])
ax.set_xlabel("$t$"); ax.set_ylabel("$W(t)$")
save(fig,"s27_a")
print("W(1) =",round(W[-1],3))

# b, c: difference quotients
for name,h in [("s27_b",0.1),("s27_c",0.001)]:
    k=round(h/dt); D=(W[k:]-W[:-k])/h; tt=t[:-k]
    fig,ax=plt.subplots(figsize=(6.2,3.0))
    ax.plot(tt,D,"k",lw=.5); ax.axhline(0,color="k",lw=.5)
    ax.set_ylim(-140,140); ax.set_xlim(0,1)
    ax.set_xticks([0,0.5,1]); ax.set_xticklabels(["0","0.5","$T$"]); ax.set_yticks([-100,0,100])
    ax.set_xlabel("$t$"); ax.set_ylabel(r"$\dfrac{W(t+h)-W(t)}{h}$")
    save(fig,name)
    print(name,"h",h,"max |D| =",round(np.max(np.abs(D)),1),"std",round(np.std(D),1),"1/sqrt(h)",round(h**-.5,1))

# d: triangles
fig,ax=plt.subplots(figsize=(6.2,3.4))
t0=1.0
for h,ls in [(0.4,":"),(0.2,"--"),(0.1,"-")]:
    ax.plot([t0-h,t0,t0+h],[0,1/h,0],"k",ls=ls,lw=1.3)
ax.plot([0.3,1.7],[0,0],"k",lw=.8)
ax.set_xticks([0.6,0.8,0.9,1.0,1.1,1.2,1.4]); ax.set_xticklabels(["$t-0.4$","$t-0.2$","","$t$","","$t+0.2$","$t+0.4$"])
ax.set_yticks([0,2.5,5,10]); ax.set_yticklabels(["0","2.5","5","10"]); ax.set_ylim(0,10.8); ax.set_xlim(0.3,1.7)
ax.text(1.04,9.8,"$h=0.1$"); ax.text(1.10,4.9,"$h=0.2$"); ax.text(1.20,2.2,"$h=0.4$")
ax.set_xlabel("$s$"); ax.set_ylabel("$d_h(s)$")
save(fig,"s27_d")

# e: the noisy equation driven by the running path
sigma=0.3; x=np.empty(L+1); x[0]=1.0
for n in range(L): x[n+1]=x[n]-x[n]*dt+sigma*dW[n]
fig,ax=plt.subplots(figsize=(6.2,3.3))
ax.plot(t,np.exp(-t),"k--",lw=1); ax.plot(t,x,"k",lw=.9)
ax.set_xticks([0,0.5,1]); ax.set_xticklabels(["0","0.5","$T$"]); ax.set_yticks([0,0.5,1])
ax.set_xlabel("$t$"); ax.set_ylabel("$x(t)$")
save(fig,"s27_e")
print("x(1) =",round(x[-1],4),"e^-1",round(np.exp(-1),4), "min x", round(x.min(),3))
