"""主角第二步：頭髮、髮冠、劍、會動的布（裙襬、寬袖、髮帶）"""
from garment import *; from cc import *; import pickle,sys
d=pickle.load(open('b/hero3.pkl','rb')); jp=d['jp']; J=lambda n:jp[mh.NAMES.index(n)]; IX=mh.NAMES.index; NB=len(mh.NAMES); O=Out(); O.parts=d['parts']; HP,HT=d['HP'],d['HT']; wa=d['waist']
from mathutils.bvhtree import BVHTree
reset(); bvh=BVHTree.FromPolygons([tuple(p) for p in HP],[tuple(map(int,t)) for t in HT]); rng=np.random.default_rng(7)
C=np.array([0,1.690,.046]); 
def dirv(az,el): return np.array([np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)])
def srf(D):   # 從頭中心往外打到頭皮；耳朵不算
    q=bvh.ray_cast(V(C+D*.35),V(-D)); r=.35-q[3] if q[0] is not None else .10
    return min(r,.112)
_c={}
def rad(D):
    az=np.arctan2(D[0],D[2]); el=np.arcsin(np.clip(D[1],-1,1)); i,j=az/(2*np.pi)*96,(el/np.pi+.5)*48; a,b_=int(np.floor(i)),int(np.floor(j)); u,v=i-a,j-b_
    def g(a,b_):
        a%=96; b_=min(max(b_,0),48)
        if (a,b_) not in _c: _c[a,b_]=srf(dirv(a/96*2*np.pi,(b_/48-.5)*np.pi))
        return _c[a,b_]
    return (g(a,b_)*(1-u)+g(a+1,b_)*u)*(1-v)+(g(a,b_+1)*(1-u)+g(a+1,b_+1)*u)*v
# 耳朵凸出來的地方用周圍補平
for _ in range(1): [rad(dirv(a/96*2*np.pi,(j/48-.5)*np.pi)) for a in range(96) for j in range(10,48)]
for k in range(3):
    for (a,j),r in list(_c.items()):
        az=a/96*2*np.pi; az=abs((az+np.pi)%(2*np.pi)-np.pi); 
        if .95<az<2.0 and 18<=j<=27: n=[_c.get(((a+s)%96,j)) for s in(-7,7)]; n=[x for x in n if x]; _c[a,j]=min(r,np.mean(n)+.001)
def hairline(az):   # 髮際線仰角（度）：額頭、鬢角、耳後、後頸
    a=np.degrees(abs((az+np.pi)%(2*np.pi)-np.pi)); return np.interp(a,[0,20,38,52,66,80,95,110,135,180],[37,39,37,28,14,3,-2,-12,-30,-36])
def slerp(a,b_,t): o=np.arccos(np.clip(a@b_,-1,1)); return (np.sin((1-t)*o)*a+np.sin(t*o)*b_)/np.sin(o) if o>1e-4 else a
K=dirv(np.pi,np.radians(66)); Kp=C+K*(rad(K)+.004)     # 髮髻底
ss=lambda a,b_,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b_-a),0,1))
WH=np.zeros(NB); WH[IX('head')]=1
class Cards:
    def __init__(s): s.P=[];s.N=[];s.T=[];s.uv=[];s.F=[];s.c=[]
    def add(s,p,n,w,v0=0.,v1=1.,slot=0,shade=1.):
        p,n=np.asarray(p),np.asarray(n); m=len(p); t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9; b_=np.cross(t,n); b_/=np.linalg.norm(b_,axis=1,keepdims=True)+1e-9; w=np.broadcast_to(w,m); k=len(s.P)
        for i in range(m):
            v=v0+(v1-v0)*i/(m-1)
            for q in (-1,1): s.P.append(p[i]+b_[i]*w[i]*.5*q); s.N.append(n[i]+b_[i]*.55*q); s.T.append(t[i]); s.uv.append([(slot+.5+.5*q*.96)/4,v]); s.c.append([shade,i/(m-1),1,1])
        for i in range(m-1): a=k+i*2; s.F+=[[a,a+2,a+3],[a,a+3,a+1]]
