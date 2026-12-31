"""腋下：法線抹平＋加暗（袖子跟衣身連著的地方，手一抬起來才不會一片一片亮亮的）。python3 armpit.py b/x.pkl"""
import pickle,numpy as np,sys
f=sys.argv[1]; d=pickle.load(open(f,'rb')); n=d['names']; jp=np.array(d['jp'],float)
for B in [x for x in d['parts'] if x['mat']=='wear']:
    P=np.asarray(B['P'],float); T=np.asarray(B['T']); _,ix,v=np.unique(np.round(P*1e5).astype(np.int64),axis=0,return_index=True,return_inverse=True); v=v.ravel(); Q=P[ix]; F=v[T]; fn=np.cross(Q[F[:,1]]-Q[F[:,0]],Q[F[:,2]]-Q[F[:,0]]); N=np.zeros_like(Q); [np.add.at(N,F[:,i],fn) for i in range(3)]; N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12
    e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); e=e[e[:,0]!=e[:,1]]; e=np.unique(np.sort(e,1),axis=0)
    w=np.zeros(len(Q))
    for s in 'LR':
        S,E=jp[n.index('uarm'+s)],jp[n.index('larm'+s)]; u=(E-S)/np.linalg.norm(E-S); sg=1 if s=='L' else -1; k=np.linalg.norm(E-S)
        # 腋下：肩膀下方、手臂內側跟身體之間
        c0=S+np.array([sg*.00,-.30*k,0]); c1=S+u*k*.80+np.array([-sg*.16*k,-.26*k,0]); t=np.clip(((Q-c0)@(c1-c0))/((c1-c0)@(c1-c0)),0,1); D=np.linalg.norm((Q-(c0+t[:,None]*(c1-c0)))*[1,1,.8],axis=1); w=np.maximum(w,np.clip(1.35-D/(.36*k),0,1))
    M=w>.02
    if not M.any(): continue
    em=e[M[e].any(1)]
    for _ in range(25):
        a=np.zeros_like(N); ct=np.zeros(len(N)); np.add.at(a,em[:,0],N[em[:,1]]); np.add.at(a,em[:,1],N[em[:,0]]); np.add.at(ct,em[:,0],1); np.add.at(ct,em[:,1],1); i=M&(ct>0); N[i]=N[i]*.4+.6*a[i]/ct[i][:,None]; N[i]/=np.linalg.norm(N[i],axis=1,keepdims=True)+1e-12
    wv=w[v][:,None]; O=np.asarray(B['N'],float); R=O*(1-wv)+N[v]*wv; R/=np.linalg.norm(R,axis=1,keepdims=True)+1e-12; B['N']=R.astype(np.asarray(B['N']).dtype); C=np.array(B['ex']['col'],float); C[:,3]=C[:,3]*(1-.50*w[v]); B['ex']['col']=C; print(f,B['name'],int(M.sum()))
pickle.dump(d,open(f,'wb'))
