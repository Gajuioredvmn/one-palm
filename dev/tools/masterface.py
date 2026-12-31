"""老人：b/master_3.pkl → b/master_4.pkl。斗笠拆成可以拿下來的一件；白髮往上梳成髻、一根木簪；長眉、兩撇長鬍、飄的長鬚；洗到發白的袍子"""
import sys; sys.path.insert(0,'/home/claude/wx')
import bpy,pickle,numpy as np,glb,os; from mathutils.bvhtree import BVHTree; from mathutils import Vector as V; from PIL import Image; from scipy.ndimage import gaussian_filter as gf
from hairkit import Kit,Cards,slerp
os.system('python3 /tmp/hat.py > /dev/null') if not os.path.exists('b/master_hat.npy') else None
if not os.path.exists('b/master_hat.npy'): import shutil; shutil.copy('/tmp/hat.npy','b/master_hat.npy')
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1)); mix=lambda a,b,t:a+(b-a)*t; rng=np.random.default_rng(5)
d=pickle.load(open('b/master_3.pkl','rb')); w=d['parts'][0]; P,T,uv,W,N=[np.asarray(w[k]).copy() for k in('P','T','uv','W','N')]; P=P.astype(float); N=N.astype(float); hat=np.load('b/master_hat.npy'); col=np.asarray(w['ex']['col'],float); IX=d['names'].index; NB=len(d['names'])
J,acc,img=glb.load('mc/master_rig.glb'); mats=J['materials'][0]; txi=lambda q:J['textures'][q]['source']; TB=img(txi(mats['pbrMetallicRoughness']['baseColorTexture']['index'])).convert('RGB'); tx=np.asarray(TB).astype(float)/255; H_,W_=tx.shape[:2]
smp=lambda u:tx[np.clip((u[:,1]%1*H_).astype(int),0,H_-1),np.clip((u[:,0]%1*W_).astype(int),0,W_-1)]
def sub(tm,name): t=T[tm]; us=np.unique(t); re=np.full(len(P),-1); re[us]=np.arange(len(us)); return dict(name=name,P=P[us].astype('f4'),T=re[t],W=W[us].astype('f4'),uv=uv[us].astype('f4'),N=N[us].astype('f4'),mat='wear',ex=dict(col=col[us]))
# ---- 斗笠：自己一根骨頭 ----
HAT=sub(hat,'hat'); hc=np.array([0,1.60,.01])
_c=np.mean([smp((HAT['uv'][HAT['T']]*np.array(b_)[None,:,None]).sum(1)) for b_ in ((1/3,)*3,(.7,.15,.15),(.15,.7,.15),(.15,.15,.7))],0); _m=np.median(_c,0); bad=(np.abs(_c-_m).max(1)>.17)|((_c.max(1)-_c.min(1))<.12); gd=np.where(~bad)[0]; print('斗笠雜色',bad.sum(),'/',len(bad)); bi_=np.where(bad)[0]; n0=len(HAT['P']); idx=HAT['T'][bi_].ravel(); src=HAT['T'][gd[np.random.default_rng(1).integers(0,len(gd),len(bi_))]].ravel()
for k_ in('P','W','N'): HAT[k_]=np.r_[HAT[k_],HAT[k_][idx]]
HAT['uv']=np.r_[HAT['uv'],HAT['uv'][src]]; HAT['ex']['col']=np.r_[HAT['ex']['col'],HAT['ex']['col'][idx]]; HAT['T'][bi_]=np.arange(n0,n0+len(idx)).reshape(-1,3)
# ---- 頭頂：襯圈以上剪掉，換成圓頂 ----
c=P[T].mean(1); pl=1.6555+.137*c[:,2]; top=(c[:,1]>pl)&(c[:,1]>1.60)&~hat; keep=~hat&~top
rim=np.unique(T[keep]); q=P[rim]; q=q[(q[:,1]>1.6555+.137*q[:,2]-.012)&(np.hypot(q[:,0],q[:,2])<.14)]; cx=(q[:,0].max()+q[:,0].min())/2; cz=(q[:,2].max()+q[:,2].min())/2; ax=np.ptp(q[:,0])/2; az=np.ptp(q[:,2])/2; print('頭頂圈',cx.round(4),cz.round(4),ax.round(4),az.round(4),len(q))
whiteuv=None; ct=c[keep]; cl=smp(uv[T[keep]].mean(1)); hw=(cl.max(1)-cl.min(1)<.10)&(cl.mean(1)>.62)&(ct[:,2]<-.04)&(ct[:,1]>1.57); whiteuv=np.median(uv[T[keep]][hw].mean(1),0) if hw.any() else None; k_=np.argmin(np.abs(uv[T[keep]].mean(1)-whiteuv).sum(1)+(~hw)*9); whiteuv=uv[T[keep][k_]].mean(0); print('白髮色',smp(whiteuv[None]))
nu,nv=48,14; D=[]; 
for j in range(nv+1):
    f=j/nv*np.pi/2
    for i in range(nu): a=i/nu*2*np.pi; r=np.cos(f)**.86; fr_=max(0,np.cos(a))**2*(1-j/nv); x,z=ax*(1-.02*fr_)*r*np.sin(a),az*(1-.055*fr_)*r*np.cos(a); y=1.6555-.008+.137*(cz+az*np.cos(a))*(1-j/nv)+.137*cz*(j/nv)+.058*np.sin(f); D.append([cx+x,y,cz+z])