# ---- 往後梳到髮髻的頭髮（跟著頭走，不用模擬） ----
H=Cards()
def comb(az,el0,lift,wd,slot,shade,nz=.0,seg=11):
    a=dirv(az,np.radians(el0)); p=[];n=[]
    for i in range(seg):
        t=i/(seg-1); D=slerp(a,K,t); D=D+np.cross(D,K)*np.sin(np.pi*t)*nz; D/=np.linalg.norm(D); f=lift*(np.sin(np.pi*min(1,t*1.0))**.7)*(1-.25*t)+.0015+.004*t; p.append(C+D*(rad(D)+f)); n.append(D)
    H.add(p,n,np.interp(np.linspace(0,1,seg),[0,.5,1],[wd,wd*.95,wd*.42]),0.,1.,slot,shade)
for row,(de,lift,N) in enumerate(((0,.0095,86),(5,.0085,72),(13,.0075,60),(24,.0055,46),(38,.0035,30))):
    for i in range(N):
        az=(i+.5*(row%2)+rng.uniform(-.25,.25))/N*2*np.pi; e=hairline(az); a=abs((az+np.pi)%(2*np.pi)-np.pi)
        if a>1.75: e=np.interp(a,[1.75,2.1,np.pi],[4,12,16])     # 後面只有上半部往上梳
        el=e+de+(rng.uniform(-3.4,2.2) if row==0 else rng.uniform(-2,2))
        if el>62: continue
        comb(az,el,lift*rng.uniform(.85,1.15),.019*rng.uniform(.85,1.2),rng.integers(0,4),rng.uniform(.82,1.12),rng.uniform(-.05,.05))
# 髮際的細毛
for i in range(110):
    az=rng.uniform(-1.4,1.4); comb(az,hairline(az)-rng.uniform(.5,5.),.0035,.009,3,rng.uniform(.9,1.2),rng.uniform(-.12,.12),7)
# 髮髻
ax=K; ex=np.array([1.,0,0]); ez=np.cross(ex,ax); 
def loc(r,t,h): return Kp+ex*np.sin(t)*r+ez*np.cos(t)*r+ax*h
for i in range(46):
    t=i/46*2*np.pi+rng.uniform(-.04,.04); tw=rng.uniform(.5,.9); p=[];n=[]
    for k in range(9): u=k/8; r=.020*np.sin(np.pi*(.16+.74*u))**.6*1.12; q=loc(r,t+tw*u,.002+.050*u); p.append(q); n.append((loc(1,t+tw*u,0)-loc(0,0,0))*.8+ax*(u-.4))
    H.add(p,n,.010*(1-.45*np.linspace(0,1,9)),0,1,rng.integers(0,3),rng.uniform(.85,1.1))
hp=np.array(H.P); O.parts.append(dict(name='haircap',P=hp.astype('f4'),T=np.array(H.F),W=np.tile(WH,(len(hp),1)).astype('f4'),uv=np.array(H.uv,'f4'),N=(np.array(H.N)/np.linalg.norm(H.N,axis=1,keepdims=True)).astype('f4'),mat='hair',ex=dict(col=np.array(H.c),tan=np.array(H.T)))); print('梳上去的頭髮',len(hp),len(H.F))
# 頭髮底下墊一層頭皮殼，免得從縫裡看到短髮
# ---- 髮冠、簪 ----
def lathe(fr,fh,nt,nh,close=True):
    Q=[loc(fr(i/nt*2*np.pi,j/(nh-1)),i/nt*2*np.pi,fh(i/nt*2*np.pi,j/(nh-1))) for i in range(nt) for j in range(nh)]; F=[[i*nh+j,((i+1)%nt)*nh+j,((i+1)%nt)*nh+j+1,i*nh+j+1] for i in range(nt) for j in range(nh-1)]; return np.array(Q),tri(F)
