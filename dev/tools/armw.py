"""袖子的權重抹平：手肘、腋下附近的布順順地過渡（不剪不補，寬袖子跟衣身連著的地方就像真的寬袖）。python3 armw.py WHO [次數] → 改 b/WHO_3.pkl（原檔 .bakw）"""
import pickle,numpy as np,sys,shutil,os
WHO=sys.argv[1]; IT=int(sys.argv[2]) if len(sys.argv)>2 else 14; f=f'b/{WHO}_{os.environ.get("N","3")}.pkl'; VEST=int(os.environ.get('VEST','0')); b=f+'.bakw'
if not os.path.exists(b): shutil.copy(f,b)
d=pickle.load(open(b,'rb')); B=[q for q in d['parts'] if q['mat']=='wear'][0]; P=np.asarray(B['P'],float); T=np.asarray(B['T']); W=np.asarray(B['W'],float); names=d['names']; IX=names.index; jp=np.array(d['jp'],float)
_,ix,v=np.unique(np.round(P*1e5).astype(np.int64),axis=0,return_index=True,return_inverse=True); v=v.ravel(); Q=P[ix]; w=W[ix].copy(); F=v[T]; n=len(Q)
e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); e=e[e[:,0]!=e[:,1]]; e=np.unique(np.sort(e,1),axis=0); el=1/(np.linalg.norm(Q[e[:,0]]-Q[e[:,1]],axis=1)+.002)
for s in 'LR':
    S,E,H=[jp[IX(k+s)] for k in('uarm','larm','hand')]; hh=w[:,[i for i,q in enumerate(names) if q=='hand'+s or q[0]=='f' and q[1].isdigit() and q.endswith(s)]].sum(1)
    t=np.clip(((Q-S)@(E-S))/((E-S)@(E-S)),0,1); a=np.linalg.norm(Q-(S+t[:,None]*(E-S)),axis=1); t2=np.clip(((Q-E)@(H-E))/((H-E)@(H-E)),0,1); c=np.linalg.norm(Q-(E+t2[:,None]*(H-E)),axis=1)
    LU=np.linalg.norm(E-S); m=(((a<LU*.62)&(t>.25)|(c<LU*.5)&(t2<.6))&(hh<.02) if not os.environ.get('PIT') else (a<LU*.62)&(a>LU*.10)&(t>.12)&(t<.62)&((Q-S)@np.array([0,-1.,0])>-.02)) if not VEST else (np.linalg.norm(Q-(S+[0,-.09,0]),axis=1)<.19); arm=w[:,[IX(k+s) for k in('uarm','uarmT','larm','larmT')]].sum(1); m&=(arm>.02) if not VEST else True
    k=m[e].any(1); em=e[k]; lw=el[k]
    for _ in range(IT):
        ac=np.zeros_like(w); ct=np.zeros(n); np.add.at(ac,em[:,0],w[em[:,1]]*lw[:,None]); np.add.at(ac,em[:,1],w[em[:,0]]*lw[:,None]); np.add.at(ct,em[:,0],lw); np.add.at(ct,em[:,1],lw); i=m&(ct>0); w[i]=w[i]*.4+.6*ac[i]/ct[i][:,None]
    print(WHO,s,'抹平',int(m.sum()))
B['W']=w[v].astype('f4'); pickle.dump(d,open(f,'wb'))
