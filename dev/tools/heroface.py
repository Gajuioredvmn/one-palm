"""主角的臉：b/boy_3.pkl → b/boy_4.pkl ＋ web/assets/boy_b.webp。原創的少年：曬過太陽、眼睛清、眉毛直、下巴收一點"""
import pickle,numpy as np,copy,shutil,os,sys
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, median_filter, distance_transform_edt as edt
d=pickle.load(open('b/boy_3.pkl','rb')); hd=next(p for p in d['parts'] if p['name']=='head'); F=d['extra']['face']; k,ty,tz=F['k'],F['y'],F['z']; f=list(F['f']); T0=np.array([0,ty,tz])
HD=d['hd'] if '/' in d['hd'] else 'heads/'+d['hd']; os.makedirs('heads/boyx',exist_ok=True); [shutil.copy(f'{HD}/{n}.webp',f'heads/boyx/{n}.webp') for n in 'nmh' if os.path.exists(f'{HD}/{n}.webp')]; d['hd']='heads/boyx'
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1)); mix=lambda a,b,t:a+(b-a)*t
s=f[1]; eL=np.array(f[4:6]); eR=np.array(f[8:10]); mo=np.array(f[16:18]); chin=f[22]
def warp(q):
    q=np.array(q,float).reshape(-1,3); o=q.copy(); fr=ss(.0,.05,q[:,2])
    # 眼睛：打開一點、大一點
    for e,sl in ((eL,f[7]),(eR,f[11])):
        dx,dy=q[:,0]-e[0],q[:,1]-e[1]; r=np.sqrt((dx/.0195)**2+(dy/.0125)**2); w=1-ss(.75,1.75,r); o[:,0]+=dx*.115*w*fr; o[:,1]+=dy*.29*w*fr
        g=np.sign(e[0]); o[:,1]+=np.where(dx*g>0,1,0)*np.abs(dx)*.05*w*fr       # 眼尾往上一點點
    # 眉骨到眼睛的距離收一點（眉壓眼，眼神才定）
    for b in (f[24:28],f[28:32]):
        x0,y0,x1,y1=b; t=(q[:,0]-x0)/(x1-x0); yb=mix(y0,y1,np.clip(t,0,1)); w=np.exp(-((q[:,1]-yb)/.010)**2)*ss(-.5,.0,t)*(1-ss(1.0,1.5,t)); o[:,1]-=.0010*w*fr
    # 鼻翼窄一點、鼻樑直
    w=np.exp(-((q[:,1]-f[33])/.013)**2-((q[:,0]/.026)**4))*fr; o[:,0]-=q[:,0]*.10*w; w=np.exp(-((q[:,1]-1.718)/.020)**2-(q[:,0]/.008)**2)*fr; o[:,2]+=.0012*w
    # 嘴：窄一點
    w=np.exp(-((q[:,1]-mo[1])/.013)**2)*(1-ss(.026,.042,np.abs(q[:,0])))*fr; o[:,0]-=q[:,0]*.085*w; w2=np.exp(-((q[:,1]-mo[1])/.011)**4)*(1-ss(.024,.034,np.abs(q[:,0])))*fr; o[:,1]-=(q[:,1]-mo[1])*.12*w2
    # 下半張臉：往下巴收，下巴短一點
    y=q[:,1]; t=ss(1.700,1.618,y)*ss(-.055,.02,q[:,2]); side=ss(.012,.045,np.abs(q[:,0])); o[:,0]-=q[:,0]*(.100*t*side+.045*t); o[:,1]+=ss(1.665,1.615,y)*.0060*ss(-.02,.05,q[:,2])
    # 顴骨下面收一點：瘦
    for g in (1,-1): w=np.exp(-((q[:,0]-g*.047)/.016)**2-((y-1.672)/.017)**2)*fr; o[:,2]-=.0022*w; o[:,0]-=g*.0012*w
    return o
