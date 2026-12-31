"""小時候的主角：把整塊不會動的手換成主角那雙有手指的手（縮小）。python3 kidhand.py → b/kid_3.pkl，再 pack.py"""
import bpy,pickle,numpy as np,glb,mh; from mathutils.bvhtree import BVHTree; from mathutils import Vector; from cc import vn,cut,side; from scipy.spatial import cKDTree; from PIL import Image
d=pickle.load(open('b/kid_2.pkl','rb')); names=d['names']; IX=names.index; jp=np.array(d['jp'],float); NB=len(names); nz=lambda v:v/np.linalg.norm(v)
J,acc,img=glb.load('b/hand_hero.glb'); p=J['meshes'][0]['primitives'][0]; a=p['attributes']; sk=J['skins'][0]; nm=[J['nodes'][j]['name'] for j in sk['joints']]; IB=acc(sk['inverseBindMatrices']).reshape(-1,4,4); jo={n:np.linalg.inv(IB[k].T)[:3,3] for k,n in enumerate(nm)}
G=dict(P=acc(a['POSITION']).astype(float),N=acc(a['NORMAL']).astype(float),uv=acc(a['TEXCOORD_0']).astype(float),idx=acc(p['indices']).astype(int).reshape(-1,3),ji=acc(a['JOINTS_0']).astype(int),w=acc(a['WEIGHTS_0']).astype(float))
B=[q for q in d['parts'] if q['mat']=='wear'][0]; print([ (q['name'],q['mat'],len(q['P'])) for q in d['parts']]); BP=np.asarray(B['P'],float); BT=np.asarray(B['T']); BW=np.asarray(B['W'],float); wb=np.asarray(Image.open('b/kid_wb_orig.webp').convert('RGB'),float)/255; hb=np.asarray(Image.open('web/assets/boy_hb.webp').convert('RGB'),float)/255
samp=lambda im,uv:im[np.clip((uv[:,1]%1*im.shape[0]).astype(int),0,im.shape[0]-1),np.clip((uv[:,0]%1*im.shape[1]).astype(int),0,im.shape[1]-1)]**2.2
def frame(f31,f21,f51,W): f=nz(f31-W); n=np.cross(f21-W,f51-W); return f,n
# ---- 小孩的手：手指短一點、胖一點，手背鼓鼓的，沒有筋 ----
hn0=np.asarray(Image.open('web/assets/boy_hn.webp').convert('RGB'),float)/255
def soft():
    P=G['P'].copy(); ID=G['idx']; w=G['w']; J_=np.array(nm)[G['ji']]; _,g=np.unique(np.round(P,5),axis=0,return_inverse=True); g=g.ravel(); n=g.max()+1; Q=np.zeros((n,3)); Q[g]=P
    e=np.unique(np.sort(g[np.r_[ID[:,[0,1]],ID[:,[1,2]],ID[:,[2,0]]]],1),axis=0); e=e[e[:,0]!=e[:,1]]; dg=np.bincount(e.ravel(),minlength=n)[:,None]
    nail=hn0[np.clip((G['uv'][:,1]%1*1024).astype(int),0,1023),np.clip((G['uv'][:,0]%1*1024).astype(int),0,1023),2]<.40; nl=np.zeros(n); np.maximum.at(nl,g,nail.astype(float))
    for _ in range(3): q=np.zeros(n); np.maximum.at(q,e[:,0],nl[e[:,1]]); np.maximum.at(q,e[:,1],nl[e[:,0]]); nl=np.maximum(nl,q*.7)
    fw_=np.zeros((n,5)); 
    for k,fn in enumerate(['thumb','index','middle','ring','little']):
        t=np.zeros(len(P)); 
        for b in (['proximal','distal'] if fn=='thumb' else ['proximal','middle','distal']): t+=(w*(J_==f'{fn}_{b}')).sum(1)
        fw_[g,k]=t
    N_=lambda X:vn(X[g],ID); 
    for it in range(26):                                        # 磨平筋、關節的皺摺；磨掉的體積再補回來
        for lam in (.55,-.42):
            m=np.zeros((n,3)); np.add.at(m,e[:,0],Q[e[:,1]]); np.add.at(m,e[:,1],Q[e[:,0]]); m/=np.maximum(dg,1); Q+=(m-Q)*lam*(1-.85*nl)[:,None]*np.where(dg>2,1,0)
    jn={k:v.copy() for k,v in jo.items()}; tip={}
    hz=1-np.clip(fw_.sum(1),0,1); yv=Q[:,1]; cz=np.median(Q[(hz>.8)&(yv>0)][:,2]); 
    up=np.clip((yv+.004*0)/(.25*P[:,1].max()),0,1); Q[:,2]=cz+(Q[:,2]-cz)*(1+.20*hz*up)          # 手掌厚一點
    for k,fn in enumerate(['thumb','index','middle','ring','little']):
        o=jo[f'{fn}_proximal']; c=fw_[:,k]; a=Q[(c>.9)]; ax=nz(a[np.argsort((a-o)@nz(jo[f'{fn}_distal']-o))[-30:]].mean(0)-o); L=((a-o)@ax).max(); sl=.90 if fn=='thumb' else .84; 
        rel=Q-o; al=rel@ax; rd=rel-np.outer(al,ax); u_=np.clip(al/L,0,1); fat=1.17-.09*u_; kk=np.clip(c,0,1)[:,None]
        Q=Q+((o+np.outer(np.where(al>0,al*sl,al),ax)+rd*fat[:,None])-Q)*kk
        for b in (['proximal','distal'] if fn=='thumb' else ['proximal','middle','distal']):
            r_=jo[f'{fn}_{b}']-o; al_=r_@ax; jn[f'{fn}_{b}']=o+ax*al_*sl+(r_-ax*al_)
    P=Q[g]; return P,vn(P,ID),jn