D=np.array(D); DT=[]; 
for j in range(nv):
    for i in range(nu): a,b,e,g=j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i; DT+=[[a,b,e],[a,e,g]]
DT=np.array(DT); DN=(D-[cx,1.60,cz])/[ax**2,.10**2,az**2]; DN/=np.linalg.norm(DN,axis=1,keepdims=True); fn=np.cross(D[DT[:,1]]-D[DT[:,0]],D[DT[:,2]]-D[DT[:,0]]); DT=np.where(((fn*DN[DT[:,0]]).sum(1)<0)[:,None],DT[:,::-1],DT); WH=np.zeros(NB); WH[IX('head')]=1
# ---- 雕出來的鬍子縮回下巴，外面換成一絲一絲的 ----
vc=smp(uv); white=(vc.max(1)-vc.min(1)<.16)&(vc.mean(1)>.42); low=ss(1.492,1.470,P[:,1])*ss(.020,.050,P[:,2]); hb=W[:,IX('head')]>.35; bd=(P[:,1]<1.505)&(P[:,2]>.025)&(np.abs(P[:,0])<.10)&hb&(P[:,1]>1.18)
used=np.isin(np.arange(len(P)),np.unique(T[keep])); vl=vc@[.3,.59,.11]; skinlike=(vc[:,0]-vc[:,2]>.18)&(P[:,1]>1.44)&(P[:,2]<.070); bd&=used&~skinlike
key=np.unique(np.round(P*2e4).astype(int),axis=0,return_inverse=True)[1].ravel(); nk=key.max()+1; vmx=np.zeros(nk); np.maximum.at(vmx,key,vl); vwm=np.full(nk,-9.); np.maximum.at(vwm,key,vc[:,0]-vc[:,2]); g=np.zeros(nk,bool); g[key[bd&(P[:,2]>.05)]]=1; Pk=np.zeros((nk,3)); Pk[key]=P; Tk=key[T[keep]]
okv=(Pk[:,1]>1.24)&(Pk[:,1]<1.50)&(np.abs(Pk[:,0])<.088)&(Pk[:,2]>.045)
robe=(vmx<.30)&(vwm<-.012)
for it in range(60):
    n0=g.sum(); e=g[Tk].any(1); q_=np.unique(Tk[e]); q_=q_[okv[q_]&~robe[q_]]; g[q_]=1
    if g.sum()==n0: break