top=lambda t:.021+.016*np.abs(np.cos(2.5*t))**1.6
Q,T=lathe(lambda t,u:.0245+.0035*u+.0020*np.sin(np.pi*u)+.0012*np.abs(np.cos(2.5*t))**3,lambda t,u:.003+top(t)*u,60,9); N=vn(Q,T); c=Kp+ax*.015
if ((Q-c)*N).sum(1).mean()<0: T=T[:,::-1]; N=-N
Q2,T2=wall(dict(P=Q),T,N,0,-.0022); Qi=Q-N*.0022; T3=T[:,::-1]+len(Q2['P']); CP=np.r_[Q2['P'],Qi]; CT=np.r_[T2,T3]; O.add('crown',CP,CT,np.tile(WH,(len(CP),1)),CP[:,:2],'silver')
def tube(path,r,n=10,cap=True):
    path=np.asarray(path,float); m=len(path); r=np.broadcast_to(r,m); t=np.gradient(path,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True); up=np.array([0,0,1.]) if abs(t[0][2])<.8 else np.array([0,1.,0]); Q=[]
    for i in range(m): a=np.cross(up,t[i]); a/=np.linalg.norm(a); b_=np.cross(t[i],a); Q+=[path[i]+(a*np.cos(q)+b_*np.sin(q))*r[i] for q in np.arange(n)/n*2*np.pi]
    F=[[i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k] for i in range(m-1) for k in range(n)]
    if cap: Q+=[path[0],path[-1]]; F+=[[(k+1)%n,k,m*n] for k in range(n)]+[[(m-1)*n+k,(m-1)*n+(k+1)%n,m*n+1] for k in range(n)]
    return np.array(Q),tri(F)
x=np.linspace(-.072,.078,16); pth=Kp+ax*.017+np.c_[x,np.zeros_like(x),np.zeros_like(x)]; Q,T=tube(pth,np.interp(x,[-.072,-.06,.05,.066,.070,.078],[.0008,.0019,.0024,.0052,.0062,.003]),8); O.add('pin',Q,T,np.tile(WH,(len(Q),1)),Q[:,:2],'silver')
for dx in (-.0285,.0285): a=np.linspace(0,2*np.pi,17); Q,T=tube(Kp+ax*.017+ex*dx+np.outer(np.cos(a),ez)*.0042+np.outer(np.sin(a),ax)*.0042,.0014,6,False); O.add('pinring',Q,T,np.tile(WH,(len(Q),1)),Q[:,:2],'silver')
a=np.linspace(0,2*np.pi,49); Q,T=tube(Kp+ax*.003+np.outer(np.sin(a),ex)*.0275+np.outer(np.cos(a),ez)*.0275,.0026,8,False); O.add('crownbase',Q,T,np.tile(WH,(len(Q),1)),Q[:,:2],'silver')
Q=Kp+ax*.015+ez*-.0; Q=[];F=[]
for i in range(10):
    for j in range(5): t,p=i/10*2*np.pi,j/4*np.pi/2; Q.append(Kp+ax*(.015+.0085*np.sin(t)*np.cos(p))+ex*.0065*np.cos(t)*np.cos(p)-ez*0+(-1)*0*ax+np.cross(ex,ax)*0+(ez*(.0262+.005*np.sin(p)))); 
for i in range(10):
    for j in range(4): F.append([i*5+j,((i+1)%10)*5+j,((i+1)%10)*5+j+1,i*5+j+1])
Q=np.array(Q); T=tri(F); N=vn(Q,T); T=T if (N@ez).mean()>0 else T[:,::-1]; O.add('crownjade',Q,T,np.tile(WH,(len(Q),1)),Q[:,:2],'jade')
# ---- 會動的布：每塊是 NU×NV 的格子 ----
S=[]
def sheet(name,P,rest,pin,W,mat,kind,**ex):
    """P[NV][NU]：起始位置；rest：同形狀的二維版型（公尺）；pin[NV][NU]：1＝固定在身體上；W：每點跟哪根骨頭（給固定點與系繩用）"""
    S.append(dict(name=name,P=np.asarray(P,'f4'),rest=np.asarray(rest,'f4'),pin=np.asarray(pin,'f4'),W=np.asarray(W,'f4'),mat=mat,kind=kind,ex=ex)); print('  布',name,np.asarray(P).shape[:2])
