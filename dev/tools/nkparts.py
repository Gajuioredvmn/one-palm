import sys,pickle,numpy as np; from PIL import Image; from srcneck import splat
w=sys.argv[1]; O=pickle.load(open(f'b/{w}_2.pkl','rb')); parts=O['parts'] if isinstance(O,dict) else O; print([ (p['name'],len(p['T'])) for p in parts])
C=dict(skin=[230,150,110],head=[200,120,90],w_top=[150,170,200],w_all=[150,170,200]); XS=[];CS=[]; r=np.random.default_rng(0)
for p in parts:
    if p['name'] not in C: continue
    P,T=np.asarray(p['P'],float),np.asarray(p['T']); k=np.abs(P[T][:,:,1].mean(1)-1.56)<.25; T=T[k]; N=np.asarray(p['N'],float); n=120; a=r.random((len(T),n,1)); b=r.random((len(T),n,1)); f=a+b>1; a=np.where(f,1-a,a); b=np.where(f,1-b,b)
    X=(P[T[:,None,0]]*(1-a-b)+P[T[:,None,1]]*a+P[T[:,None,2]]*b).reshape(-1,3); M=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]); M/=np.linalg.norm(M,axis=1,keepdims=True)+1e-9; sh=(.55+.45*np.clip(M@np.array([.3,.6,.74]),-1,1)); XS.append(X); CS.append((np.array(C[p['name']])[None]*np.repeat(sh,n)[:,None]).astype(np.uint8))
def pic(ix): X=np.concatenate([XS[i] for i in ix]); K=np.concatenate([CS[i] for i in ix]); return np.concatenate([splat(X,K,a,1.56,S=420,H=.5) for a in(0,-40,40,90,180)],1)
nm=[p['name'] for p in parts if p['name'] in C]; print(nm); Image.fromarray(np.concatenate([pic(range(len(nm))),pic([i for i,n in enumerate(nm) if n[0]=='w'])],0)).save(f'r/np_{w}.png')