for it in range(3): e=g[Tk].sum(1)>=2; q_=np.unique(Tk[e]); q_=q_[okv[q_]&(Pk[q_,1]<1.42)]; g[q_]=1
bd|=g[key]&used; print('鬍子點',bd.sum(),P[bd].min(0).round(3),P[bd].max(0).round(3),it)
y=P[bd,1]; t=np.clip((1.492-y)/.27,0,1); P0=P.copy(); P[bd,1]=np.where(y<1.492,1.492-.046*(1-np.exp(-t*4.2)),y); k=ss(0,.35,t); P[bd,0]*=1-.42*k; P[bd,2]=mix(P[bd,2],.066+.030*np.sqrt(np.clip(1-(P[bd,0]/.075)**2,0,1)),k)
sd=used&~bd&(P[:,1]<1.486)&(P[:,1]>1.36)&(np.abs(P[:,0])>.040)&(np.abs(P[:,0])<.10)&(P[:,2]>.004)&(P[:,2]<.075)&(vc.max(1)-vc.min(1)<.16)&(vl>.36); print('腮邊',sd.sum()); P[sd,1]=1.486-.012*(1-np.exp(-(1.486-P[sd,1])/.02)); P[sd,0]*=.90; P[sd,2]=np.maximum(P[sd,2],.030)
# 掛在臉旁邊的鬚、小鬍子尾巴也收
ms=hb&(P0[:,1]<1.500)&(P0[:,1]>1.45)&(P0[:,2]>.10)&~bd; print('小鬍子尾',ms.sum())
from cc import vn
B=dict(sub(keep,'w_all')); BN=vn(B['P'].astype(float),B['T']); sel=np.linalg.norm(B['P']-P0[np.unique(T[keep])],axis=1)>1e-5; B['N'][sel]=BN[sel]
# ---- 頭髮 ----
AP=np.r_[B['P'].astype(float),D]; AT=np.r_[B['T'],DT+len(B['P'])]; hs=(AP[AT].mean(1)[:,1]>1.40); bvh=BVHTree.FromPolygons([tuple(v) for v in AP],[tuple(map(int,t_)) for t_ in AT[hs]])
C=np.array([cx,1.605,cz-.004]); K=Kit(bvh,C,rng)
def hl(az_):   # 髮際線（度）：前面在額頭上緣，鬢角到耳前，後面到頸
    a=np.degrees(np.abs((az_+np.pi)%(2*np.pi)-np.pi)); return np.interp(a,[0,10,28,48,62,74,88,104,125,180],[33.5,36,37.5,30,10,-4,6,-6,-24,-27])+1.6*np.sin(az_*9+1)+1.1*np.sin(az_*17)
kn=K.dirv(np.pi,np.radians(52)); K.cap(kn,hl,[(-1.5,.0016,150),(0,.0030,230),(3,.0042,190),(7,.0056,120),(15,.0066,70),(25,.0062,50),(38,.0050,30)],full=True,mess=.85,fine=True); Kp=K.C+kn*(K.rad(kn)+.006); b0_=len(K.H.P); K.bun(Kp,kn,.0225,.044); b1_=len(K.H.P)
# 幾根沒梳進去的細毛
for i in range(26):
    a=rng.uniform(-np.pi,np.pi); D0=K.dirv(a,np.radians(hl(a)+rng.uniform(-3,6))); r0=K.C+D0*(K.rad(D0)+.002); o=np.array([D0[0],rng.uniform(-.5,.4),D0[2]]); o/=np.linalg.norm(o); L=rng.uniform(.012,.028); tt=np.linspace(0,1,7)[:,None]; K.H.add(r0+o*L*tt+np.array([0,-.35*L,0])*tt**2,np.tile(D0,(7,1)),.0022*(1-.7*tt[:,0]),0,1,rng.integers(0,4),1.05)