th=np.arange(97)/96*2*np.pi; rr=np.r_[wa['r'],wa['r'][0]]; R=lambda t:np.interp(np.mod(t,2*np.pi),th,rr); zc=wa['zc']; y0=1.052; y1=.155; NV=20; 
def skirt(name,ta,tb_,nu,oa,ob,**ex):
    P=np.zeros((NV,nu,3)); X=np.zeros((NV,nu,2)); t=np.linspace(ta,tb_,nu); off=np.linspace(oa,ob,nu); q=np.array([[np.sin(a)*(R(a)+o),zc+np.cos(a)*(R(a)+o)] for a,o in zip(t,off)]); arc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
    for j in range(NV):
        v=j/(NV-1); fl=1.0+.62*v; y=y0-(y0-y1)*v
        for i in range(nu): a=t[i]; r=R(a)+off[i]; wob=.012*np.sin(a*17+1.3)*v; e=.02+.19*v; P[j,i]=[np.sin(a)*(r+e+wob),y,zc+np.cos(a)*(r+e+wob)] if j else [q[i,0],y0,q[i,1]]
        X[j,:,0]=arc*(1.18+.98*v); X[j,:,1]=(y0-y1)*v
    pin=np.zeros((NV,nu)); pin[0]=1; W=np.tile(wa['sW'],(NV,nu,1)); sheet(name,P,X,pin,W,'robe','skirt',ta=ta,tb=tb_,**ex)
hp_=np.pi/2
skirt('skirtL',-.62,hp_,20,.006,.001); skirt('skirtB',hp_,3*hp_,26,.001,.001); skirt('skirtR',3*hp_,2*np.pi+.42,19,.001,-.004)
# 寬袖
robe=[p for p in O.parts if p['name']=='robe'][0]
for s in 'LR':
    a,e,w=J('uarm'+s),J('larm'+s),J('hand'+s); sg=np.sign(a[0]); d1=(e-a)/np.linalg.norm(e-a); d2=(w-e)/np.linalg.norm(w-e); L1=np.linalg.norm(e-a); L2=np.linalg.norm(w-e); NU,NW=20,13; t0=.150; Ltot=L1*(1-t0)+L2+.045; P=np.zeros((NW,NU,3)); X=np.zeros((NW,NU,2)); W=np.zeros((NW,NU,NB)); pin=np.zeros((NW,NU)); 
    # 起點：上身袖口那一圈
    t=np.where(np.sign(robe['P'][:,0])==sg,((robe['P']-a)@(e-a))/((e-a)@(e-a)),-9); q=robe['P']-a-np.outer(t,e-a); m=(np.abs(t-.17)<.03)&(np.linalg.norm(q,axis=1)<.115); Xr=robe['P'][m]; Wr=robe['W'][m]; cen=a+(e-a)*t0; up=np.array([0,1.,0]); u1=up-d1*(up@d1); u1/=np.linalg.norm(u1); u2=-np.cross(d1,u1); ang=np.arctan2((Xr-cen)@u2,(Xr-cen)@u1); rd=np.linalg.norm((Xr-cen)-np.outer((Xr-cen)@d1,d1),axis=1); 
    for j in range(NW):
        v=j/(NW-1); l=v*Ltot; l1=L1*(1-t0); p=cen+d1*l if l<l1 else e+d2*(l-l1); d_=d1*(1-ss_) + d2*ss_ if False else (d1 if l<l1 else d2); U1=up-d_*(up@d_); U1/=np.linalg.norm(U1); U2=-np.cross(d_,U1); hh=.165+.350*v**1.25   # 袖子攤平後的寬度
        for i in range(NU):
            f=i/NU*2*np.pi; k=i/(NU/2); k=k if k<=1 else 2-k; X[j,i]=[l,k*hh]; side_=1 if i<=NU/2 else -1
            if j==0:
                k_=np.abs((ang-f+np.pi)%(2*np.pi)-np.pi)<.35; r_=np.percentile(rd[k_],70) if k_.any() else .075; P[j,i]=cen+(u1*np.cos(f)+u2*np.sin(f))*(r_+.0035); n_=np.argsort(np.linalg.norm(Xr-P[j,i],axis=1))[:6]; W[j,i]=Wr[n_].mean(0); pin[j,i]=1
            else:
                r0=.070*(1-v)+.050*v; dn=np.array([0,-1.,0]); P[j,i]=p+U1*(r0 if k<.5 else r0)*np.cos(np.pi*k)*.9+U2*side_*np.sin(np.pi*k)*r0*1.1+dn*max(0,hh-.17)*k**1.4; x=ss(-.12,.12,l-l1); W[j,i,IX('uarmT'+s)]=1-x; W[j,i,IX('larm'+s)]=x
    sheet('sleeve'+s,P,X,pin,W,'robe','sleeve',wrap=1,tether=[[int(j),0] for j in range(1,NW)])