Q=(hd['P']-T0)/k; Q2=warp(Q)
def zat(x,y): i=np.argsort((Q[:,0]-x)**2+(Q[:,1]-y)**2+(Q[:,2]<.03)*1.)[:6]; return Q[i,2].mean()
def pt(x,y): return warp([[x,y,zat(x,y)]])[0]
g=list(f)
for i,h in ((4,12),(8,14)): c=pt(f[i],f[i+1]); a=pt(f[i]+f[i+2],f[i+1]+f[i+3]*f[i+2]); b=pt(f[i]-f[i+2],f[i+1]-f[i+3]*f[i+2]); g[i],g[i+1]=c[:2]; g[i+2]=(a[0]-b[0])/2; g[i+3]=(a[1]-b[1])/(a[0]-b[0]); g[h]=pt(f[i],f[i+1]+f[h])[1]-c[1]; g[h+1]=c[1]-pt(f[i],f[i+1]-f[h+1])[1]
c=pt(f[16],f[17]); a=pt(f[16]+f[18],f[17]); b=pt(f[16]-f[18],f[17]); g[16],g[17]=c[:2]; g[18]=(a[0]-b[0])/2; g[22]=warp([[0,f[22],.05]])[0,1]
for i in (24,28): a=pt(f[i],f[i+1]); b=pt(f[i+2],f[i+3]); g[i:i+4]=[a[0],a[1],b[0],b[1]]
a=pt(f[32],f[33]); g[32],g[33]=a[:2]; a=pt(f[36],f[37]); g[36],g[37]=a[:2]
print('眼',[round(v,4) for v in f[4:16]],'→',[round(v,4) for v in g[4:16]]); print('嘴',f[16:20],g[16:20],'下巴',f[22],g[22])
P2=Q2*k+T0; hd['P']=P2.astype(hd['P'].dtype)
# 法線：用變形前後的面法線差轉過去
def vn(P,T,key): n=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]); m=np.zeros((key.max()+1,3)); [np.add.at(m,key[T[:,i]],n) for i in range(3)]; m/=np.linalg.norm(m,axis=1,keepdims=True)+1e-12; return m[key]
key=np.unique(np.round(Q*2e5).astype(int),axis=0,return_inverse=True)[1].ravel(); n0,n1=vn(Q,hd['T'],key),vn(Q2,hd['T'],key); N=hd['N']+(n1-n0); hd['N']=(N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-9)).astype(hd['N'].dtype); F['ir']=[.0062,1.05,.62,1]; F['f']=[round(float(v),5) for v in g]
# 嘴角：凹進去的小洞法線亂翻，會變成黑點 → 用周圍皮膚的方向
for sg in (1,-1):
    c=np.array([g[16]+sg*g[18],g[17]]); dd=np.hypot(Q2[:,0]-c[0],Q2[:,1]-c[1])+(Q2[:,2]<.03)*9; ring_=(dd>.0055)&(dd<.012)&(hd['N'][:,2]>.3); nn=hd['N'][ring_].mean(0); nn/=np.linalg.norm(nn); w=(1-ss(.0030,.0062,dd))[:,None]; N=hd['N']*(1-w)+nn*w; hd['N']=(N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-9)).astype(hd['N'].dtype); zr=np.median(Q2[ring_,2]); print('嘴角',sg,(dd<.0062).sum(),'深',zr-Q2[dd<.0062,2].min())
# ---- 貼圖：每個貼圖點在臉上的位置 ----
tx=np.asarray(Image.open(HD+'/b.webp').convert('RGB')).astype(float)/255; H,W=tx.shape[:2]; pm=np.full((H,W,3),np.nan); U=hd['uv']
for t in hd['T']:
    a=np.c_[U[t,0]*W-.5,U[t,1]*H-.5]; mn=np.maximum(np.floor(a.min(0)).astype(int),0); mx=np.minimum(np.ceil(a.max(0)).astype(int),[W-1,H-1]); e1,e2=a[1]-a[0],a[2]-a[0]; D=e1[0]*e2[1]-e1[1]*e2[0]
    if abs(D)<1e-9 or (mx<mn).any(): continue
    gx,gy=np.meshgrid(np.arange(mn[0],mx[0]+1),np.arange(mn[1],mx[1]+1)); qx,qy=gx-a[0,0],gy-a[0,1]; u=(qx*e2[1]-qy*e2[0])/D; v=(e1[0]*qy-e1[1]*qx)/D; m=(u>=-.02)&(v>=-.02)&(u+v<=1.02); pm[gy[m],gx[m]]=(1-u[m]-v[m])[:,None]*Q2[t[0]]+u[m][:,None]*Q2[t[1]]+v[m][:,None]*Q2[t[2]]