H=K.H; body=BVHTree.FromPolygons([tuple(v) for v in AP],[tuple(map(int,t_)) for t_ in AT])
def front(x,y,z0=.5): h=body.ray_cast(V((x,y,z0)),V((0,0,-1))); return h[0].z if h[0] is not None else None
WL=[]   # 每張髮片每個點靠胸口的程度
def mark(n0,f): WL.append((n0,len(H.P),f))
SP=IX('spine3'); NK=IX('neck')
def strand(p0,dr,L,wd,out=.012,seg=14,slot=None,shade=1.,spread=0.,chest=.85,curl=0.):
    p=[np.array(p0,float)]; v=np.array(dr,float); v/=np.linalg.norm(v); ph=rng.uniform(0,6.28); n0=len(H.P)
    for i in range(1,seg):
        u=i/(seg-1); v=v*.72+np.array([spread*(1-u),-1.,.02])*.28; v/=np.linalg.norm(v); q=p[-1]+v*L/(seg-1); q[0]+=np.sin(ph+u*5.2)*curl*u*.012; q[2]+=np.cos(ph+u*4.4)*curl*u*.008; f=front(q[0],q[1]); 
        if f is not None and f>-.05: q[2]=max(q[2],f+out*(.55+.45*u))
        p.append(q)
    p=np.array(p); 
    for _ in range(2): p[1:-1]=p[1:-1]*.5+(p[:-2]+p[2:])*.25
    n=np.tile([0,.05,1.],(seg,1)); n[:,0]=np.clip(p[:,0]*9,-.8,.8)*(1-np.linspace(0,1,seg)*.6); n/=np.linalg.norm(n,axis=1,keepdims=True); u=np.linspace(0,1,seg); H.add(p,n,wd*np.interp(u,[0,.12,.55,1],[.55,1,.86,.18]),0,1,rng.integers(0,4) if slot is None else slot,shade*rng.uniform(.93,1.06)); mark(n0,(seg,chest))
def surf(x,y,z0=.5): h=bvh.ray_cast(V((x,y,z0)),V((0,0,-1))); return np.array(h[0]) if h[0] is not None else None
# 下巴長鬚：中間最長，越往兩邊越短，收成一束尖
for row,(yy,n,ln) in enumerate([(1.452,26,.285),(1.462,30,.262),(1.474,32,.225),(1.486,28,.170)]):
    for i in range(n):
        x=mix(-.046,.046,(i+.5*(row%2)+rng.uniform(-.2,.2))/n); s_=surf(x,yy+abs(x)*.25); 
        if s_ is None: continue
        e=1-(abs(x)/.050)**1.6*.62; strand(s_+[0,0,.0015],[x*3.,-.75,.55-.2*row*.3],ln*e*rng.uniform(.86,1.10),.0098*rng.uniform(.7,1.2),out=.010+.004*row,spread=-x*9.5,shade=1.0-.04*(3-row),curl=.8)
# 腮鬚：耳前到下巴，短一點、貼著臉
for sg in(1,-1):
    for row in range(3):
        for i in range(11):
            u=(i+.5*(row%2))/10; x=sg*mix(.0745,.044,u**1.1)*(1-.05*row); yy=mix(1.532,1.478,u)-.007*row; h=bvh.ray_cast(V((sg*.3,yy,mix(.030,.085,u)-.004*row)),V((-sg,0,0))); 
            if h[0] is None or abs(h[0].x)<.03: continue
            p0=np.array(h[0])+np.array([sg*.0012,0,0]); strand(p0,[sg*.10,-1,.42],mix(.045,.115,u)*rng.uniform(.85,1.15),.0080*rng.uniform(.8,1.1),out=.006,spread=-sg*.16,chest=.25+.5*u,curl=.6)
# 兩撇長鬍：從人中往外、垂下來
for sg in(1,-1):
    for i in range(16):
        u=i/15; x=sg*mix(.006,.034,u); yy=1.5235-.0085*u*u+rng.uniform(-.0015,.0015); s_=surf(x,yy); 
        if s_ is None: continue
        strand(s_+[0,0,.0012],[sg*2.4,-.50-.3*u,.30],mix(.165,.120,u)*rng.uniform(.85,1.12),.0066*rng.uniform(.8,1.1),out=.022,spread=sg*.55*(1-u),chest=.7,curl=.7,seg=16)
