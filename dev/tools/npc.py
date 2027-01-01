"""不打鬥的人（村民、小時候的主角、老人）：整個模型換到遊戲骨架上。WHO=he python3 npc.py"""
import os,pickle,json,sys; import numpy as np, glb, mh; from cc import vn; from PIL import Image; from scipy.sparse import coo_matrix; from scipy.spatial import cKDTree
WHO=os.environ['WHO']; SRC=os.environ.get('SRC',WHO); CF=dict(mey=dict(s=float(os.environ.get('S','.968'))),he=dict(s=.93),chief=dict(s=.94),man=dict(s=.97),woman=dict(s=.91),kid=dict(s=.70),master=dict(s=1.0))[WHO]
b=mh.build([('macrodetails/asian-male-young',1),('macrodetails/universal-male-young-averagemuscle-averageweight',1)],1.75); IX=mh.NAMES.index; BJ=b['jp']; N_=len(mh.NAMES)
Jm,acc,img=glb.load(f'mc/{SRC}_rig.glb'); pr=Jm['meshes'][0]['primitives'][0]; at=pr['attributes']; sk=Jm['skins'][0]; nm=[Jm['nodes'][j]['name'] for j in sk['joints']]; IB=acc(sk['inverseBindMatrices']).reshape(-1,4,4); mj={m:np.linalg.inv(IB[k].T)[:3,3] for k,m in enumerate(nm)}
P=acc(at['POSITION']).astype(float); UV=acc(at['TEXCOORD_0']).astype(float); T=acc(pr['indices']).reshape(-1,3).astype(int); ji=acc(at['JOINTS_0']).astype(int); jw=acc(at['WEIGHTS_0']).astype(float); MW=np.zeros((len(P),len(nm))); [np.add.at(MW,(np.arange(len(P)),ji[:,k]),jw[:,k]) for k in range(4)]; MW/=MW.sum(1,keepdims=True); M=nm.index
print(WHO,'高',np.ptp(P[:,1]).round(3),nm)
H=P[:,1].max(); K=mj['Hips'][1]/BJ[IX('pelvis')][1]; jp=np.zeros((N_,3))
def put(a,v): jp[IX(a)]=v
put('pelvis',mj['Hips']); put('spine1',mj['Spine02'] if mj['Spine02'][1]<mj['Spine'][1] else mj['Spine']); S=sorted([mj['Spine'],mj['Spine01'],mj['Spine02']],key=lambda v:v[1]); [put(f'spine{i+1}',S[i]) for i in range(3)]; put('neck',mj['neck']); put('head',mj['Head'])
nz=lambda v:v/np.linalg.norm(v)
def seg(a0,a1,b0,b1):
    d0,d1=a1-a0,b1-b0; L0,L1=np.linalg.norm(d0),np.linalg.norm(d1); u,v=d0/L0,d1/L1; x=np.cross(u,v); c=u@v; X=np.array([[0,-x[2],x[1]],[x[2],0,-x[0]],[-x[1],x[0],0]]); R=np.eye(3)+X+X@X/(1+c); return lambda p:(p-a0)@(R*L1/L0).T+b0
for s,Q in(('L','Left'),('R','Right')):
    put('clav'+s,mj[Q+'Shoulder']); put('uarm'+s,mj[Q+'Arm']); put('larm'+s,mj[Q+'ForeArm']); put('hand'+s,mj[Q+'Hand']); put('thigh'+s,mj[Q+'UpLeg']); put('shin'+s,mj[Q+'Leg']); put('foot'+s,mj[Q+'Foot']); 
    t=mj[Q+'ToeBase'].copy(); 
    if np.linalg.norm(t[[0,2]]-mj[Q+'Foot'][[0,2]])<.05: t=mj[Q+'Foot']+[0,-mj[Q+'Foot'][1]+.02,.12]
    put('toe'+s,t)
    for a,c0,c1 in(('uarmT','uarm','larm'),('larmT','larm','hand'),('thighT','thigh','shin')): 
        if a+s in mh.NAMES: f=seg(BJ[IX(c0+s)],BJ[IX(c1+s)],jp[IX(c0+s)],jp[IX(c1+s)]); put(a+s,f(BJ[IX(a+s)][None])[0])
    f=seg(BJ[IX('larm'+s)],BJ[IX('hand'+s)],jp[IX('larm'+s)],jp[IX('hand'+s)]); 
    for i,n in enumerate(mh.NAMES):
        if n[0]=='f' and n[1].isdigit() and n[-1]==s: k=.9; q=BJ[i]-BJ[IX('hand'+s)]; jp[i]=f((BJ[IX('hand'+s)]+q)[None])[0]