Y0=G['P'][:,1].max(); PS,NS,jo2=soft(); G['P']=PS; G['N']=NS; jo={**jo,**jo2}
fcut=np.full(len(BP),.05); parts=[]; cw=[]; ch=[]; FN=['thumb','index','middle','ring','little']; bvh=BVHTree.FromPolygons([tuple(q) for q in BP],[tuple(map(int,t)) for t in BT])
for s in 'RL':
    W=jp[IX('hand'+s)]; hw=BW[:,IX('hand'+s)]; hv=BP[hw>.6]; E=jp[IX('larm'+s)]; f,n=frame(jp[IX('f31'+s)],jp[IX('f21'+s)],jp[IX('f51'+s)],W); 
    if n[1]>0: n=-n
    # 真正的手往哪裡長：看模型上手的頂點
    fm=nz(np.percentile(hv@nz(W-E),97)*0+hv[np.argsort((hv-W)@nz(W-E))[-40:]].mean(0)-W); L=float(np.percentile((hv-W)@fm,99.5)); print(s,'原手長',round(L,4),'方向差',np.degrees(np.arccos(f@fm)).round(1),'手寬',np.ptp((hv-W)@nz(np.cross(fm,n))).round(3))
    n=nz(n-f*(n@f)); t=np.cross(f,n) if s=='R' else np.cross(n,f); f0,n0=frame(jo['middle_proximal'],jo['index_proximal'],jo['little_proximal'],jo['hand'])
    if n0[2]<0: n0=-n0
    n0=nz(n0-f0*(n0@f0)); t0=np.cross(f0,n0); M=np.outer(t,t0)+np.outer(f,f0)+np.outer(n,n0); sc=1.06*max(.118,min(.140,L*1.02))/Y0; X=lambda P_:P_@M.T*sc+W
    P=X(G['P']); N=G['N']@M.T; idx=G['idx'] if s=='R' else G['idx'][:,::-1]
    fd=nz(E-W); fw=nz(M@np.array([0,-1.,0])); ax=np.cross(fw,fd); sn=np.linalg.norm(ax); ang=np.arctan2(sn,fw@fd); ax=ax/max(sn,1e-9); wf=(G['w']*(np.array(nm)[G['ji']]=='forearm')).sum(1)
    def rot(V,a_): c,s_=np.cos(a_)[:,None],np.sin(a_)[:,None]; return V*c+np.cross(ax,V)*s_+ax*(V@ax)[:,None]*(1-c)
    P=W+rot(P-W,wf*ang); N=rot(N,wf*ang)
    Wt=np.zeros((len(P),NB)); mp={'forearm':'larmT'+s,'hand':'hand'+s}
    for k,fn in enumerate(FN):
        if fn!='thumb': mp[fn+'_metacarpal']='hand'+s
        for j,b in enumerate(['metacarpal','proximal','distal'] if fn=='thumb' else ['proximal','middle','distal']): mp[f'{fn}_{b}']=f'f{k+1}{j+1}{s}'; jp[IX(f'f{k+1}{j+1}{s}')]=X(jo[f'{fn}_{b}'])
    col=np.array([IX(mp[q]) for q in nm]); [np.add.at(Wt,(np.arange(len(P)),col[G['ji'][:,k]]),G['w'][:,k]) for k in range(4)]; Wt/=Wt.sum(1,keepdims=True)
    # 手腕：貼到原本的前臂上，往手肘那頭藏進皮膚裡
    u=(P-W)@fd; k=np.clip((u+.016)/.022,0,1); k=k*k*(3-2*k)
    for i in np.where((k>0)&(u<.05))[0]:
        h=bvh.find_nearest(Vector(P[i])); P[i]+=(np.array(h[0])-np.array(h[1])*(.0042*np.clip((u[i]-.0085)/.007,0,1)-.0002*(1-np.clip((u[i]-.0085)/.007,0,1)))-P[i])*k[i]
    ov=np.where(u>-.016)[0]; oa=np.where(((BP-W)@fd>.004)&((BP-W)@fd<.08)&(np.linalg.norm(BP-W,axis=1)<.12)&(BW[:,[IX('larm'+s),IX('larmT'+s),IX('hand'+s)]].sum(1)>.8))[0]; dq,iq=cKDTree(BP[oa]).query(P[ov],4); wq=1/(dq+.002)**2; wq/=wq.sum(1,keepdims=True); kb=np.clip((u[ov]+.016)/.021,0,1)[:,None]; Wt[ov]=Wt[ov]*(1-kb)+(BW[oa][iq]*wq[...,None]).sum(1)*kb; Wt/=Wt.sum(1,keepdims=True)
    keep=u<.020; T=idx[keep[idx].all(1)]; us=np.unique(T); re=np.full(len(P),-1); re[us]=np.arange(len(us)); T=re[T]; ub=u[us]; parts.append((P[us],np.where((ub>-.004)[:,None],vn(P[us],T),N[us]),G['uv'][us],Wt[us],T))
    ub_=(BP-W)@fd; near=(hw>.02)|(BW[:,[IX('larm'+s),IX('larmT'+s)]].sum(1)>.3); near&=np.linalg.norm(BP-W,axis=1)<.22; fcut=np.where(near,np.minimum(fcut,ub_-.009),fcut)
    a_=(hw>.6)&(ub_<0)&(ub_>-.09); cw.append(samp(wb,np.asarray(B['uv'])[a_])); hm=(u>-.03)&(u<.02); ch.append(samp(hb,G['uv'][hm])); print(s,'手腕點',int(a_.sum()),'角',np.degrees(ang).round(1))