ok=~np.isnan(pm[...,0]); X,Y,Z=[np.where(ok,pm[...,i],9) for i in range(3)]; np.save('/tmp/boypm.npy',pm); print('臉上貼圖點',ok.sum()); C=tx.copy(); fr=(Z>.0)&ok
face=fr*1.*ss(-.005,.03,np.where(ok,Z,-1)); lum=lambda c:c@[.3,.59,.11]
# 痣、斑：小而暗的點補平
eye=np.zeros((H,W))
for i,h in ((4,12),(8,14)): eye=np.maximum(eye,1-ss(1.0,1.55,np.sqrt(((X-g[i])/(g[i+2]*1.12))**2+((Y-g[i+1])/.0092)**2)))
mou=1-ss(1.0,1.5,np.sqrt(((X-g[16])/(g[18]*1.12))**2+((Y-g[17])/.0125)**2)); nos=np.exp(-((X/.022)**4)-((Y-g[33]+.004)/.010)**4)
bl=np.dstack([gf(C[...,i],5) for i in range(3)]); L=lum(C); dk=gf(L,7)-gf(L,1.2); keep=np.clip(eye+mou+nos,0,1); m=ss(.018,.040,dk)*face*(1-keep); brow=np.zeros((H,W))
B={}
for sg,i in ((1,24),(-1,28)):
    x0,y0,x1,y1=g[i:i+4]; B[sg]=(x0,y0,x1,y1); t=(X-x0)/(x1-x0); yb=mix(y0,y1,np.clip(t,0,1))+.003*np.sin(np.pi*np.clip(t,0,1)); brow=np.maximum(brow,np.exp(-((Y-yb)/.0075)**4)*ss(-.25,-.02,t)*(1-ss(1.05,1.35,t)))
m*=1-brow; m=gf(m,1.2); C=C*(1-m[...,None])+bl*m[...,None]
# 舊的淡眉毛先蓋掉，再一根一根畫新的
med=np.dstack([gf(median_filter(C[...,i],31),4) for i in range(3)]); er=np.clip(brow*1.15,0,1)[...,None]*.88; C=C*(1-er)+med*er
rng=np.random.default_rng(7); A=np.zeros((H,W)); S_=1/np.nanmedian(np.abs(np.diff(X[ok.nonzero()[0].min():,:][:, :],axis=1))[ok[ok.nonzero()[0].min():,1:]])
ys,xs=np.where(ok&(Y>1.735)&(Y<1.785)&(Z>.03)); from scipy.spatial import cKDTree; tr=cKDTree(np.c_[X[ys,xs],Y[ys,xs]])
def plot(p,a,r):
    dd,ii=tr.query(p,k=5,distance_upper_bound=r*2.6)
    for d_,j in zip(dd,ii):
        if j<len(ys): A[ys[j],xs[j]]=max(A[ys[j],xs[j]],a*np.exp(-(d_/r)**2))
def shape(t):   # 眉形：直，往上揚，尾巴收尖
    up=.0056*t-.0040*max(0,t-.70)/.30*.7; wd=.0031*min(1,.50+t*2.0)*(1-.85*max(0,(t-.55)/.45)**1.5); return up,wd
