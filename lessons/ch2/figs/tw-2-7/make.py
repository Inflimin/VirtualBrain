import numpy as np, matplotlib, os
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False})
OUT=os.path.dirname(os.path.abspath(__file__))
def save(fig,name):
    fig.savefig(f"{OUT}/{name}.png",dpi=150); plt.close(fig)
T=1.0; L=10000; dt=T/L
rng=np.random.default_rng(27)
dW=np.sqrt(dt)*rng.standard_normal(L)
W=np.concatenate([[0],np.cumsum(dW)]); t=np.linspace(0,T,L+1)
print("W(1)=",round(W[-1],3))
# chords
t0=0.4; i0=round(t0/dt)
for h in [0.2,0.05,0.01]:
    k=round(h/dt); fig,ax=plt.subplots(figsize=(6,4))
    ax.plot(t,W,"k",lw=.8); ax.axhline(0,color="k",lw=.4)
    ax.plot([t0,t0+h],[W[i0],W[i0+k]],"ko-",lw=2.2,ms=4)
    ax.plot([t0,t0+h],[W[i0],W[i0]],"k:",lw=1); ax.plot([t0+h,t0+h],[W[i0],W[i0+k]],"k:",lw=1)
    s=(W[i0+k]-W[i0])/h
    ax.set_title(f"$\\Delta t = {h}$, slope of the chord = {s:.2f}",fontsize=11)
    ax.set_xlabel("$t$"); ax.set_ylabel("$W(t)$"); ax.set_xlim(0,1)
    ax.set_xticks([0,0.4,0.5,1]); ax.set_xticklabels(["0","0.4","","$T$"])
    save(fig,f"chord-{h}"); print("chord",h,round(s,3),round(W[i0+k]-W[i0],4))
# quotients
for h in [0.1,0.01,0.001]:
    k=round(h/dt); D=(W[k:]-W[:-k])/h; tt=t[:-k]
    fig,ax=plt.subplots(figsize=(6,4))
    ax.plot(tt,D,"k",lw=.5); ax.axhline(0,color="k",lw=.5)
    ax.set_ylim(-140,140); ax.set_xlim(0,1)
    ax.set_xticks([0,0.5,1]); ax.set_xticklabels(["0","0.5","$T$"])
    ax.set_xlabel("$t$"); ax.set_ylabel("$(W(t+h)-W(t))/h$")
    ax.set_title(f"$h = {h}$,  $1/\\sqrt{{h}} = {h**-.5:.1f}$",fontsize=11)
    save(fig,f"quotient-{h}")
    print("quot",h,"std",round(np.std(D),1),"max",round(np.max(np.abs(D)),1))
# sifting
tc=0.5; phi=np.cos
for h in [0.5,0.1,0.01]:
    n=2000; ds=2*h/n; s=tc-h+(np.arange(n)+.5)*ds
    d=np.maximum(0,(h-abs(s-tc))/h**2)
    area=np.sum(d)*ds; integ=np.sum(d*phi(s))*ds
    print("sift",h,round(area,4),round(integ,4),round(phi(tc),4))
    fig,(a1,a2)=plt.subplots(2,1,figsize=(6,4),sharex=True,gridspec_kw={"height_ratios":[1,1.4]})
    xs=np.linspace(0,1,400)
    a1.plot(xs,phi(xs),"k",lw=1.2); a1.plot([tc],[phi(tc)],"ko")
    a1.axvspan(tc-h,tc+h,color="0.85"); a1.set_ylabel("$\\varphi(s)=\\cos s$"); a1.set_ylim(0.5,1.05)
    a1.set_title(f"$h={h}$:  area of the tent = {area:.4f},  integral with $\\varphi$ = {integ:.4f}",fontsize=10)
    xx=np.linspace(0,1,4001); dd=np.maximum(0,(h-abs(xx-tc))/h**2)
    a2.plot(xx,dd,"k",lw=1.2); a2.fill_between(xx,dd,color="0.8"); a2.set_ylabel("$d_h(s)$")
    a2.set_xlabel("$s$"); a2.set_xticks([0,tc,1]); a2.set_xticklabels(["0","$t$","1"]); a2.set_xlim(0,1); a2.set_ylim(0,1.1/h)
    fig.tight_layout(); save(fig,f"sift-{h}")
# noisy equation
for sg in [0.1,0.3,0.6]:
    x=np.empty(L+1); x[0]=1.0
    for n in range(L): x[n+1]=x[n]-x[n]*dt+sg*dW[n]
    fig,ax=plt.subplots(figsize=(6,4))
    ax.plot(t,np.exp(-t),"k--",lw=1,label="no noise, $e^{-t}$"); ax.plot(t,x,"k",lw=.9,label="with the pushes of the path")
    ax.set_ylim(-0.3,1.5); ax.set_xlim(0,1); ax.set_xticks([0,0.5,1]); ax.set_xticklabels(["0","0.5","$T$"])
    ax.set_xlabel("$t$"); ax.set_ylabel("$x(t)$"); ax.set_title(f"$\\sigma={sg}$",fontsize=11); ax.legend(frameon=False,loc="lower left")
    save(fig,f"noisy-{sg}"); print("noisy",sg,round(x[-1],4))
# numbers
print("sum sq expected",T,"abs sum",round(np.sqrt(2*L*T/np.pi),1),"sample sq",round(np.sum(dW**2),3),"abs",round(np.sum(abs(dW)),1))
s=0.3;
print("var x1",s**2*(1-np.exp(-2))/2,"sd long",s/np.sqrt(2))
print("N dt^2",L*dt**2)
print("min case", min(.6,.55)-min(.6,.45)-min(.5,.55)+min(.5,.45))
