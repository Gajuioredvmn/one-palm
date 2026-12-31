"""真人動作 BVH → 遊戲軌道。用法見 moset.py"""
import numpy as np,re,json
CM='/home/claude/mocap/cmu/data/'
HJ=dict(zip(*(lambda m:(m['names'],m['jp']))(json.load(open('/home/claude/wx/web/assets/hero.json'))))); HJ={k:np.array(v) for k,v in HJ.items()}
D=np.pi/180
def rx(a): c,s=np.cos(a),np.sin(a); o,z=np.ones_like(a),np.zeros_like(a); return np.stack([o,z,z,z,c,-s,z,s,c],-1).reshape(a.shape+(3,3))
def ry(a): c,s=np.cos(a),np.sin(a); o,z=np.ones_like(a),np.zeros_like(a); return np.stack([c,z,s,z,o,z,-s,z,c],-1).reshape(a.shape+(3,3))
def rz(a): c,s=np.cos(a),np.sin(a); o,z=np.ones_like(a),np.zeros_like(a); return np.stack([c,-s,z,s,c,z,z,z,o],-1).reshape(a.shape+(3,3))
def dec(R):  # R=Ry Rx Rz → 度
    p=np.arcsin(np.clip(-R[...,1,2],-1,1)); y=np.arctan2(R[...,0,2],R[...,2,2]); r=np.arctan2(R[...,1,0],R[...,1,1]); return np.stack([y,p,r],-1)/D
def ypr(y,p,r): return ry(np.asarray(y)*D)@rx(np.asarray(p)*D)@rz(np.asarray(r)*D)
def bvh(name):
    s,_=name.split('_'); t=open(f'{CM}{int(s):03d}/{name}.bvh').read(); i=t.index('MOTION'); H,M=t[:i],t[i:]; nm,par,off,ch,st=[],[],[],[],[]
    for ln in H.split('\n'):
        w=ln.split()
        if not w: continue
        if w[0] in('ROOT','JOINT'): nm.append(w[1]); par.append(st[-1] if st else -1); cur=len(nm)-1; off.append(None); ch.append([])
        elif w[0]=='End': cur=None
        elif w[0]=='{': st.append(cur if cur is not None else -9)
        elif w[0]=='}': st.pop(); 
        elif w[0]=='OFFSET' and cur is not None and off[cur] is None: off[cur]=[float(x) for x in w[1:4]]
        elif w[0]=='CHANNELS' and cur is not None: ch[cur]=w[2:]
    X=np.array([[float(x) for x in l.split()] for l in M.split('\n')[3:] if l.strip()]); ft=float(M.split('\n')[2].split()[-1]); return nm,par,np.array(off),ch,X,1/ft
def fk(name):
    nm,par,off,ch,X,fps=bvh(name); k=0; n=len(X); G=[];P=[]
    for j,c in enumerate(ch):
        v=X[:,k:k+len(c)]; k+=len(c); p=v[:,:3] if len(c)==6 else np.tile(off[j],(n,1)); a=v[:,-3:]*D; R=rz(a[:,0])@ry(a[:,1])@rx(a[:,2])
        if par[j]<0: G.append(R); P.append(p.copy())
        else: g=G[par[j]]; G.append(g@R); P.append(P[par[j]]+(g@off[j]))
    ix={a:i for i,a in enumerate(nm)}; return ix,np.array(G),np.array(P),fps