for sg in (1,-1):
    x0,y0,x1,y1=B[sg]; xi,xo=sg*.0108,sg*.0565; yi=(B[1][1]+B[-1][1])/2-.0016
    for n in range(330):
        t=rng.beta(1.05,1.15); up,wd=shape(t); off=rng.uniform(-1,1)*wd; p=np.array([mix(xi,xo,t),yi+up+off]); an=mix(68,14,min(1,t*1.9))+(-26 if off>0 else 10)*min(1,t*2)+rng.normal(0,6); ln=mix(.0052,.0075,rng.random())*(1-.35*t); dr=np.array([np.cos(np.radians(an))*sg,np.sin(np.radians(an))]); a=rng.uniform(.40,.85)*(.45+.55*ss(0,.22,t))
        for u in np.linspace(0,1,12): plot(p+dr*ln*(u-.35)+np.array([0,-.0009*u*u]),a*(1-.65*abs(2*u-1)**2),.00042*(1-.4*u))
A=np.clip(gf(A,.5)*1.0,0,.74); C=C*(1-A[...,None]*.93)+np.array([.115,.082,.062])*A[...,None]*.93
base=np.zeros((H,W))
for sg in (1,-1):
    t=(X-sg*.0108)/(sg*.0457); tc=np.clip(t,0,1); yi=(B[1][1]+B[-1][1])/2-.0016; up=.0056*tc-.0040*np.clip(tc-.70,0,1)/.30*.7; wd=.0031*np.minimum(1,.50+tc*2.0)*(1-.85*np.clip((tc-.55)/.45,0,1)**1.5); base=np.maximum(base,np.exp(-((Y-yi-up)/(wd*1.05+1e-5))**2)*ss(-.04,.05,t)*(1-ss(.96,1.02,t))*fr)
C*=1-.26*gf(base,1.0)[...,None]
# 嘴角的黑點淡掉；嘴唇血色淡一點、乾一點
for sg in (1,-1): w=np.exp(-(((X-g[16]-sg*g[18])/.0050)**2+((Y-g[17])/.0042)**2))*fr; w=gf(w,1); tgt=np.dstack([gf(C[...,i],9) for i in range(3)]); C=C*(1-.72*w[...,None])+tgt*.92*.72*w[...,None]
lp=ss(.02,.07,(C[...,0]-C[...,1])-np.median((C[...,0]-C[...,1])[ok&(np.abs(X)<.05)&(Y>1.68)&(Y<1.71)]))*mou; g_=lum(C)[...,None]; C=C*(1-.30*lp[...,None])+(g_*np.array([1.16,.93,.86]))*.30*lp[...,None]
st=(np.exp(-((X/.034)**4)-((Y-1.652)/.030)**4))*fr*(1-np.clip(mou*1.3,0,1)); st=gf(st,3)[...,None]*.80; lo=np.dstack([gf(C[...,i],14) for i in range(3)]); ck=np.median(C[ok&(np.abs(np.abs(X)-.040)<.008)&(np.abs(Y-1.700)<.008)],0); hi=C-np.dstack([gf(C[...,i],3) for i in range(3)]); C=C*(1-st)+(mix(lo,ck*(lum(lo)/lum(ck))[...,None]*1.03,.75)+hi*.5)*st
# 曬過的膚色：額頭、鼻樑、顴骨曬得深一點、暖一點；眼下不要發青
sun=np.zeros((H,W)); sun+=.8*np.exp(-((Y-1.695-.02)/.020)**2-(X/.016)**2); sun+=sum(np.exp(-((X-q*.040)/.018)**2-((Y-1.708)/.015)**2) for q in (1,-1)); sun+=.6*ss(1.765,1.79,Y); sun=np.clip(sun,0,1)*face*(1-eye)
C*=1-sun[...,None]*np.array([.030,.075,.105]); C=np.clip(C,0,1)
Image.fromarray((C*255+.5).astype('u1')).save('heads/boyx/b.webp',quality=96,method=6); pickle.dump(d,open('b/boy_4.pkl','wb')); Image.fromarray((np.clip(A,0,1)*255).astype('u1')).save('r/hf_a.png')
# 預覽
from msv import rast
Tq=hd['T']; o=[]
for P_,tt in ((Q,tx),(Q2,C)): o.append(np.hstack([rast(P_,Tq,U,tt*255,v,1.585,1.80,2600,.095,.05)[0] for v in (0,-40)]))
Image.fromarray(np.clip(np.vstack(o)*1.15,0,255).astype('u1')).save('r/hf.png')
