"""實心髮束工具：頭的形狀（球面半徑）、一束一束有厚度收尖的頭髮／鬍鬚"""
import numpy as np
from scipy.ndimage import gaussian_filter as _g
D=np.pi/180; dirv=lambda az,el: np.stack([np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)],-1)
def slerp(a,b,t): o=np.arccos(np.clip((a*b).sum(-1),-1,1))[...,None]; return (np.sin((1-t)*o)*a+np.sin(t*o)*b)/np.sin(o)
class Head:
    def __init__(s,P,T,KC,NA=128,NE=65,mx=.122,smooth=0):
        A,B,C=P[T[:,0]],P[T[:,1]],P[T[:,2]]; E1,E2=B-A,C-A; G=np.zeros((NA,NE)); s.KC=KC; s.NA,s.NE=NA,NE
        for i in range(NA):
            for j in range(NE):
                v=dirv(i/NA*2*np.pi,(j/(NE-1)-.5)*np.pi); h=np.cross(v,E2); a=(E1*h).sum(1); f=1/np.where(np.abs(a)<1e-14,1e-14,a); q0=KC-A; u=f*(q0*h).sum(1); q=np.cross(q0,E1); w=f*(v*q).sum(1); t=f*(E2*q).sum(1); m=(u>-1e-4)&(w>-1e-4)&(u+w<1.0001)&(t>.02)&(t<.2); G[i,j]=min(t[m].max(),mx) if m.any() else np.nan
        for _ in range(400):
            bad=np.isnan(G)
            if not bad.any(): break
            st=np.stack([np.roll(G,1,0),np.roll(G,-1,0),np.c_[G[:,1:],G[:,-1:]],np.c_[G[:,:1],G[:,:-1]]]); c=(~np.isnan(st)).sum(0); G=np.where(bad&(c>0),np.nansum(st,0)/np.maximum(c,1),G)
        if smooth: G=_g(G,smooth,mode=('wrap','nearest'))
        s.G=G
    def rad(s,v):
        v=np.asarray(v,float); v=v/np.linalg.norm(v,axis=-1,keepdims=True); az=np.arctan2(v[...,0],v[...,2])/(2*np.pi)*s.NA; el=(np.arcsin(np.clip(v[...,1],-1,1))/np.pi+.5)*(s.NE-1); a=np.floor(az).astype(int); b=np.clip(np.floor(el).astype(int),0,s.NE-2); u=az-a; w=el-b; g=lambda i,j:s.G[i%s.NA,j]; return (g(a,b)*(1-u)+g(a+1,b)*u)*(1-w)+(g(a,b+1)*(1-u)+g(a+1,b+1)*u)*w