# 長眉：順著眉骨往外，尾巴垂下來
f=d['extra']['face']['f']
for sg,b in((1,f[24:28]),(-1,f[28:32])):
    for i in range(46):
        u=rng.beta(1.3,1.0); x=mix(b[0],b[2],u)*1.0; yy=mix(b[1],b[3],u)+.003*np.sin(np.pi*u)+rng.uniform(-.0024,.0022); s_=surf(x,yy); 
        if s_ is None: continue
        L=mix(.010,.034,ss(.45,1,u))*rng.uniform(.8,1.2); tt=np.linspace(0,1,9)[:,None]; dr=np.array([sg*(.75+.25*u),.55-.75*u,.25]); dr/=np.linalg.norm(dr); p=s_+[0,0,.0006]+dr*L*tt+np.array([sg*.10,-.95,-.12])*L*tt**2*ss(.35,1,u); n0=len(H.P); H.add(p,np.tile([sg*.25,.1,1.],(9,1)),.0040*np.interp(tt[:,0],[0,.2,.6,1],[.5,1,.8,.2]),0,1,rng.integers(0,4),1.04)
# 鬢邊垂下來兩縷
for sg in(1,-1):
    for i in range(6): h=bvh.ray_cast(V((sg*.3,1.600-.006*i,.040+rng.uniform(-.006,.006))),V((-sg,0,0))); p0=np.array(h[0])+[sg*.0015,0,0]; strand(p0,[sg*.35,-1,.18],rng.uniform(.20,.27),.0062,out=.014,spread=sg*.03,chest=.8,curl=1.,seg=16)
hair=K.part(WH,'hair'); 
for n0,n1,(seg,ch) in WL:
    u=np.repeat(np.linspace(0,1,seg),2); k=ch*ss(.18,.95,u); L_=hair['W'][n0:n1]; L_[:]=0; L_[:,IX('head')]=1-k; L_[:,SP]=k*.72; L_[:,NK]=k*.28
# 木簪
ex=np.array([1.,0,0]); pc=Kp+kn*.017; xs=np.linspace(-.062,.070,14); rr=np.interp(xs,[-.062,-.05,.05,.060,.066,.070],[.0010,.0022,.0028,.0040,.0046,.0022]); QP=[];QT=[]; ez=np.cross(ex,kn)
for i,x in enumerate(xs):
    for k in range(8): a=k/8*2*np.pi; QP.append(pc+ex*x+kn*(.004*np.sin(x*22))+(np.cos(a)*kn+np.sin(a)*ez)*rr[i])
for i in range(13):
    for k in range(8): a,b=i*8+k,i*8+(k+1)%8; QT+=[[a,b,b+8],[a,b+8,a+8]]
