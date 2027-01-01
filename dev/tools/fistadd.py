"""每個角色的手加上「握拳」的修正：python3 fistadd.py 誰…　寫回 web/assets/{誰}.json .bin _mesh.json（可以重複跑）"""
import sys,json,base64,numpy as np; from scipy.spatial import cKDTree
from fistlib import vn
MAP=dict(boy='hero',hero='hero',lai='f1',t1='f3',t2='foe',t3='f1',g1='f1',g2='foe',g3='f3',g4='foe',f1='f1',f2='f2',f3='f3',foe='foe')
def q2(R): 
    from scipy.spatial.transform import Rotation as Ro; return Ro.from_matrix(R).as_quat()
for who in sys.argv[1:]:
    M=json.load(open(f'web/assets/{who}.json')); B=bytearray(open(f'web/assets/{who}.bin','rb').read()); g=M['geo'].get('hand')
    if not g: print(who,'沒有手'); continue
    if 'fist' in M: B=B[:M['fist']['o']]; M.pop('fist'); [g.pop(k,0) for k in ('fd','fn')]
    rd=lambda a:np.frombuffer(bytes(B),dtype='<'+a[2] if a[2][-1]!='1' else a[2],count=a[1],offset=a[0]); dq=lambda q:rd(q['q']).reshape(-1,q['k'])*np.array(q['st'])+np.array(q['lo'])
    P=dq(g['pos']); UV=dq(g['uv']); bi=rd(g['bi']).reshape(-1,4); bw=rd(g['bw']).reshape(-1,4)/255.; nor=rd(g['nor']).reshape(-1,4)[:,:3]/127.; names=M['names']; side=np.array([1 if names[bi[i,bw[i].argmax()]][-1]=='R' else -1 for i in range(len(P))])
    best=None
    for h in dict.fromkeys([MAP.get(who,'hero'),'hero','f1']):
        F=np.load(f'b/fist_{h}.npz'); tr=cKDTree(F['uv']); d,i=tr.query(UV); 
        if best is None or d.mean()<best[0]-1e-5: best=(d.mean(),h,F,d,i)
    _,h,F,d,i=best; fd=np.zeros((len(P),3)); fn=np.zeros((len(P),3)); fist={}
    for s,sg in (('R',1),('L',-1)):
        m=side==sg; w_=m&np.isin(np.array([names[bi[a,bw[a].argmax()]] for a in range(len(P))]),['hand'+s]+[f'f{a}{b}{s}' for a in range(1,6) for b in range(1,4)]); a=F['P'][i[w_]]; b=P[w_]; ca,cb=a.mean(0),b.mean(0); U,S_,V=np.linalg.svd((a-ca).T@(b-cb)); R=V.T@U.T; 
        if np.linalg.det(R)*(1 if s=='R' else -1)<0: print('!!',who,s,'手性不對',np.linalg.det(R))
        sc=S_.sum()/((a-ca)**2).sum(); er=np.linalg.norm((a-ca)@R.T*sc+cb-b,axis=1)
        fd[m]=F['delta'][i[m]]@R.T*sc; n1=F['N1'][i[m]]@R.T; fn[m]=n1; nm=list(F['names']); fist[s]=[]
        for fa,f in enumerate(('thumb','index','middle','ring','little')):
            for bn in (('metacarpal','proximal','distal') if f=='thumb' else ('proximal','middle','distal')): fist[s].append([round(float(x),5) for x in q2(R@F['D'][nm.index(f'{f}_{bn}')]@R.T)])
        print(who,s,h,'貼圖座標差',d.max().round(5),'形狀差 公釐',(er.mean()*1000).round(2),(er.max()*1000).round(2),'大小',sc.round(3))
    while len(B)%4: B+=b'\0'
    o=len(B); st=float(np.abs(fd).max())/32767; a=np.c_[np.round(fd/st),side*32767].astype('<i2'); B+=a.tobytes(); g['fd']=[o,a.size,'i2']; o2=len(B); a=np.c_[np.round(fn*127),np.zeros(len(P))].astype('i1'); B+=a.tobytes(); g['fn']=[o2,a.size,'i1']; M['fist']=dict(o=o,st=st*32767,**fist)
    open(f'web/assets/{who}.bin','wb').write(B); json.dump(M,open(f'web/assets/{who}.json','w'),separators=(',',':')); json.dump({'b64':base64.b64encode(bytes(B)).decode()},open(f'web/assets/{who}_mesh.json','w'))
