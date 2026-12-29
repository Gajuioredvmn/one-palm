import numpy as np
from mathutils import Vector as V
class Cards:
    def __init__(s): s.P=[];s.N=[];s.T=[];s.uv=[];s.F=[];s.c=[]
    def add(s,p,n,w,v0=0.,v1=1.,slot=0,shade=1.,spec=1.,uc=.5,uw=.48):
        p,n=np.asarray(p,float),np.asarray(n,float); m=len(p); t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9; b_=np.cross(t,n); b_/=np.linalg.norm(b_,axis=1,keepdims=True)+1e-9; w=np.broadcast_to(w,m); k=len(s.P)
        for i in range(m):
            v=v0+(v1-v0)*i/(m-1)
            for q in (-1,1): s.P.append(p[i]+b_[i]*w[i]*.5*q); s.N.append(n[i]+b_[i]*.55*q); s.T.append(t[i]); s.uv.append([(slot+uc+q*uw)/4,v]); s.c.append([shade,i/(m-1),spec,1])
        for i in range(m-1): a=k+i*2; s.F+=[[a,a+2,a+3],[a,a+3,a+1]]
def slerp(a,b_,t): o=np.arccos(np.clip(a@b_,-1,1)); return (np.sin((1-t)*o)*a+np.sin(t*o)*b_)/np.sin(o) if o>1e-4 else a
class Kit:
    def __init__(s,bvh,C,rng):
        s.bvh,s.C,s.rng,s.c,s.H=bvh,C,rng,{},Cards()
        for a in range(96):
            for j in range(10,49): s.rad(s.dirv(a/96*2*np.pi,(j/48-.5)*np.pi))
        for k in range(3):
            for (a,j),r in list(s.c.items()):
                az=a/96*2*np.pi; az=abs((az+np.pi)%(2*np.pi)-np.pi)
                if .95<az<2.0 and 18<=j<=27: n=[s.c.get(((a+q)%96,j)) for q in(-7,7)]; n=[x for x in n if x]; s.c[a,j]=min(r,np.mean(n)+.001)
    @staticmethod
    def dirv(az,el): return np.array([np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)])
    def srf(s,D): q=s.bvh.ray_cast(V(s.C+D*.35),V(-D)); return min(.35-q[3] if q[0] is not None else .10,.118)
    def rad(s,D):
        D=D/np.linalg.norm(D); az=np.arctan2(D[0],D[2]); el=np.arcsin(np.clip(D[1],-1,1)); i,j=az/(2*np.pi)*96,(el/np.pi+.5)*48; a,b_=int(np.floor(i)),int(np.floor(j)); u,v=i-a,j-b_
        def g(a,b_):
            a%=96; b_=min(max(b_,0),48)
            if (a,b_) not in s.c: s.c[a,b_]=s.srf(s.dirv(a/96*2*np.pi,(b_/48-.5)*np.pi))
            return s.c[a,b_]
        return (g(a,b_)*(1-u)+g(a+1,b_)*u)*(1-v)+(g(a,b_+1)*(1-u)+g(a+1,b_+1)*u)*v
    def cap(s,K,hl,rows,full=False,mess=1.,fine=False):
        rng=s.rng
        for row,(de,lift,N) in enumerate(rows):
            for i in range(N):
                az=(i+.5*(row%2)+rng.uniform(-.25,.25))/N*2*np.pi; el=hl(az)+de+(rng.uniform(*((-5.5,4.) if fine else (-3.4,2.2))) if row==0 else rng.uniform(-2,2))
                if el>60: continue
                a=s.dirv(az,np.radians(el)); p=[];n=[]; nz=rng.uniform(-.05,.05)*mess; L=lift*rng.uniform(.85,1.15*mess**.4)
                for q in range(11): t=q/10; D=slerp(a,K,t); D=D+np.cross(D,K)*np.sin(np.pi*t)*nz; D/=np.linalg.norm(D); p.append(s.C+D*(s.rad(D)+L*np.sin(np.pi*t)**.7*(1-.25*t)+.0015+.004*t)); n.append(D)
                w=.019*rng.uniform(.85,1.2)*(.42 if fine and row==0 else .7 if fine and row==1 else 1); s.H.add(p,n,np.interp(np.linspace(0,1,11),[0,.18,.5,1],[w*.25,w*.8,w*.95,w*.42]) if fine else np.interp(np.linspace(0,1,11),[0,.5,1],[w,w*.95,w*.42]),0.,1.,rng.integers(0,4),rng.uniform(.82,1.12))
    def bun(s,Kp,ax,r0,h0):
        rng=s.rng; ex=np.array([1.,0,0]); ez=np.cross(ex,ax); loc=lambda r,t,h:Kp+ex*np.sin(t)*r+ez*np.cos(t)*r+ax*h
        for i in range(46):
            t=i/46*2*np.pi+rng.uniform(-.04,.04); tw=rng.uniform(.5,.9); p=[];n=[]
            for k in range(9): u=k/8; r=r0*np.sin(np.pi*(.16+.74*u))**.6*1.12; p.append(loc(r,t+tw*u,.002+h0*u)); n.append((loc(1,t+tw*u,0)-loc(0,0,0))*.8+ax*(u-.4))
            s.H.add(p,n,r0*.5*(1-.45*np.linspace(0,1,9)),0,1,rng.integers(0,3),rng.uniform(.85,1.1))
    def part(s,WH,name): hp=np.array(s.H.P); print('頭髮',len(hp)); return dict(name=name,P=hp.astype('f4'),T=np.array(s.H.F),W=np.tile(WH,(len(hp),1)).astype('f4'),uv=np.array(s.H.uv,'f4'),N=(np.array(s.H.N)/np.linalg.norm(s.H.N,axis=1,keepdims=True)).astype('f4'),mat='hair',ex=dict(col=np.array(s.H.c),tan=np.array(s.H.T)))