QP=np.array(QP); QT=np.array(QT); hu=smp(HAT['uv']); wuv=HAT['uv'][np.argsort(hu.mean(1))[int(len(hu)*.12)]]
pin=dict(name='pin',P=QP.astype('f4'),T=QT,W=np.tile(WH,(len(QP),1)).astype('f4'),uv=np.tile(wuv,(len(QP),1)).astype('f4')+rng.uniform(-.002,.002,(len(QP),2)).astype('f4'),N=vn(QP,QT).astype('f4'),mat='wear',ex=dict(col=np.ones((len(QP),4))))
dome=dict(name='dome',P=D.astype('f4'),T=DT,W=np.tile(WH,(len(D),1)).astype('f4'),uv=np.tile(whiteuv,(len(D),1)).astype('f4')+np.c_[np.sin(np.arange(len(D))*1.3),np.cos(np.arange(len(D))*2.1)].astype('f4')*.004,N=DN.astype('f4'),mat='wear',ex=dict(col=np.ones((len(D),4))*[.8,.8,.8,1]))
# 掛斗笠的繩子：繞過領口、在鬍子底下
def on(x,y,z0): h=body.ray_cast(V((x,y,z0)),V((0,0,-1 if z0>0 else 1))); return np.array(h[0])+[0,0,.0035 if z0>0 else -.0035]
R_=[]; 
for sg in(1,-1):
    pts=[on(sg*.030,1.345,-.5),on(sg*.050,1.400,-.5)]; h=body.ray_cast(V((sg*.078,1.490,-.030)),V((0,-1,0))); pts.append(np.array(h[0])+[0,.0035,0]); h=body.ray_cast(V((sg*.080,1.490,.012)),V((0,-1,0))); pts.append(np.array(h[0])+[0,.0035,0]); pts+=[on(sg*.066,1.372,.5),on(sg*.036,1.330,.5),on(sg*.006,1.296,.5)]; pts=np.array(pts); t0=np.linspace(0,1,len(pts)); t1=np.linspace(0,1,34); q=np.c_[[np.interp(t1,t0,pts[:,i]) for i in range(3)]].T
    for _ in range(4): q[1:-1]=q[1:-1]*.5+(q[:-2]+q[2:])*.25
    R_.append(q)
CP=[];CT=[]
for q in R_:
    tg=np.gradient(q,axis=0); tg/=np.linalg.norm(tg,axis=1,keepdims=True); o0=len(CP); u_=np.cross(tg,[0,0,1.]); u_/=np.linalg.norm(u_,axis=1,keepdims=True)+1e-9; v_=np.cross(tg,u_)
    for i in range(len(q)): CP+=[q[i]+(np.cos(k*np.pi/3)*u_[i]+np.sin(k*np.pi/3)*v_[i])*.0019 for k in range(6)]
    for i in range(len(q)-1):
        for k in range(6): a,b=o0+i*6+k,o0+i*6+(k+1)%6; CT+=[[a,b,b+6],[a,b+6,a+6]]