# 後面的長髮（9×17 的一片，前五排固定在後腦）
NU,NW=11,18; P=np.zeros((NW,NU,3)); X=np.zeros((NW,NU,2)); pin=np.zeros((NW,NU)); W=np.zeros((NW,NU,NB)); W[...,IX('head')]=1; np_=6
nape=np.radians(-34)
for i in range(NU):
    u=1-i/(NU-1)*2; az=np.pi-u*1.22; e0,e1=np.radians(58),nape+np.radians(10)*abs(u)**2
    for j in range(NW):
        if j<np_: D=dirv(np.pi-u*(.45+.77*min(1,j/2.5)),e0+(e1-e0)*j/(np_-1)); P[j,i]=C+D*(rad(D)+.010); pin[j,i]=1
        else:
            k=j-np_+1; b_=P[np_-1,i]; P[j,i]=b_+np.array([(-u)*0.004*k*(1 if abs(b_[0])<.09 else 0),-.0475*k,-.012*min(k,6)])
for j in range(1,NW): X[j,:,1]=X[j-1,:,1]+np.linalg.norm(P[j]-P[j-1],axis=1).mean()
for j in range(NW): X[j,:,0]=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P[min(j,np_-1)],axis=0),axis=1))]*np.interp(j,[np_-1,NW-1],[1.,.92])
sheet('hairB',P,X,pin,W,'hair','hair'); backP=P.copy()
G=[]   # 貼在頭髮布上的髮片：起點 v、寬、離面的距離…
for layer,(n,off,v0,v1) in enumerate(((30,.000,(.12,.30),(.80,.96)),(34,.006,(.05,.22),(.86,1.)),(34,.011,(.0,.12),(.84,1.)),(30,.016,(.0,.05),(.70,1.)))):
    for i in range(n): u=(i+rng.uniform(.1,.9))/n; G.append([u,np.clip(u+(u-.5)*-.16+rng.uniform(-.05,.05),.03,.97),rng.uniform(*v0),rng.uniform(*v1),rng.uniform(.020,.034),off+rng.uniform(-.002,.003),int(rng.integers(0,4)),rng.uniform(.80,1.12)])
