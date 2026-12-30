"""把新做的手接到角色骨架上：python3 newhand.py hero b/hero4.pkl b/hero5.pkl   貼圖寫到 web/assets/{who}_hb、_hn"""
import bpy,sys,pickle,numpy as np; import glb; from PIL import Image; from mathutils.bvhtree import BVHTree; from mathutils import Vector
import mh; from cc import vn
who,src,dst=sys.argv[1:4]; d=pickle.load(open(src,'rb')); names=d['names']; IX=names.index; jp=np.array(d['jp'],float); NB=len(names)
nz=lambda v:v/np.linalg.norm(v)
def frame(f31,f21,f51,W):
    f=nz(f31-W); n=np.cross(f21-W,f51-W); return f,n
WR=dict(boy='hero',lai='f1',t1='f3',t2='foe',t3='f1',g1='f1',g2='foe',g3='f3',g4='foe'); hw_=WR.get(who,who); J,acc,img=glb.load(f'b/hand_{hw_}.glb'); Jh,acch,imgh=glb.load(f'b/hand_{hw_}_hi.glb')
def geo(J,acc):
    p=J['meshes'][0]['primitives'][0]; a=p['attributes']; sk=J['skins'][0]; nm=[J['nodes'][j]['name'] for j in sk['joints']]; IB=acc(sk['inverseBindMatrices']).reshape(-1,4,4); jo={n:np.linalg.inv(IB[k].T)[:3,3] for k,n in enumerate(nm)}
    ji=acc(a['JOINTS_0']).astype(int); w=acc(a['WEIGHTS_0']).astype(float); return dict(P=acc(a['POSITION']).astype(float),N=acc(a['NORMAL']).astype(float),T=acc(a['TANGENT']).astype(float),uv=acc(a['TEXCOORD_0']).astype(float),idx=acc(p['indices']).astype(int).reshape(-1,3),ji=ji,w=w,nm=nm,jo=jo)
