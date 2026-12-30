"""量腿：python3 legw.py b/x.pkl → 每個高度左腿的寬x深（公分，含褲子綁腿）"""
import pickle,sys,numpy as np
for f in sys.argv[1:]:
    d=pickle.load(open(f,'rb')); N=d['names']; jp=np.array(d['jp']); J=lambda n:jp[N.index(n)]; print(f,[ (p['name'],len(p['P'])) for p in d['parts']], '髖',J('thighL').round(3),'膝',J('shinL').round(3),'踝',J('footL').round(3))
    X=[];nm=[]
    for p in d['parts']:
        P=np.asarray(p['P'],float); W=np.asarray(p['W']); lg=W[:,[N.index(k) for k in N if k.startswith(('thigh','shin','foot','toe')) and k.endswith('L')]].sum(1); k=lg>.5; X.append(P[k]); nm+= [p['name']]*k.sum()
    X=np.concatenate(X); 
    for y in np.arange(.05,.95,.05):
        k=np.abs(X[:,1]-y)<.012; q=X[k]
        if len(q)>4: print(f'  y{y:.2f} 寬{(q[:,0].max()-q[:,0].min())*100:5.1f} 深{(q[:,2].max()-q[:,2].min())*100:5.1f}  x {q[:,0].min():.3f}~{q[:,0].max():.3f}')