S[-1]['ex']['cards']=np.array(G)
# 臉旁邊兩側的鬢髮
for s,sg in (('L',1),('R',-1)):
    for q,(az0,ln) in enumerate(((1.16,.30),(1.27,.22))):
        NW=13; D=dirv(sg*az0,np.radians(9 if q==0 else 3)); r0=C+D*(rad(D)+.005); P=np.zeros((NW,2,3)); X=np.zeros((NW,2,2)); pin=np.zeros((NW,2)); W=np.zeros((NW,2,NB)); W[...,IX('head')]=1; tg=np.array([np.cos(az0),0,-np.sin(az0)*sg])*np.array([1,1,1.]); tg=np.array([np.cos(sg*az0),0,-np.sin(sg*az0)])
        for j in range(NW):
            v=j/(NW-1); y=-ln*v; o_=.010*np.sin(min(1,v*3)*np.pi/2)
            for i in range(2): P[j,i]=r0+D*np.array([1,0,1])*o_+np.array([0,y,0])+tg*(i-.5)*.009; X[j,i]=[i*.009,ln*v]
        pin[:2]=1; sheet(f'lock{s}{q}',P,X,pin,W,'hair','lock',cards=np.array([[u,np.clip(u+rng.uniform(-.2,.2),0,1),0.,rng.uniform(.85,1.),rng.uniform(.006,.011),rng.uniform(-.002,.002),int(rng.integers(0,4)),rng.uniform(.85,1.1)] for u in np.linspace(.1,.9,3)]))
# 髮帶兩條
for q,sg in enumerate((-1,1)):
    NW=20; P=np.zeros((NW,2,3)); X=np.zeros((NW,2,2)); pin=np.zeros((NW,2)); W=np.zeros((NW,2,NB)); W[...,IX('head')]=1; ln=.62+.07*q
    for j in range(NW):
        v=j/(NW-1); l=ln*v; D=slerp(K,dirv(np.pi-sg*.18,np.radians(-10)),min(1,l/.14)); p=C+D*(rad(D)+.030) if l<.14 else P[j-1].mean(0)+np.array([0,-ln/(NW-1),-.002])
        if l<.14: base=p
        for i in range(2): P[j,i]=p+np.array([(.5-i)*.016-sg*.018*min(1,j/6),0,0]); X[j,i]=[i*.016,l]
    pin[:5]=1; sheet(f'ribbon{q}',P,X,pin,W,'wrap','ribbon')
# 腰間：玉佩流蘇（貼著裙面走，不會穿過去），用布格座標＋離面距離
# ---- 劍（掛在左腰） ----
SW=Out(); 
def prof(name,mat,sec,n=20,ell=.42):   # sec：[(沿劍軸位置, 半寬)]，橫斷面是扁橢圓；劍軸＝+y（柄的方向）
    Q=[];F=[]; m=len(sec)
    for (y,w_,*e) in sec:
        k=e[0] if e else ell
        for i in range(n): t=i/n*2*np.pi; Q.append([np.cos(t)*w_,y,np.sin(t)*w_*k])
    for j in range(m-1):
        for i in range(n): F.append([j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n])
    Q+=[[0,sec[0][0],0],[0,sec[-1][0],0]]; F+=[[i,(i+1)%n,m*n] for i in range(n)]+[[(m-1)*n+(i+1)%n,(m-1)*n+i,m*n+1] for i in range(n)]; Q=np.array(Q); T=tri(F); N=vn(Q,T); 
    if (N[:m*n]*np.c_[Q[:m*n,0],np.zeros(m*n),Q[:m*n,2]]).sum()<0: T=T[:,::-1]
    SW.add(name,Q,T,np.zeros((len(Q),NB)),np.c_[np.arctan2(Q[:,2],Q[:,0])*.02,Q[:,1]],mat)
prof('scab','lacquer',[(-.780,.0165),(-.70,.0180),(-.40,.0195),(-.02,.0205)],20,.50)
prof('chape','silver',[(-.835,.004),(-.830,.012),(-.812,.0185),(-.78,.0200),(-.700,.0205),(-.690,.0225),(-.684,.0225),(-.678,.0195)],20,.52)
for y in (-.235,-.105): prof('mount','silver',[(y-.020,.0200),(y-.018,.0232),(y-.004,.0235),(y,.0262),(y+.004,.0235),(y+.018,.0232),(y+.020,.0200)],20,.56)
prof('throat','silver',[(-.052,.0205),(-.048,.0232),(-.010,.0236),(-.004,.0258),(0,.0258)],20,.56)
# 劍格：雲頭形
n=44; Q=[];F=[]; t=np.arange(n)/n*2*np.pi; rx=.046*(1+.0*t); sh=np.c_[np.cos(t)*(.040+.010*np.abs(np.cos(t))**6),np.sin(t)*(.013+.004*np.cos(3*t)**2)]; sh[:,1]+=.010*np.abs(np.cos(t))**4*1.0
for z_,k in ((-.0085,.80),(-.0095,.94),(-.004,1.),(.004,1.),(.0095,.94),(.0085,.80)): Q+=[[x_*k,.013+y_*k,z_] for x_,y_ in sh]
for j in range(5):
    for i in range(n): F.append([j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i])
