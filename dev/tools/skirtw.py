"""長袍、裙子：兩腿的權重抹平，走路時下襬整片跟著擺，不會中間撕開。python3 skirtw.py WHO [次數]"""
import pickle,numpy as np,sys
WHO=sys.argv[1]; IT=int(sys.argv[2]) if len(sys.argv)>2 else 40; f=f'b/{WHO}_3.pkl'; d=pickle.load(open(f,'rb')); n=d['names']; jp=np.array(d['jp'],float); B=[x for x in d['parts'] if x['mat']=='wear'][0]
P=np.asarray(B['P'],float); T=np.asarray(B['T']); W=np.asarray(B['W'],float); _,ix,v=np.unique(np.round(P*1e5).astype(np.int64),axis=0,return_index=True,return_inverse=True); v=v.ravel(); Q=P[ix]; w=W[ix].copy(); F=v[T]
e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); e=e[e[:,0]!=e[:,1]]; e=np.unique(np.sort(e,1),axis=0); el=1/(np.linalg.norm(Q[e[:,0]]-Q[e[:,1]],axis=1)+.004)
L=[i for i,k in enumerate(n) if k[:5] in('thigh','shin','shinL','shinR') or k[:4]=='shin']; ft=[i for i,k in enumerate(n) if k[:4] in('foot','toeL','toeR')]; pe=jp[n.index('pelvis')][1]; an=jp[n.index('footL')][1]
m=(Q[:,1]<pe+.05)&(w[:,ft].sum(1)<.03)&(Q[:,1]>an+.02); k=m[e].any(1); em=e[k]; lw=el[k]
j0=np.abs(w[em[:,0]]-w[em[:,1]]).max(1)
for _ in range(IT):
    a=np.zeros_like(w); c=np.zeros(len(w)); np.add.at(a,em[:,0],w[em[:,1]]*lw[:,None]); np.add.at(a,em[:,1],w[em[:,0]]*lw[:,None]); np.add.at(c,em[:,0],lw); np.add.at(c,em[:,1],lw); i=m&(c>0); w[i]=w[i]*.4+.6*a[i]/c[i][:,None]
j1=np.abs(w[em[:,0]]-w[em[:,1]]).max(1); print(WHO,int(m.sum()),'點；相鄰權重跳 99%',np.percentile(j0,99).round(2),'→',np.percentile(j1,99).round(2)); B['W']=w[v].astype('f4'); pickle.dump(d,open(f,'wb'))
