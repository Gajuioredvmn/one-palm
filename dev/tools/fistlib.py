import numpy as np, json, glb
from PIL import Image
def load(path='b/hand_hero.glb'):
    J,acc,img=glb.load(path); p=J['meshes'][0]['primitives'][0]; a=p['attributes']; nm=[J['nodes'][j]['name'] for j in J['skins'][0]['joints']]; ib=acc(J['skins'][0]['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1)
    return dict(P=acc(a['POSITION']).astype(float),N=acc(a['NORMAL']).astype(float),uv=acc(a['TEXCOORD_0']).astype(float),idx=acc(p['indices']).astype(int).reshape(-1,3),ji=acc(a['JOINTS_0']).astype(int),w=acc(a['WEIGHTS_0']).astype(float),d=[acc(t['POSITION']).astype(float) for t in p['targets']],nm=nm,ib=ib)
def pose(): 
    o=json.load(open('b/fistpose.json')); return {k:np.array(o[k]).reshape(-1,4,4).transpose(0,2,1) for k in ('open','fist','relax','point','reach')},o['bones'],o['parents']
def skin(G,M,P):
    w=G['w']/G['w'].sum(1,keepdims=True); A=(M[G['ji']]*w[...,None,None]).sum(1); return np.einsum('nij,nj->ni',A[:,:3,:3],P)+A[:,:3,3],A
def vn(P,T):
    n=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]); A=np.zeros_like(P); [np.add.at(A,T[:,k],n) for k in range(3)]; return A/np.maximum(np.linalg.norm(A,axis=1,keepdims=True),1e-12)
def render(P,T,view,S=260,col=(.85,.62,.48),c=None,sz=None):
    f=view/np.linalg.norm(view); up=np.array([0,1,0.]) if abs(f[1])<.9 else np.array([0,0,1.]); r=np.cross(up,f); r/=np.linalg.norm(r); u=np.cross(f,r); c=P.mean(0) if c is None else c; Q=P-c; X=np.c_[Q@r,Q@u,Q@f]; sz=sz or np.abs(X[:,:2]).max()*1.05; X[:,0]=(X[:,0]/sz*.5+.5)*S; X[:,1]=(.5-X[:,1]/sz*.5)*S; n=vn(P,T); l=np.array(r*.35+u*.6+f*.7); l/=np.linalg.norm(l); sh=np.clip(n@l,0,1)*.8+.2; zb=np.full((S,S),-1e9); im=np.full((S,S,3),.16)
    for t in T:
        a,b,c_=X[t]; x0,x1=int(max(0,np.floor(min(a[0],b[0],c_[0])))),int(min(S-1,np.ceil(max(a[0],b[0],c_[0])))); y0,y1=int(max(0,np.floor(min(a[1],b[1],c_[1])))),int(min(S-1,np.ceil(max(a[1],b[1],c_[1]))))
        dt=(b[0]-a[0])*(c_[1]-a[1])-(c_[0]-a[0])*(b[1]-a[1])
        if abs(dt)<1e-9 or x1<x0 or y1<y0: continue
        gx,gy=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5); w1=((gx-a[0])*(c_[1]-a[1])-(c_[0]-a[0])*(gy-a[1]))/dt; w2=((b[0]-a[0])*(gy-a[1])-(gx-a[0])*(b[1]-a[1]))/dt; w0=1-w1-w2; m=(w0>=-.01)&(w1>=-.01)&(w2>=-.01); z=w0*a[2]+w1*b[2]+w2*c_[2]; s=w0*sh[t[0]]+w1*sh[t[1]]+w2*sh[t[2]]; zb_=zb[y0:y1+1,x0:x1+1]; m&=z>zb_; zb_[m]=z[m]; im[y0:y1+1,x0:x1+1][m]=s[m][:,None]*np.array(col)
    return Image.fromarray((np.clip(im,0,1)**.8*255).astype('u1'))
