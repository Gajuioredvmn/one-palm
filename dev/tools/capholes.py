"""衣服腋下剪開的洞補平：python3 capholes.py b/t1_3.pkl → 就地改（原檔 .bakh）"""
import pickle,numpy as np,sys,os,shutil
f=sys.argv[1]; b=f+'.bakh'
if not os.path.exists(b): shutil.copy(f,b)
d=pickle.load(open(b,'rb')); n=d['names']; jp=np.array(d['jp'],float); B=[x for x in d['parts'] if x['mat']=='wear'][0]; P=np.asarray(B['P'],float); T=np.asarray(B['T']); W=np.asarray(B['W'],float); UV=np.asarray(B['uv'],float); N0=np.asarray(B['N'],float)
_,ix,v=np.unique(np.round(P*1e5).astype(np.int64),axis=0,return_index=True,return_inverse=True); v=v.ravel(); F=v[T]; F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]; Q=P[ix]
e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); key=e[:,0].astype(np.int64)*10**7+e[:,1]; rk=e[:,1].astype(np.int64)*10**7+e[:,0]; op=e[~np.isin(key,rk)]
nx={}; [nx.setdefault(int(a),[]).append(int(c)) for a,c in op]; loops=[]
while any(nx.values()):
    s0=next(k for k,x in nx.items() if x); L=[s0]; c=s0
    while nx.get(c):
        c=nx[c].pop()
        if c in L: i=L.index(c); loops.append(L[i:]); L=L[:i+1]
        else: L.append(c)
AP=[jp[n.index('uarm'+s)] for s in 'LR']; nP,nN,nU,nW,nT=[],[],[],[],[]; o=len(P); k=0
for L in loops:
    q=Q[L]; c=q.mean(0); dm=min(np.linalg.norm(c-a-np.array([0,-.12,0])) for a in AP); ext=np.ptp(q,axis=0).max()
    if len(L)<4 or dm>.20 or ext>.34 or c[1]>max(a[1] for a in AP)+.01: continue
    L=L[::-1]; q=Q[L]; m=len(L); nr=sum(np.cross(q[i]-c,q[(i+1)%m]-c) for i in range(m)); l=np.linalg.norm(nr)
    if l<1e-7: continue
    nr=nr/l; W_=W[ix][L]; uv=np.median(UV[ix][L],0); uv=UV[ix][L][np.argmin(np.linalg.norm(UV[ix][L]-uv,axis=1))]
    r1=[c+(x-c)*.5-nr*ext*.03 for x in q]; cc=c-nr*ext*.05; VN=N0[ix][L]
    nP+=[*q,*r1,cc]; nN+=[*(VN*.5+nr*.5),*([nr]*m),nr]; nU+=[uv]*(2*m+1); wc=W_.mean(0); nW+=[*W_,*[(w+wc)/2 for w in W_],wc]
    for i in range(m): j=(i+1)%m; nT+=[[o+i,o+j,o+m+j],[o+i,o+m+j,o+m+i],[o+m+i,o+m+j,o+2*m]]
    o+=2*m+1; k+=1; print('  洞',m,'邊 中心',c.round(2),'大小',round(ext,3))
print(f,'迴圈',len(loops),'補',k)
if k:
    A=lambda a,x:np.r_[np.asarray(a),np.asarray(x,dtype=np.asarray(a).dtype)]; nN=np.array(nN); nN/=np.linalg.norm(nN,axis=1,keepdims=True)+1e-9; M=len(nP); n0=len(P); ex=B['ex']
    B['P']=A(B['P'],nP); B['N']=A(B['N'],nN); B['uv']=A(B['uv'],nU); B['W']=A(B['W'],nW); B['T']=np.r_[T,np.array(nT)]
    for kk in list(ex):
        x=ex[kk]
        if hasattr(x,'__len__') and len(x)==n0: x=np.asarray(x); ex[kk]=np.r_[x,np.repeat((np.ones((1,)+x.shape[1:])*(.72 if kk=='col' else 0)).astype(x.dtype),M,0)]
    pickle.dump(d,open(f,'wb'))