A0=dict(P=np.asarray(B['P'],float),W=BW,uv=np.asarray(B['uv'],float),N=np.asarray(B['N'],float),col=np.asarray(B['ex']['col'],float),fc=fcut); A1,T1,f1=cut(A0,BT,fcut); T1=T1[side(T1,f1)]; us=np.unique(T1); re=np.full(len(A1['P']),-1); re[us]=np.arange(len(us)); B['T']=re[T1]; [B.__setitem__(q,A1[q][us].astype('f4')) for q in ('P','W','uv','N')]; B['ex']=dict(B['ex'],col=A1['col'][us]); print('剪完',len(BT),len(T1)); o=0; A=[[],[],[],[],[]]
for q in parts: [a_.append(x) for a_,x in zip(A,(q[0],q[1],q[2],q[3],q[4]+o))]; o+=len(q[0])
P,N,uv,Wt,T=map(np.concatenate,A); d['parts'].append(dict(name='hands',P=P.astype('f4'),N=N.astype('f4'),uv=uv.astype('f4'),W=Wt.astype('f4'),T=T,mat='hand',ex=dict(col=np.ones((len(P),4))))); d['jp']=jp
wt=np.array(d['extra']['wt']); r=np.median(np.concatenate(cw),0)*wt/np.median(np.concatenate(ch),0); print('膚色比',r.round(3)); d['extra']['skin']=[.597,.646,.610]; d['extra']['hand']='kid'; d['extra']['fat']=1.22; pickle.dump(d,open('b/kid_3.pkl','wb'))