class Hair:
    def __init__(s,rng): s.o=[[] for _ in range(6)]; s.n=0; s.rng=rng
    def emit(s,P,N,T,U,C,F):
        for q,x in zip(s.o,(P,N,T,U,C,np.array(F)+s.n)): q.append(np.asarray(x))
        s.n+=len(P)
    def clump(s,p,n,w,th=.0035,sh=1.,solid=1,slot=None,uw=.42,m=5,flat=0.):
        slot=int(s.rng.integers(0,3)) if slot is None else slot; p=np.asarray(p,float); n=np.asarray(n,float); k=len(p); n=np.broadcast_to(n,(k,3)); t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9; n=n-(n*t).sum(1,keepdims=True)*t; n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9; b=np.cross(t,n); w=np.broadcast_to(w,k); x=np.linspace(-1,1,m); Q=[];NN=[];TT=[];U=[];CC=[]
        for i in range(k):
            for c in x: Q.append(p[i]+b[i]*w[i]*.5*c-n[i]*th*min(1,w[i]/.010)*c*c); q=n[i]+b[i]*c*(1.05-flat); NN.append(q/np.linalg.norm(q)); TT.append(t[i]); U.append([(slot+.5+c*uw)/4,i/(k-1)*.62+.03]); CC.append([sh*(1-.16*c*c),i/(k-1),1.,0. if solid else 1.])
        F=[]
        for i in range(k-1):
            for j in range(m-1): a=i*m+j; F+=[[a,a+m,a+m+1],[a,a+m+1,a+1]]
        s.emit(Q,NN,TT,U,CC,F)
    def cap(s,H,K,hl,vol,na=112,nt=20,sh=.74,off=.0008):
        KC=H.KC; az=np.arange(na)/na*2*np.pi; H0=dirv(az,(hl(az)-1.5)*D); Q=np.zeros((nt,na,3))
        for i in range(nt): t=i/(nt-1); v=slerp(H0,np.broadcast_to(K,H0.shape),t); v/=np.linalg.norm(v,axis=1,keepdims=True); Q[i]=KC+v*(H.rad(v)+(vol(t,az) if t>0 else off))[:,None]
        dt=np.gradient(Q,axis=0); da=np.roll(Q,-1,1)-np.roll(Q,1,1); nn=np.cross(da,dt); nn/=np.linalg.norm(nn,axis=2,keepdims=True)+1e-9; nn*=np.sign((nn*(Q-KC)).sum(2,keepdims=True)); dt/=np.linalg.norm(dt,axis=2,keepdims=True)+1e-9
        uu=np.abs(((np.arange(na)/na*14)%2)-1)*.80+.10; U=np.stack([np.stack([uu/4,np.full(na,i/(nt-1)*.55+.03)],1) for i in range(nt)]); CC=np.zeros((nt,na,4)); CC[...,0]=sh; CC[...,1]=np.linspace(0,1,nt)[:,None]; CC[...,2]=.7
        F=[[i*na+j,(i+1)*na+j,(i+1)*na+(j+1)%na] for i in range(nt-1) for j in range(na)]+[[i*na+j,(i+1)*na+(j+1)%na,i*na+(j+1)%na] for i in range(nt-1) for j in range(na)]; s.emit(Q.reshape(-1,3),nn.reshape(-1,3),dt.reshape(-1,3),U.reshape(-1,2),CC.reshape(-1,4),F)
    def comb(s,H,K,hl,vol,N=96,w=(.013,.022),sh=(.80,1.12)):
        r=s.rng
        for i in range(N):
            a=(i+r.uniform(-.45,.45))/N*2*np.pi; t0=r.choice([0,.03,.10,.22,.34],p=[.34,.22,.18,.14,.12]); v0=dirv(a,(hl(a)+1.0)*D); t=np.linspace(t0,.985,13); sw=r.normal(0,.045); v=np.array([slerp(v0,K,x)+np.cross(slerp(v0,K,x),K)*np.sin(np.pi*x)*sw for x in t]); v/=np.linalg.norm(v,axis=1,keepdims=True); u=(t-t0)/(.985-t0); q=r.uniform(.0012,.0052)
            p=H.KC+v*(H.rad(v)+vol(t,np.full(13,a))+q*np.sin(np.pi*np.clip(u*1.02,0,1))**.6)[:,None]; W=r.uniform(*w); s.clump(p,v,np.interp(u,[0,.12,.45,.85,1],[W*.10,W*.72,W,W*.80,W*.35]),.0034,r.uniform(*sh))
    def fine(s,H,K,hl,N=230,sh=.86):
        r=s.rng
        for i in range(N):
            a=(i+r.uniform(-.4,.4))/N*2*np.pi; v0=dirv(a,(hl(a)+r.uniform(-3.6,1.5))*D); t=np.linspace(0,r.uniform(.16,.26),6); v=np.array([slerp(v0,K,x) for x in t]); p=H.KC+v*(H.rad(v)+.0012+.0085*(t/t[-1])**.8)[:,None]; s.clump(p,v,np.interp(t/t[-1],[0,.3,1],[.004,.0085,.0075]),.0008,sh,0,None,.46,3,.6)
    def done(s): return [np.concatenate([x.reshape(-1,x.shape[-1]) for x in L]) for L in s.o]