CP=np.array(CP); CT=np.array(CT); cord=dict(name='cord',P=CP.astype('f4'),T=CT,W=np.zeros((len(CP),NB),'f4'),uv=np.tile(wuv,(len(CP),1)).astype('f4'),N=vn(CP,CT).astype('f4'),mat='wear',ex=dict(col=np.ones((len(CP),4))))
# 新骨頭
d['names']=list(d['names'])+['hat','cord','bun']; d['par']=np.r_[d['par'],IX('head'),IX('spine3'),IX('head')]; _j=np.asarray(d['jp'],float); d['jp']=np.r_[_j,[_j[IX('head')],_j[IX('spine3')],_j[IX('head')]]]; HAT['W'][:]=0
for p_ in [B,HAT,pin,dome,cord,hair]+d['parts'][1:]: p_['W']=np.c_[p_['W'],np.zeros((len(p_['W']),3))].astype('f4')
HAT['W'][:,-3]=1; cord['W'][:,-2]=1; hair['W'][b0_:b1_]=0; hair['W'][b0_:b1_,-1]=1; pin['W'][:]=0; pin['W'][:,-1]=1; d['parts']=[B,HAT,pin,dome,cord,hair]+d['parts'][1:]
# ---- 貼圖：袍子洗到發白；臉乾淨一點、有血色 ----
L=tx@[.3,.59,.11]; blue=ss(.012,.05,gf(tx[...,2]-tx[...,0],1.2)); dark=ss(.42,.30,gf(L,1.5)); lap=np.zeros(L.shape,bool)
m=gf(blue*dark,1.); l=gf(L,.7); lo=gf(np.where(m>.3,l,.085),26); det=np.clip(l/np.maximum(lo,.02),.35,3.2)**.42; glo=np.clip(lo/.085,.6,1.8)**.18; R=np.clip(np.array([.655,.672,.655])*(.90*det*glo)[...,None],0,.86); C_=tx*(1-m[...,None])+R*m[...,None]
g=C_@[.3,.59,.11]; sk=ss(.06,.14,tx[...,0]-tx[...,2])*ss(.30,.42,L); C_=C_*(1-sk[...,None]*.0)
# 髮根：額頭上緣的皮膚慢慢過渡到白髮（一絲一絲）
Tb=B['T']; Pb=B['P'].astype(float); Ub=B['uv']; ch=Pb[Tb].mean(1); sl=np.where((ch[:,1]>1.610)&(ch[:,2]>.0))[0]
for t in Tb[sl]:
    a=np.c_[Ub[t,0]*W_-.5,Ub[t,1]*H_-.5]; mn=np.maximum(np.floor(a.min(0)).astype(int),0); mx=np.minimum(np.ceil(a.max(0)).astype(int),[W_-1,H_-1]); e1,e2=a[1]-a[0],a[2]-a[0]; D_=e1[0]*e2[1]-e1[1]*e2[0]
    if abs(D_)<1e-9 or (mx<mn).any(): continue
    gx,gy=np.meshgrid(np.arange(mn[0],mx[0]+1),np.arange(mn[1],mx[1]+1)); qx,qy=gx-a[0,0],gy-a[0,1]; u=(qx*e2[1]-qy*e2[0])/D_; v=(e1[0]*qy-e1[1]*qx)/D_; k=(u>=-.02)&(v>=-.02)&(u+v<=1.02)
    if not k.any(): continue
    q=(1-u[k]-v[k])[:,None]*Pb[t[0]]+u[k][:,None]*Pb[t[1]]+v[k][:,None]*Pb[t[2]]; an=np.arctan2(q[:,0]-cx,q[:,2]-cz); dd=(1.6555+.137*q[:,2])-q[:,1]; nz=.5+.5*np.sin(an*230+3*np.sin(an*41)+q[:,1]*90); wv=.0045*np.sin(an*9+1)+.003*np.sin(an*17); al=ss(.019+wv+.010*nz,.001,dd)*(.55+.45*nz); C_[gy[k],gx[k]]=C_[gy[k],gx[k]]*(1-al[:,None])+np.array([.80,.78,.74])*al[:,None]
Image.fromarray((np.clip(C_,0,1)*255+.5).astype('u1')).save('web/assets/master_wb.webp',quality=84,method=6); n_=np.asarray(img(txi(mats['normalTexture']['index'])).convert('RGB').resize((1024,1024),Image.LANCZOS),float); r_=np.asarray(img(txi(mats['pbrMetallicRoughness']['metallicRoughnessTexture']['index'])).convert('RGB').resize((1024,1024),Image.LANCZOS),float); Image.fromarray(np.stack([n_[...,0],n_[...,1],r_[...,1]],-1).astype('u1')).save('web/assets/master_wn.webp',quality=86,method=6)
d['extra']['hair']=[.205,.199,.185]; d['extra']['skin']=[round(v*1.28,3) for v in d['extra']['skin']]; d['extra']['face']['ir']=[.0060,1.0,.75,1]; pickle.dump(d,open('b/master_4.pkl','wb')); print('髮片',len(hair['P']),'點',os.path.getsize('web/assets/master_wb.webp')//1024,'KB')
from msv import rast
A=np.r_[B['P'],D,QP]; tr=np.r_[B['T'],DT+len(B['P']),QT+len(B['P'])+len(D)]; uu=np.r_[B['uv'],dome['uv'],pin['uv']]; c3=A[tr].mean(1); tr=tr[c3[:,1]>1.15]; t8=np.clip(C_,0,1)*255
o=np.hstack([rast(A,tr,uu,t8,v,1.18,1.76,1000,.20,.02)[0] for v in (0,-45,-90,180)]); Image.fromarray(np.clip(o,0,255).astype('u1')).save('r/mf.png')
HP=hair['P']; HT=hair['T']; A2=np.r_[A,HP]; t2=np.r_[tr,HT+len(A)]; u2=np.r_[uu,np.tile([-1.,-1.],(len(HP),1))]
