import pickle,numpy as np
d=pickle.load(open('b/kid_3.pkl','rb')); names=d['names']; IX=names.index; jp=np.array(d['jp'],float)
for q in d['parts']: print(q['name'],q['mat'],len(q['P']),len(q['T']))
B=[q for q in d['parts'] if q['mat']=='wear'][0]; H=[q for q in d['parts'] if q['name']=='hands'][0]
for s in 'RL':
    W=jp[IX('hand'+s)]; E=jp[IX('larm'+s)]; fd=(E-W)/np.linalg.norm(E-W); P=np.asarray(B['P'],float); T=np.asarray(B['T']); wt=np.asarray(B['W'])[:,[IX('larm'+s),IX('larmT'+s),IX('hand'+s)]].sum(1)
    e=np.sort(np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),1); u,c=np.unique(e,axis=0,return_counts=True); bd=np.unique(u[c==1]); 
    # 以位置合併再找邊
    key=np.round(P*20000).astype(int); _,inv=np.unique(key,axis=0,return_inverse=True); e=np.sort(inv[e],1); ue,c=np.unique(e,axis=0,return_counts=True); bm=np.unique(ue[c==1]); bv=np.where(np.isin(inv,bm))[0]
    m=bv[(np.linalg.norm(P[bv]-W,axis=1)<.16)&(wt[bv]>.5)]; uu=(P[m]-W)@fd; r=np.linalg.norm((P[m]-W)-np.outer(uu,fd),axis=1); print(s,'前臂長',np.linalg.norm(E-W).round(3),'邊界點',len(m)); print(np.c_[uu,r][np.argsort(uu)][:60:3].round(3).tolist()); print('最遠',uu.max().round(3))
    HP=H['P'][np.asarray(H['W'])[:,[IX('larm'+s),IX('larmT'+s),IX('hand'+s)]].sum(1)>.5]; hu=(HP-W)@fd; hu=hu[np.linalg.norm(HP-W,axis=1)<.2]; print('手 u',hu.min().round(3),hu.max().round(3))