Q+=[[0,.013,-.0085],[0,.013,.0085]]; F+=[[(i+1)%n,i,6*n] for i in range(n)]+[[5*n+i,5*n+(i+1)%n,6*n+1] for i in range(n)]; Q=np.array(Q); T=tri(F); SW.add('guard',Q,T,np.zeros((len(Q),NB)),Q[:,:2],'silver')
sec=[]; 
for i in range(37): y=.026+i/36*.150; sec.append((y,.0118+.0014*np.sin(np.pi*i/36)+.0007*(i%2),.78))
prof('grip','wrap',sec,16,.78); prof('pommel','silver',[(.174,.0118,.8),(.178,.0150,.7),(.184,.0150,.7),(.190,.0205,.55),(.204,.0225,.5),(.214,.0190,.5),(.219,.0090,.5),(.220,.002,.5)],20,.6)
prof('steelb','steel',[(-.722,.0008),(-.716,.0042),(-.700,.0078),(-.675,.0100),(-.62,.0112),(-.30,.0128),(.012,.0140)],8,.20)
# 擺到左腰：柄朝前上、鞘尾朝後下
axs=np.array([-.20,.60,.66]); axs/=np.linalg.norm(axs); fl=np.array([1.,0,0]); fl=fl-axs*(fl@axs); fl/=np.linalg.norm(fl); wd=np.cross(axs,fl); M_=np.array([wd,axs,fl]); org=np.array([R(np.pi/2)+.062,1.060,zc+.030]); Wp=np.zeros(NB+2); Wp[NB]=1; Wq=np.zeros(NB+2); Wq[NB+1]=1   # 鞘、劍（'blade'）各一根骨頭
sword=dict(org=org,M=M_); 
for p in SW.parts: q=p['P']@M_+org; O.add('sw_'+p['name'],q,p['T'],np.tile(Wq if p['name'] in('steelb','guard','grip','pommel') else Wp,(len(q),1)),p['uv'],p['mat'])
# 掛劍的兩條帶子
for y,tb_ in ((-.105,1.15),(-.235,2.15)):
    p1=org+axs*y+fl*-.010; p0=np.array([np.sin(tb_)*(R(tb_)+.012),1.080,zc+np.cos(tb_)*(R(tb_)+.012)]); m=(p0+p1)/2+np.array([np.sin(tb_),-.2,np.cos(tb_)])*.012; t=np.linspace(0,1,9)[:,None]; pa=(1-t)**2*p0+2*t*(1-t)*m+t*t*p1; Q,T=tube(pa,.0045,6); w=np.linspace(0,1,9).repeat(6); w=np.r_[w,0,1][:,None]; Wb=np.r_[wa['sW'],0,0]; O.add('hang',Q,T,Wb*(1-w)+Wp*w,Q[:,:2],'leather')
for q in O.parts:
    if q['W'].shape[1]==NB: q['W']=np.c_[q['W'],np.zeros((len(q['W']),2))]
for s in S:
    if s['W'].shape[-1]==NB: s['W']=np.concatenate([s['W'],np.zeros(s['W'].shape[:-1]+(2,))],-1)
d['names']=list(d['names'])+['sword','blade']; d['par']=np.r_[d['par'],0,0]; d['jp']=np.r_[d['jp'],[org],[org]]
d.update(parts=O.parts,sheets=S,C=C,sword=sword,hd='j1'); pickle.dump(d,open('b/hero4.pkl','wb')); print('總三角形',sum(len(p['T']) for p in O.parts))
