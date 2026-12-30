import glb,numpy as np,pickle,sys
w=sys.argv[1]; Jm,acc,img=glb.load(f'mc/{w}_rig.glb'); pr=Jm['meshes'][0]['primitives'][0]; sk=Jm['skins'][0]; nm=[Jm['nodes'][j]['name'] for j in sk['joints']]; IB=acc(sk['inverseBindMatrices']).reshape(-1,4,4); mj={m:np.linalg.inv(IB[k].T)[:3,3] for k,m in enumerate(nm)}
P=acc(pr['attributes']['POSITION']).astype(float); H=P[:,1].max()-P[:,1].min(); print('Meshy 高',H,'y0',P[:,1].min())
d=pickle.load(open(f'b/{w}_3.pkl','rb')); N=d['names']; jp=np.array(d['jp']); Hm=1.802
for a,b in (('LeftArm','uarmL'),('LeftForeArm','larmL'),('LeftHand','handL'),('LeftUpLeg','thighL'),('LeftLeg','shinL'),('LeftFoot','footL'),('LeftToeBase','toeL'),('Hips','pelvis'),('Spine','spine1'),('Spine01','spine2'),('Spine02','spine3'),('neck','neck'),('Head','head')):
    print(f'{b:8s} Meshy',(mj[a]/H).round(3),' 遊戲',(jp[N.index(b)]/Hm).round(3))
for y in np.arange(.05,.55,.05):
    k=(np.abs(P[:,1]/H-y)<.006)&(P[:,0]>0)&(P[:,0]/H<.17); q=P[k]/H
    G=np.concatenate([np.asarray(p['P'],float) for p in d['parts'] if p['name']=='w_legs'])/Hm; g=G[(np.abs(G[:,1]-y)<.006)&(G[:,0]>0)]
    f=lambda q:f'寬{q[:,0].max()-q[:,0].min():.3f} 深{q[:,2].max()-q[:,2].min():.3f}' if len(q)>4 else '-'
    print(f'y{y:.2f}  Meshy {f(q)}   遊戲 {f(g)}')