print('缺',[n for i,n in enumerate(mh.NAMES) if not jp[i].any()])
# 權重
W=np.zeros((len(P),N_)); add=lambda a,w:np.add.at(W,(slice(None),IX(a)),w)
sp=sorted(['Spine','Spine01','Spine02'],key=lambda k:mj[k][1]); W[:,IX('pelvis')]+=MW[:,M('Hips')]; 
for i in range(3): W[:,IX(f'spine{i+1}')]+=MW[:,M(sp[i])]
W[:,IX('neck')]+=MW[:,M('neck')]; W[:,IX('head')]+=MW[:,[M(k) for k in nm if k in('Head','head_end','headfront')]].sum(1)
BWt=b['W']; bv=b['V']; ss=lambda a,b_,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b_-a),0,1))
def par(P,a,e): d=e-a; return ((P-a)@d)/(d@d)
for s,Q in(('L','Left'),('R','Right')):
    W[:,IX('clav'+s)]+=MW[:,M(Q+'Shoulder')]
    for src,a0,a1,main,tw in((Q+'Arm','uarm','larm','uarm','uarmT'),(Q+'ForeArm','larm','hand','larm','larmT'),(Q+'UpLeg','thigh','shin','thigh','thighT')):
        w=MW[:,M(src)]; t=par(P,jp[IX(a0+s)],jp[IX(a1+s)]); k=ss(.10,.60,t) if tw!='larmT' else ss(.25,.85,t); W[:,IX(main+s)]+=w*(1-k); W[:,IX(tw+s)]+=w*k
    W[:,IX('hand'+s)]+=MW[:,M(Q+'Hand')]; W[:,IX('shin'+s)]+=MW[:,M(Q+'Leg')]; W[:,IX('foot'+s)]+=MW[:,M(Q+'Foot')]; W[:,IX('toe'+s)]+=MW[:,M(Q+'ToeBase')]
W/=W.sum(1,keepdims=True); N=acc(at['NORMAL']).astype(float) if 'NORMAL' in at else vn(P,T)
# 減面
from scipy.spatial import cKDTree
k=CF['s']; P*=k; jp*=k; NB=N_+1
mats=Jm['materials'][0]; txi=lambda q:Jm['textures'][q]['source']; pb=mats['pbrMetallicRoughness']; TB=img(txi(pb['baseColorTexture']['index'])).convert('RGB'); TN=img(txi(mats['normalTexture']['index'])).convert('RGB'); TR=img(txi(pb['metallicRoughnessTexture']['index'])).convert('RGB'); SZ=1024
TB.resize((SZ,SZ),Image.LANCZOS).save(f'web/assets/{WHO}_wb.webp',quality=88,method=6); n_=np.asarray(TN.resize((SZ,SZ),Image.LANCZOS),float); r_=np.asarray(TR.resize((SZ,SZ),Image.LANCZOS),float); Image.fromarray(np.stack([n_[...,0],n_[...,1],r_[...,1]],-1).astype('u1')).save(f'web/assets/{WHO}_wn.webp',quality=86,method=6)
pt=dict(name='w_all',P=P.astype('f4'),T=T,W=np.c_[W,np.zeros(len(P))].astype('f4'),uv=UV.astype('f4'),N=N.astype('f4'),mat='wear',ex=dict(col=np.ones((len(P),4))))
pickle.dump(dict(parts=[pt],jp=np.r_[jp,[[0,0,0]]],par=np.r_[b['par'],IX('handR')],names=mh.NAMES+['wpn'],tint=[200,160,130],sheets=[],extra=dict(npc=1,face=dict(k=1,y=1.6,z=0,f=[0]*44,lid='000000'),wt=CF.get('wt',[.85,.83,.8]),cap=[k,[.118,.096,.098,.068]]),hd=None),open(f'b/{WHO}_1.pkl','wb'))