# ---- 貼圖：磨掉筋和皺紋，留指甲；紅潤一點 ----
from scipy.ndimage import gaussian_filter as gf
hbL=np.asarray(Image.open('web/assets/boy_hb.webp').convert('RGB'),float)/255; nm_=gf((hn0[:,:,2]<.42).astype(float),3); nm_=np.clip(nm_*2.2,0,1)[:,:,None]; bl=np.stack([gf(hbL[:,:,c],15) for c in range(3)],2); fine=np.stack([gf(hbL[:,:,c],1.2) for c in range(3)],2); m0=np.median(bl.reshape(-1,3),0); C=bl*.86+fine*.14; C=m0+(C-m0)*.72; C=C*np.array([1.045,1.005,1.0]); C=C*(1-nm_)+(hbL*np.array([1.03,.97,.97]))*nm_
Image.fromarray((np.clip(C,0,1)*255+.5).astype('u1')).resize((512,512),Image.LANCZOS).save('web/assets/kid_hb.webp',quality=88)
Hn=hn0.copy(); xy=np.stack([gf(hn0[:,:,c],1.5) for c in (0,1)],2)-.5; Hn[:,:,:2]=.5+(xy*.22)*(1-nm_)+(hn0[:,:,:2]-.5)*nm_; Hn[:,:,2]=np.where(hn0[:,:,2]<.42,hn0[:,:,2],np.clip(gf(hn0[:,:,2],4),.50,.75)); Image.fromarray((np.clip(Hn,0,1)*255+.5).astype('u1')).resize((512,512),Image.LANCZOS).save('web/assets/kid_hn.webp',quality=90)

# ---- 手臂往手腕漸漸接到手的顏色 ----
im=np.asarray(Image.open('b/kid_wb_orig.webp').convert('RGB'),float)/255; Hh,Ww=im.shape[:2]; gain=np.ones((Hh,Ww,3)); RT=np.array([1.38,1.45,1.33]); BPn=np.asarray(B['P'],float); BUv=np.asarray(B['uv'],float); BWn=np.asarray(B['W']); TT=np.asarray(B['T'])
for s in 'RL':
    W_=jp[IX('hand'+s)]; E_=jp[IX('larm'+s)]; fd=nz(E_-W_); u=(BPn-W_)@fd; r=np.linalg.norm(BPn-W_-np.outer(u,fd),axis=1); ok=(BWn[:,[IX('larm'+s),IX('larmT'+s),IX('hand'+s)]].sum(1)>.5)&(u>-.02)&(u<.075)&(r<.05); T_=TT[ok[TT].all(1)]; print(s,'接色三角形',len(T_))
    for t in T_:
        q=np.c_[BUv[t,0]%1*Ww,BUv[t,1]%1*Hh]; 
        if np.ptp(q,0).max()>200: continue
        x0,y0=np.floor(q.min(0)).astype(int)-2; x1,y1=np.ceil(q.max(0)).astype(int)+3; X_,Y_=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1)); dn=(q[1,1]-q[2,1])*(q[0,0]-q[2,0])+(q[2,0]-q[1,0])*(q[0,1]-q[2,1])
        if abs(dn)<1e-6: continue
        a=((q[1,1]-q[2,1])*(X_+.5-q[2,0])+(q[2,0]-q[1,0])*(Y_+.5-q[2,1]))/dn; b_=((q[2,1]-q[0,1])*(X_+.5-q[2,0])+(q[0,0]-q[2,0])*(Y_+.5-q[2,1]))/dn; c_=1-a-b_; md=np.minimum(np.minimum(a,b_),c_); wd=max(np.ptp(q,0).min(),1); m_=(md>-1.6/wd)&(X_>=0)&(X_<Ww)&(Y_>=0)&(Y_<Hh); uu=a*u[t[0]]+b_*u[t[1]]+c_*u[t[2]]; k_=1-np.clip((uu-.010)/.050,0,1); k_=k_*k_*(3-2*k_); g_=1+(RT-1)*k_[...,None]; yy,xx=Y_[m_],X_[m_]; gain[yy,xx]=np.maximum(gain[yy,xx],g_[m_])
out=np.clip(((im**2.2)*gain)**(1/2.2),0,1); Image.fromarray((out*255+.5).astype('u1')).save('web/assets/kid_wb.webp',quality=90)
