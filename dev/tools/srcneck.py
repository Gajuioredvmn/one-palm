"""把原模型脖子那一圈畫出來：python3 srcneck.py 名字 → r/sn_名字.png（上：原色；下：高度線每 2 公分）"""
import sys,io,numpy as np; from PIL import Image
sys.path.insert(0,'.'); import glb
def load(w):
    J,acc,img=glb.load(f'mc/{w}_rig.glb'); pr=J['meshes'][0]['primitives'][0]; at=pr['attributes']; P=acc(at['POSITION']).astype(float); U=acc(at['TEXCOORD_0']).astype(float); T=acc(pr['indices']).reshape(-1,3).astype(int); m=J['materials'][0]; tx=J['textures'][m['pbrMetallicRoughness']['baseColorTexture']['index']]['source']; return P,U,T,np.asarray(img(tx).convert('RGB'))
def splat(P,C,a,yc,S=420,H=.34):
    a=np.radians(a); x=P[:,0]*np.cos(a)-P[:,2]*np.sin(a); z=P[:,0]*np.sin(a)+P[:,2]*np.cos(a); u=((x/H+.5)*S).astype(int); v=((.5-(P[:,1]-yc)/H)*S).astype(int); k=(u>=0)&(u<S)&(v>=0)&(v<S); o=np.zeros((S,S,3),np.uint8); i=np.where(k)[0]; i=i[np.argsort(z[i])]; o[v[i],u[i]]=C[i]; return o
if __name__=='__main__':
    w=sys.argv[1]; P,U,T,tx=load(w); yc=float(sys.argv[2]) if len(sys.argv)>2 else 1.48; c=P[T].mean(1); k=np.abs(c[:,1]-yc)<.25; T=T[k]; r=np.random.default_rng(0); n=260; a=r.random((len(T),n,1)); b=r.random((len(T),n,1)); f=a+b>1; a=np.where(f,1-a,a); b=np.where(f,1-b,b)
    X=(P[T[:,None,0]]*(1-a-b)+P[T[:,None,1]]*a+P[T[:,None,2]]*b).reshape(-1,3); V=(U[T[:,None,0]]*(1-a-b)+U[T[:,None,1]]*a+U[T[:,None,2]]*b).reshape(-1,2); C=tx[(V[:,1]%1*tx.shape[0]).astype(int),(V[:,0]%1*tx.shape[1]).astype(int)]
    C2=C.copy(); g=np.abs((X[:,1]*50)%1-.5)<.06; C2[g]=[255,0,0]; g=np.abs(X[:,1]-1.5)<.0015; C2[g]=[0,255,0]
    L=[np.concatenate([splat(X,q,a,yc) for a in(0,-40,40,90,180)],1) for q in(C,C2)]; Image.fromarray(np.concatenate(L,0)).save(f'r/sn_{w}.png')