def smooth(x,k):
    if k<=1: return x
    w=np.hanning(k+2)[1:-1]; w/=w.sum(); y=np.pad(x,((k//2,k-1-k//2),)+((0,0),)*(x.ndim-1),mode='edge'); return np.apply_along_axis(lambda v:np.convolve(v,w,'valid'),0,y)
CL=[0,0]   # 鎖骨的歸零（不同來源的 T 字姿勢肩膀位置不一樣）
class Clip: pass
def load(name,a=0,b=None,head=None,cal=(0,0,0),fps_=30,mir=False,sm=5):
    """a,b 秒；head：None＝用起點的面向；'path'＝用行進方向。cal：骨盆、胸、頭的前傾修正（度）"""
    ix,G,P,fps=fk(name); T0=P[:,0]; st=max(1,int(round(fps/fps_))); s=1+int(a*fps); e=len(P[0]) if b is None else int(b*fps); sl=slice(s,e,1); G=G[:,sl];P=P[:,sl]
    J=lambda k:P[ix[k]]; R=lambda k:G[ix[k]]
    leg=np.linalg.norm(T0[ix['LeftUpLeg']]-T0[ix['LeftLeg']])+np.linalg.norm(T0[ix['LeftLeg']]-T0[ix['LeftFoot']]); mleg=np.linalg.norm(HJ['thighL']-HJ['shinL'])+np.linalg.norm(HJ['shinL']-HJ['footL']); k=mleg/leg
    fz=R('Hips')[:,:,2]; hv=smooth(np.stack([fz[:,0],fz[:,2]],1),25)
    if head=='path': d=J('Hips')[-1]-J('Hips')[0]; yaw=np.arctan2(d[0],d[2])
    elif head is None: yaw=np.arctan2(hv[:max(1,int(.2*fps)),0].mean(),hv[:max(1,int(.2*fps)),1].mean())
    else: yaw=np.arctan2(hv[:,0].mean(),hv[:,1].mean()) if head=='mean' else head*D
    Q=ry(np.array(-yaw)); o=J('Hips')[0]*[1,0,1]; W=lambda p:((p-o)@Q.T)*k; gr=lambda k_:Q@R(k_)
    # 地面高度：腳趾、腳跟最低點
    fl=[]
    for s_ in('Left','Right'): fl+=[P[ix[s_+'Foot']][:,1]-T0[ix[s_+'Foot']][1]*0, ]
    g0=min(np.percentile(P[ix['LeftToeBase']][:,1],3),np.percentile(P[ix['RightToeBase']][:,1],3)); rt=T0[ix['LeftToeBase']][1]-T0[ix['LeftFoot']][1]; ankh=np.percentile(np.r_[P[ix['LeftFoot']][:,1],P[ix['RightFoot']][:,1]],4); 
    C=Clip(); n=len(J('Hips')); hip0=(T0[ix['LeftUpLeg']][1]-T0[ix['LeftFoot']][1]) ; pr=dec(gr('Hips')@rx(np.array(cal[0]*D))); hp=W((J('LeftUpLeg')+J('RightUpLeg'))/2); ank=(ankh)*k
    ah=HJ['footL'][1]; thy=HJ['thighL'][1]-HJ['pelvis'][1]; pelv=hp.copy(); pelv[:,1]+=ah-ank; Rp=ypr(pr[:,0],pr[:,1],pr[:,2]); pelv-=(Rp@np.array([0,thy,HJ['thighL'][2]-HJ['pelvis'][2]]))
    C.root=np.c_[pelv,np.unwrap(pr*D,axis=0)/D]
    ch=gr('Spine1')@rx(np.array(cal[1]*D)); C.spine=np.unwrap(dec(np.swapaxes(Rp,1,2)@ch)*D,axis=0)/D
    hd=gr('Head')@rx(np.array(cal[2]*D)); C.head=np.unwrap(dec(np.swapaxes(ch,1,2)@hd)*D,axis=0)/D
    cl=[]; H={}
    for s_,S in(('L','Left'),('R','Right')):
        sg=1 if s_=='L' else -1; sh=(J(S+'Arm')-J('Neck'))@Q.T*k; sh=np.einsum('nij,ni->nj',ch,sh); s0=(T0[ix[S+'Arm']]-T0[ix['Neck']])*k; up=np.arctan2(sh[:,1]-s0[1],abs(s0[0]))/D; fw=np.arctan2(sh[:,2]-s0[2],abs(s0[0]))/D; up=np.clip(up+CL[0],-8,30); fw=np.clip(fw+CL[1],-16,26); cl+=[up,fw]
        rc=ypr(-sg*fw,0*fw,sg*up); jC,jU=HJ['clav'+s_]-HJ['spine3'],HJ['uarm'+s_]-HJ['clav'+s_]; Sm=jC+rc@jU
        la=np.linalg.norm(T0[ix[S+'Arm']]-T0[ix[S+'ForeArm']])+np.linalg.norm(T0[ix[S+'ForeArm']]-T0[ix[S+'Hand']]); ma=np.linalg.norm(HJ['uarm'+s_]-HJ['larm'+s_])+np.linalg.norm(HJ['larm'+s_]-HJ['hand'+s_]); tc=lambda v:np.einsum('nij,ni->nj',ch,v@Q.T)
        w=tc(J(S+'Hand')-J(S+'Arm'))*(ma/la); el=tc(J(S+'ForeArm')-J(S+'Arm')); wd=w/np.linalg.norm(w,axis=1,keepdims=True); e=el-(el*wd).sum(1,keepdims=True)*wd; en=np.linalg.norm(e,axis=1,keepdims=True); e=e/np.maximum(en,1e-6); 
        e=smooth(e*np.clip(en/(.06*la),0,1)+np.array([sg*.25,-.1,-1])*(1-np.clip(en/(.06*la),0,1)),9)
        hR=np.swapaxes(ch,1,2)@gr(S+'Hand'); fa=tc(J(S+'Hand')-J(S+'ForeArm')); fa/=np.linalg.norm(fa,axis=1,keepdims=True); f=hR[:,:,0]*sg; f=f*.6+fa*.4; f/=np.linalg.norm(f,axis=1,keepdims=True); nn=-hR[:,:,1]; nn-=(nn*f).sum(1,keepdims=True)*f; nn/=np.linalg.norm(nn,axis=1,keepdims=True); H[s_]=np.c_[Sm+w,f,nn,e]
        # 腳
        A,Tt=W(J(S+'Foot')),W(J(S+'ToeBase')); v=Tt-A; v0=(T0[ix[S+'ToeBase']]-T0[ix[S+'Foot']]); sd=gr(S+'Foot')[:,:,0]; y0_=np.arctan2(v0[0],v0[2]); yw=np.unwrap(np.arctan2(-sd[:,2],sd[:,0]))/D+y0_/D; yw=yw-360*np.round(np.median(yw)/360); _y=yw*D; vf=v[:,0]*np.sin(_y)+v[:,2]*np.cos(_y); pit=np.unwrap(np.arctan2(-v[:,1],vf))/D-np.arctan2(-v0[1],np.hypot(v0[0],v0[2]))/D; pit=pit-360*np.round(np.median(pit)/360)
        A=A.copy(); A[:,1]+=ah-ank; ft=HJ['toe'+s_]-HJ['foot'+s_]; L=np.hypot(ft[0],ft[2]); y=yw*D; fwd=np.stack([np.sin(y),0*y,np.cos(y)],1); up_=np.array([0,1.,0]); pv=np.where((pit>0)[:,None],fwd*L-up_*(ah-.02),-fwd*.05-up_*(ah-.02)); p=pit*D; # 繞側軸轉
        side=np.stack([np.cos(y),0*y,-np.sin(y)],1); rot=pv*np.cos(p)[:,None]+np.cross(side,pv)*np.sin(p)[:,None]; B=A-pv+rot; 
        kn=J(S+'Leg')@Q.T*k; hpj=J(S+'UpLeg')@Q.T*k; an=J(S+'Foot')@Q.T*k; ln=an-hpj; ln/=np.linalg.norm(ln,axis=1,keepdims=True); kv=kn-hpj; kv-=(kv*ln).sum(1,keepdims=True)*ln; km=np.linalg.norm(kv,axis=1); ky=np.unwrap(np.arctan2(kv[:,0],kv[:,2]))/D; ky=((ky-yw+180)%360)-180; ky=np.clip(ky,-48,48)*np.clip(km/.05,0,1)
        H['ft'+s_]=np.c_[B[:,0],B[:,1]-ah,B[:,2],yw,pit,0*pit,ky]; H['toe'+s_]=Tt
    C.clav=np.stack(cl,1); C.hL,C.hR,C.ftL,C.ftR=H['L'],H['R'],H['ftL'],H['ftR']; C.name=name; C.fps=fps; C.k=k
    for q in('root','spine','head','clav','hL','hR','ftL','ftR'): setattr(C,q,smooth(getattr(C,q),sm))
    return C
KEYS=(('root',6),('spine',3),('head',3),('clav',4),('hL',12),('hR',12),('ftL',7),('ftR',7))
def arr(C): return np.concatenate([getattr(C,k) for k,_ in KEYS],1)
def put(C,A):
    o=0
    for k,n in KEYS: setattr(C,k,A[:,o:o+n]); o+=n
    return C
def resamp(A,t,fps): i=np.clip(t*fps,0,len(A)-1.001); a=i.astype(int); u=(i-a)[:,None]; return A[a]*(1-u)+A[np.minimum(a+1,len(A)-1)]*u