G,H=geo(J,acc),geo(Jh,acch); print(who,'低模',len(G['P']),len(G['idx']),'高模',len(H['P']))
# ---- 烤法線 ----
def raster(uv,T,S):
    U=uv[T]*S-.5; lo=np.ceil(U.min(1)).astype(int); hi=np.floor(U.max(1)).astype(int); wh=(hi-lo+1).max(1); tid=np.full((S,S),-1,np.int32); ba=np.zeros((S,S,3),np.float32); e1=U[:,1]-U[:,0]; e2=U[:,2]-U[:,0]; det=e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]; k0=0
    for k in (1,2,3,4,6,8,12,16,24,32,48,64,96,128,256,512,2048):
        sel=np.where((wh>k0)&(wh<=k)&(np.abs(det)>1e-9))[0]; k0=k
        if not len(sel): continue
        g=np.stack(np.meshgrid(np.arange(k),np.arange(k)),-1).reshape(-1,2)
        for c in np.array_split(sel,max(1,len(sel)*len(g)//4000000+1)):
            q=lo[c][:,None]+g[None]; r=q-U[c,0][:,None]; b1=(r[...,0]*e2[c,1][:,None]-r[...,1]*e2[c,0][:,None])/det[c][:,None]; b2=(e1[c,0][:,None]*r[...,1]-e1[c,1][:,None]*r[...,0])/det[c][:,None]; b0=1-b1-b2; m=(b0>-.001)&(b1>-.001)&(b2>-.001)&(q>=0).all(-1)&(q<S).all(-1); i,j=np.where(m); x,y=q[i,j].T; tid[y,x]=c[i]; ba[y,x]=np.c_[b0[i,j],b1[i,j],b2[i,j]]
    return tid,ba
S=2048; unit=lambda a:a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
def interp(A,T,tid,ba): return (A[T[np.maximum(tid,0)]]*ba[...,None]).sum(2)
from scipy import ndimage as nd
col=np.asarray(img(J['textures'][0]['source'] if 'source' in J['textures'][0] else 0).convert('RGB').resize((S,S)),float)/255; I=[np.asarray(imgh(k).convert('RGB').resize((S,S)),float)/255 for k in range(3)]; col,nt,orm=I
ht,hb=raster(H['uv'],H['idx'],S); Nh=unit(interp(H['N'],H['idx'],ht,hb)); Th=unit(interp(H['T'][:,:3],H['idx'],ht,hb)); wh=np.sign(H['T'][H['idx'][:,0],3])[np.maximum(ht,0)][...,None]; Bh=np.cross(Nh,Th)*wh; q=nt*2-1; Nt=unit(Th*q[...,:1]+Bh*q[...,1:2]+Nh*q[...,2:3])
ix=nd.distance_transform_edt(ht<0,return_distances=False,return_indices=True); Nt=Nt[ix[0],ix[1]]; Nh=Nh[ix[0],ix[1]]
lt,lb=raster(G['uv'],G['idx'],S); Nl=unit(interp(G['N'],G['idx'],lt,lb)); P3=G['P'][G['idx']]; U3=G['uv'][G['idx']]; e1,e2=P3[:,1]-P3[:,0],P3[:,2]-P3[:,0]; u1,u2=U3[:,1]-U3[:,0],U3[:,2]-U3[:,0]; dt=u1[:,0]*u2[:,1]-u1[:,1]*u2[:,0]; sg=np.sign(dt)[:,None]
Tu=unit((e1*u2[:,1:2]-e2*u1[:,1:2])*sg); Tv=unit((e2*u1[:,:1]-e1*u2[:,:1])*sg)
def vt(X):   # 每個頂點平均，免得一格一格
    A=np.zeros_like(G['P']); ar=np.linalg.norm(np.cross(e1,e2),axis=1,keepdims=True); [np.add.at(A,G['idx'][:,k],X*ar) for k in range(3)]; return unit(A)
Tu=interp(vt(Tu),G['idx'],lt,lb); Tv=interp(vt(Tv),G['idx'],lt,lb); Tu=unit(Tu-Nl*(Tu*Nl).sum(-1,keepdims=True)); Tv=unit(Tv-Nl*(Tv*Nl).sum(-1,keepdims=True))
nm=np.stack([(Nt*Tu).sum(-1),(Nt*Tv).sum(-1)],-1)*1.35; nz_=(Nt*Nl).sum(-1); bad=(lt<0)|(nz_<.15); ix=nd.distance_transform_edt(bad,return_distances=False,return_indices=True); nm=nm[ix[0],ix[1]]; print('法線覆蓋',(lt>=0).mean().round(3),'偏角',np.degrees(np.arccos(np.clip(nz_[lt>=0],-1,1))).mean().round(1))
# 皺褶裡暗一點：高模與模糊後的高度差太貴，用法線的散度近似
dv=nd.sobel(nm[...,0],1)+nd.sobel(nm[...,1],0); cav=nd.gaussian_filter(dv,2.2); cav=np.clip(cav,-1.2,1.2)
lin=lambda c:c**2.2
cl=lin(col); tint=lin(np.array(d['tint'])/255.); Lm=(lt>=0); up=Nl[...,2]<-.5; base=np.median(cl[Lm&up],0); print('手背底色',(base**(1/2.2)*255).round(),'膚色',d['tint'])
lum=lambda c:c@np.array([.3,.6,.1]); gauss_diff=lambda a,s1,s2:nd.gaussian_filter(a,s1)-nd.gaussian_filter(a,s2)
K=dict(hero=dict(k=.98,sat=1.0),foe=dict(k=.96,sat=1.0)).get(who,dict(k=.96,sat=1.0)); cl=cl*(tint/base*K['k']); fold=np.clip(gauss_diff(lum(col),1.6,14)*-9,0,.55)[...,None]; cl=cl*(1-fold*np.array([.72,1.,1.05])); cl=cl*np.clip(1-cav[...,None]*np.array([.42,.60,.66]),.38,1.2); cl*=np.clip(orm[...,:1],.35,1)**.8
C=np.clip(cl,0,1)**(1/2.2); ro=np.clip(orm[...,1],0,1)
half=lambda a:a.reshape(S//2,2,S//2,2,-1).mean((1,3))
ix=nd.distance_transform_edt(~Lm,return_distances=False,return_indices=True); C=C[ix[0],ix[1]]; ro=ro[ix[0],ix[1]]
Image.fromarray((half(C)*255+.5).astype('u1')).save(f'web/assets/{who}_hb.webp',quality=88,method=6); Image.fromarray((np.clip(half(np.concatenate([nm*.5+.5,ro[...,None]],-1)),0,1)*255+.5).astype('u1')).save(f'web/assets/{who}_hn.webp',quality=90,method=6)
# ---- 接骨架 ----
CF_=None
if who[0]=='f' and who!='foe':
    src_=open('foe.py').read(); i_=src_.index("CFG=dict("); j_=src_.index("[WHO]",i_); PM='macrodetails/'; CF_=eval(src_[i_+4:j_])[who]
if who in WR:
    src_=open('wear.py').read(); i_=src_.index("CFG=dict("); j_=src_.index("[WHO]",i_); PM='macrodetails/'; UM=PM+'universal-male-young-'; AV=[(PM+'asian-male-young',1)]; CF_=eval(src_[i_+4:j_])[who]
if who in WR: import json as js_; CF_['body']=CF_['body']+[(k_,w_) for k_,w_ in js_.load(open('legfit.json')).get(who,[])]
body=mh.hero() if who=='hero' else mh.build(CF_['body'],1.86) if CF_ else mh.foe()
if CF_:
    for k_ in ('V','jp','tail'): body[k_]=np.asarray(body[k_],float)*CF_['s']
Bv=[f for f,g in zip(body['F'],body['G']) if g=='body']; bvh=BVHTree.FromPolygons([tuple(p) for p in body['V']],[tuple(f) for f in Bv])
FN=['thumb','index','middle','ring','little']; parts=[]
L0=np.linalg.norm(jp[IX('f31R')]-jp[IX('handR')]); L1=np.linalg.norm(G['jo']['middle_proximal']); mt=body['tail'][mh.NAMES.index('f33R')]; Lh=np.linalg.norm(mt-jp[IX('handR')]); Lw=G['P'][:,1].max(); print('原手長',Lh.round(4),'新手長',Lw.round(4),'掌長',L0.round(4),L1.round(4)); sc=(.192 if who=='hero' else (.194 if who=='boy' else .201)*CF_['s'] if who in WR else .203*(CF_['s'] if CF_ else 1))/Lw; dl=L0-.003-L1*sc; print('往前移',dl.round(4))
for s in 'RL':
    W=jp[IX('hand'+s)]; f,n=frame(jp[IX('f31'+s)],jp[IX('f21'+s)],jp[IX('f51'+s)],W)
    if n[1]>0: n=-n
    n=nz(n-f*(n@f)); t=np.cross(f,n) if s=='R' else np.cross(n,f); jo=G['jo']; f0,n0=frame(jo['middle_proximal'],jo['index_proximal'],jo['little_proximal'],jo['hand'])
    if n0[2]<0: n0=-n0
    n0=nz(n0-f0*(n0@f0)); t0=np.cross(f0,n0); M=np.outer(t,t0)+np.outer(f,f0)+np.outer(n,n0); W=W+f*dl; X=lambda P:P@M.T*sc+W
    P=X(G['P']); N=G['N']@M.T; idx=G['idx'] if s=='R' else G['idx'][:,::-1]
    # 前臂那一段先轉到我這副骨架的前臂方向
    E=jp[IX('larm'+s)]; fd=nz(E-W); fw=nz(M@np.array([0,-1.,0])); ax=np.cross(fw,fd); sn=np.linalg.norm(ax); ang=np.arctan2(sn,fw@fd); ax=ax/max(sn,1e-9); wf=(G['w']*(np.array(G['nm'])[G['ji']]=='forearm')).sum(1)
    def rot(V,a): c,s_=np.cos(a)[:,None],np.sin(a)[:,None]; return V*c+np.cross(ax,V)*s_+ax*(V@ax)[:,None]*(1-c)
    P=W+rot(P-W,wf*ang); N=rot(N,wf*ang)
    Wt=np.zeros((len(P),NB)); mp={'forearm':'larmT'+s,'hand':'hand'+s}; 
    for k,fn in enumerate(FN):
        if fn!='thumb': mp[fn+'_metacarpal']='hand'+s
        for j,b in enumerate(['metacarpal','proximal','distal'] if fn=='thumb' else ['proximal','middle','distal']): mp[f'{fn}_{b}']=f'f{k+1}{j+1}{s}'; jp[IX(f'f{k+1}{j+1}{s}')]=X(jo[f'{fn}_{b}'])
    col_=np.array([IX(mp[n_]) for n_ in G['nm']]); [np.add.at(Wt,(np.arange(len(P)),col_[G['ji'][:,k]]),G['w'][:,k]) for k in range(4)]; Wt/=Wt.sum(1,keepdims=True)
    # 前臂：收進護腕／貼著原本的手臂
    u=(P-W)@fd; k=np.clip((u-.004)/.030,0,1); k=k*k*(3-2*k)
    for i in np.where(k>0)[0]:
        h=bvh.find_nearest(Vector(P[i])); q_=np.array(h[0]); nn=np.array(h[1]); P[i]+=(q_-nn*(.0012 if who=='hero' else .0008)-P[i])*k[i]
    keep=u<(.052 if who=='hero' else .050); T=idx[keep[idx].all(1)]; us=np.unique(T); re=np.full(len(P),-1); re[us]=np.arange(len(us)); P,N,Wt,uv,T=P[us],N[us],Wt[us],G['uv'][us],re[T]; N2=vn(P,T); m=(u[us]>.0)[:,None]; N=np.where(m,N2,N); print(s,'手腕折角',np.degrees(ang).round(1),'三角',len(T))
    parts.append((P,N,uv,Wt,T))
old=[p for p in d['parts'] if p['name']=='hands'][0]; d['parts']=[p for p in d['parts'] if p['name']!='hands']; o=0; A=[[],[],[],[],[]]
for P,N,uv,Wt,T in parts: [a.append(x) for a,x in zip(A,(P,N,uv,Wt,T+o))]; o+=len(P)
P,N,uv,Wt,T=map(np.concatenate,A); d['parts'].append(dict(old,name='hands',P=P,N=N,uv=uv,W=Wt,T=T,mat='hand',ex=dict(col=np.ones((len(P),4))))); 
if who=='hero':   # 袍子底下補一層同色內襯：接縫、腋下張開時不會透
    V=body['V']; F=[f for f,g in zip(body['F'],body['G']) if g=='body']; J=lambda n:body['jp'][mh.NAMES.index(n)]; tt=np.full(len(V),-9.)
    for s in 'LR':
        a,e=J('uarm'+s),J('larm'+s); q=e-a; m=np.sign(V[:,0])==np.sign(a[0]); tt=np.where(m,((V-a)@q)/(q@q),tt)
    arm=body['W'][:,[i for i,n in enumerate(mh.NAMES) if n[:4] in('uarm','larm','hand')or n[0]=='f' and n[1].isdigit()]].sum(1); K=(V[:,1]>.99)&(V[:,1]<1.47)&((arm<.35)|(tt<.80))&(tt<.80)&~((np.abs(V[:,0])<.125)&(V[:,1]>1.27)&(V[:,2]>-.02))&~((np.abs(V[:,0])<.10)&(V[:,1]>1.40)); K&=(np.abs(V[:,0])<np.abs(J('larmL')[0])+.02)
    F=[f for f in F if K[list(f)].all()]; T2=np.array([t for f in F for t in ([[f[0],f[1],f[2]],[f[0],f[2],f[3]]] if len(f)==4 else [f])]); us=np.unique(T2); re=np.full(len(V),-1); re[us]=np.arange(len(us)); T2=re[T2]; n2=vn(V[us],T2); P2=V[us]-n2*.009; W2=np.zeros((len(us),NB)); W2[:,:body['W'].shape[1]]=body['W'][us]; d['parts'].append(dict(old,name='under',P=P2,N=n2,uv=P2[:,:2]*.2,W=W2,T=T2,mat='robe',ex=dict(col=np.tile([1,1,1,.92],(len(us),1))))); print('內襯',len(T2))
d['jp']=jp; pickle.dump(d,open(dst,'wb')); print('寫出',dst,len(P),len(T))
