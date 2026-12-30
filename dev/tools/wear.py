"""會打鬥的角色：籃球專案的頭＋蓬鬆會飄的頭髮＋Blender 身體＋另外穿上去的衣服（布料從 Meshy 模型剝下來）
WHO=boy python3 wear.py   → b/{who}.pkl、web/assets/{who}_w*.webp、{who}_h.webp"""
import os,sys,pickle,json; from garment import *; from cc import *; import cc,glb
from hairkit import *; from mathutils.bvhtree import BVHTree; from PIL import Image; from scipy import ndimage as nd
WHO=os.environ.get('WHO','boy'); PM='macrodetails/'; UM=PM+'universal-male-young-'
AV=[(PM+'asian-male-young',1)]
CFG=dict(
 boy=dict(hd='j1',src='boy',s=.968,hs=1.075,armr=.80,thighr=1.07,shinr=1.07,torx=.97,keep=1,flare=(.012,1.04,.09,.15),capr=[.100,.102,None,None,.116,-.006,-.004],tuck=.0,body=[('macrodetails/asian-male-young',1),('macrodetails/universal-male-young-averagemuscle-averageweight',0.38),('macrodetails/universal-male-young-maxmuscle-averageweight',0.62),('macrodetails/proportions/male-young-averagemuscle-averageweight-idealproportions',0.13299999999999998),('macrodetails/proportions/male-young-maxmuscle-averageweight-idealproportions',0.217),('torso/torso-vshape-incr',0.22),('measure/measure-upperleg-height-incr',0.03),('measure/measure-lowerleg-height-incr',0.022),('measure/measure-waisttohip-dist-incr',0.292),('measure/measure-napetowaist-dist-incr',0.014),('measure/measure-neck-height-decr',0.046),('measure/measure-neck-circ-decr',0.744),('measure/measure-shoulder-dist-decr',0.445),('measure/measure-hips-circ-incr',0.121),('measure/measure-thigh-circ-incr',0.332),('measure/measure-knee-circ-incr',0.254),('measure/measure-calf-circ-incr',0.302),('measure/measure-ankle-circ-incr',0.595),('measure/measure-upperarm-length-incr',0.055),('measure/measure-lowerarm-length-decr',0.284)],
   belt=.985,hem=.735,cuff=(.16,.16),neck=1.50,hair='tail',hero=1,wrapR=1,rope=1,wt=[.50,.465,.395],skin=[.70,.585,.495],pal=dict(wrap=[[.115,.095,.070],[.20,.17,.13]],cord=[[.20,.150,.080],[.30,.235,.13]],sash=[[.035,.028,.024],[.07,.055,.045]])),
 lai=dict(hd='y7',src='lai',s=.945,body=AV+[(UM+'averagemuscle-averageweight',.35),(UM+'averagemuscle-maxweight',.65)],belt=.80,hem=None,cuff=(-1,-1),neck=1.50,hair='cloth',wrapR=0,rope=0,skin=[.80,.71,.63],wt=[.52,.505,.47],pal=dict(coat=[[.055,.075,.10],[.10,.13,.17]],sash=[[.05,.06,.08],[.09,.11,.13]])),
 t1=dict(wrapL=1,hd='y3',src='t1',s=.955,body=AV+[(UM+'averagemuscle-minweight',.75),(UM+'averagemuscle-averageweight',.25),(PM+'height/male-young-averagemuscle-averageweight-maxheight',.3)],armr=.86,thighr=1.07,shinr=1.07,keep=1,flare=(.012,1.04,.09,.15),capr=[.100,.102,None,None,.116,-.006,-.004],tuck=.0,belt=.975,hem=.725,cuff=(.18,.18),neck=1.52,hair='mess',wrapR=1,rope=1,wt=[.75,.72,.68],pal=dict(coat=[[.12,.018,.012],[.20,.035,.02]],sash=[[.03,.024,.02],[.06,.05,.04]],cord=[[.22,.16,.09],[.32,.24,.14]],wrap=[[.20,.18,.145],[.32,.29,.24]])),
 t2=dict(hd='n5',val=.47,src='t2',s=1.0,body=AV+[(UM+'averagemuscle-maxweight',.55),(UM+'maxmuscle-maxweight',.45)],belt=.86,hem=None,cuff=(-1,-1),neck=1.49,hair='bun',wrapR=0,rope=0,wt=[.8,.77,.72]),
 t3=dict(hd='n8',clean=(.34,.75,.20),src='t3',s=.985,body=AV+[(UM+'averagemuscle-averageweight',.8),(UM+'averagemuscle-minweight',.2),(PM+'height/male-young-averagemuscle-averageweight-maxheight',.4)],armr=.86,thighr=1.07,shinr=1.07,keep=1,flare=(.012,1.04,.09,.15),capr=[.100,.102,None,None,.116,-.006,-.004],tuck=.0,belt=.965,hem=.74,cuff=(.12,-.2),neck=1.55,hair='tail',tail=.34,wrapR=0,rope=0,wt=[.72,.70,.66],skin=[.72,.63,.55],pal=dict(sash=[[.03,.03,.035],[.06,.06,.07]])),
 # 路上的山賊：棍手（高瘦、短鬍、舊赭色長衫）、拳師（光頭鬍子、黑背心、兩手纏布）、飛石手（蒙面、灰綠）、摔跤的（又大又胖、靛藍背心）
 g1=dict(As='t3',hd='h8',clean=(.34,.75,.20),src='t3',s=1.035,body=AV+[(UM+'averagemuscle-averageweight',.6),(UM+'averagemuscle-minweight',.4),(PM+'height/male-young-averagemuscle-averageweight-maxheight',.6)],armr=.86,thighr=1.07,shinr=1.07,keep=1,flare=(.012,1.04,.09,.15),capr=[.100,.102,None,None,.116,-.006,-.004],tuck=.0,belt=.965,hem=.74,cuff=(.12,-.2),neck=1.55,hair='none',wrapR=1,rope=0,wt=[.82,.80,.76],dye=[('gray',[.060,.046,.036],.50),('teal',[.43,.255,.125],.40),('lo',[.105,.082,.060],.10)],pantc=1,pal=dict(sash=[[.12,.03,.018],[.20,.055,.03]],wrap=[[.10,.085,.065],[.18,.155,.12]])),
 g2=dict(As='lai',hd='h4',src='lai',s=.975,body=AV+[(UM+'averagemuscle-averageweight',.5),(UM+'maxmuscle-averageweight',.5)],belt=.80,hem=None,cuff=(-1,-1),neck=1.50,hair='mess',wrapR=1,wrapL=1,rope=0,wt=[.85,.82,.78],dye=[('blue',[.26,.048,.034],.22),('white',[.20,.185,.165],.80),('brown',[.055,.052,.056],.22)],pal=dict(coat=[[.10,.02,.015],[.16,.035,.025]],sash=[[.16,.12,.05],[.26,.20,.09]],wrap=[[.30,.27,.21],[.46,.42,.34]])),
 g3=dict(As='t1',wrapL=1,hd='j7',src='t1',s=.93,body=AV+[(UM+'averagemuscle-minweight',.85),(UM+'averagemuscle-averageweight',.15)],armr=.86,thighr=1.07,shinr=1.07,keep=1,flare=(.012,1.04,.09,.15),capr=[.100,.102,None,None,.116,-.006,-.004],tuck=.0,belt=.975,hem=.725,cuff=(.18,.18),neck=1.52,hair='cloth',mask=1,wrapR=1,rope=1,wt=[.85,.83,.78],dye=[('hi',[.205,.215,.135],.42),('lo',[.13,.10,.07],.10)],pal=dict(coat=[[.055,.060,.040],[.095,.10,.065]],sash=[[.03,.024,.02],[.06,.05,.04]],cord=[[.22,.16,.09],[.32,.24,.14]],wrap=[[.09,.08,.06],[.16,.145,.11]])),
 g4=dict(As='t2',hd='j8',val=.47,src='t2',s=1.02,body=AV+[(UM+'averagemuscle-maxweight',1.05)],belt=.86,hem=None,cuff=(-1,-1),neck=1.49,hair='bun',wrapR=1,wrapL=1,rope=0,wt=[.85,.83,.80],dye=[('brown',[.070,.105,.175],.33),('lo',[.13,.095,.060],.08)],pal=dict(sash=[[.20,.055,.02],[.32,.10,.04]],wrap=[[.16,.13,.10],[.26,.22,.17]]))
)[WHO]
AS=CFG.get('As',WHO)
ss=lambda a,b_,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b_-a),0,1))
LEGFIT=json.load(open('legfit.json')).get(WHO,[]) if not os.environ.get('NOFIT') else []; CFG['body']=CFG['body']+[(k_,w_) for k_,w_ in LEGFIT]   # 腿長、腿粗調回真人比例（legfit.py 算的）
b=mh.build(CFG['body'],1.86); jp=b['jp']; 
if CFG.get('legx'):   # 兩腿間距照 Meshy 那個人：髖、膝、踝往中間收，腿本身粗細不動
    _i=mh.NAMES.index; _h,_a=jp[_i('thighL')].copy(),jp[_i('footL')].copy(); _H=1.862; _d0,_d1=max(0,_h[0]-CFG['legx'][0]*_H),max(0,_a[0]-CFG['legx'][1]*_H)
    def _in(P):
        t=np.clip((_h[1]-P[:,1])/(_h[1]-_a[1]),0,1); d=(_d0+(_d1-_d0)*t)*np.clip((1.12-P[:,1])/(1.12-_h[1]),0,1); m=np.abs(P[:,0])<.34; P=P.copy(); P[:,0]-=np.sign(P[:,0])*d*np.clip(np.abs(P[:,0])/.07,0,1)*m; return P
    _k=[i for i,n in enumerate(mh.NAMES) if n[:-1] in('thigh','thighT','shin','foot','toe')]; b['V']=np.where((b['V'][:,1]<1.12)[:,None]&(np.asarray(b['W'])[:,[i for i,n in enumerate(mh.NAMES) if n[0]=='f' and n[1].isdigit() or n[:4] in('hand','larm')]].sum(1)<.3)[:,None],_in(b['V']),b['V']); jp[_k]=_in(jp[_k]); b['jp']=jp; print('腿收進來',round(_d0,3),round(_d1,3))
IX=mh.NAMES.index; J=lambda n:jp[IX(n)]; O=Out(); NB=len(mh.NAMES)+1; rng=np.random.default_rng(11)
def pad(W): return np.c_[W,np.zeros((len(W),NB-W.shape[1]))] if W.shape[1]<NB else W
_add=O.add; O.add=lambda n,P,T,W,uv,m,**k:_add(n,P,T,pad(np.asarray(W)),uv,m,**k)
def ramt(P,s): a,e=J('uarm'+s),J('larm'+s); d=e-a; return np.where(np.sign(P[:,0])==np.sign(a[0]),((P-a)@d)/(d@d),-9)
def foret(P,s): a,e=J('larm'+s),J('hand'+s); d=e-a; return np.where(np.sign(P[:,0])==np.sign(a[0]),((P-a)@d)/(d@d),-9)
# ================= 頭（籃球專案） =================
def rdhead2(n):
    D_='heads' if os.path.exists(f'heads/{n}') else 'heads2'; nn=n if D_=='heads' or os.path.exists(f'heads2/{n}') else 'pro_'+n; rd=lambda q,t,c:np.fromfile(f'/home/claude/wx/{D_}/{nn}/{q}.bin',t).reshape(-1,c); m=json.load(open(f'/home/claude/wx/{D_}/{nn}/meta.json')); P=rd('pos',np.int16,4)[:,:3]/14000; uv=rd('uv',np.uint16,2)/65535; Jn=rd('jnt',np.uint8,4); W=rd('wgt',np.uint8,4)/255; I=rd('i0',np.uint32,3).astype(int); s,c=[v for k,v in m['parts'].items() if k.startswith('Upper body')][0]; T=I[s:s+c]
    w=np.zeros((len(P),3))
    for i in range(4): w[:,0]+=W[:,i]*(Jn[:,i]==5); w[:,1]+=W[:,i]*(Jn[:,i]==4)
    w[:,2]=1-w[:,0]-w[:,1]; f=json.load(open('/home/claude/bb/source/src/faces.json'))[n]; f['f']=json.load(open('/home/claude/wx/facefix.json')).get(n,f['f']); f['lid']=json.load(open('/home/claude/wx/lids.json')).get(n,f['lid']); return dict(P=P,uv=uv,w=w,T=T,m=m,face=f,dir=f'{D_}/{nn}')
cc.rdhead=rdhead2; HS=CFG.get('hs',1.0); A,T,h,_=headto(CFG['hd'],b,HS,1.862,1.62,1.50); A['P'][:,2]+=.060-_; HP=A['P'].copy(); HT=T.copy(); tint=h['m']['tint']; print(WHO,'膚色',tint)
reset(); bvh=BVHTree.FromPolygons([tuple(p) for p in HP],[tuple(map(int,t)) for t in HT]); cl=lambda P,y0:y0+.25*np.clip(.02-P[:,2],0,.08)
A,T,f=cut(A,T,A['P'][:,1]-cl(A['P'],1.572)); T=T[side(T,f)]; A,T=pick(A,T); P=A['P']; tb=ss(1.660,1.618,P[:,1])*ss(.125,.095,P[:,2]); W=np.zeros((len(P),NB)); W[:,IX('head')]=A['w'][:,0]; W[:,IX('neck')]=A['w'][:,1]; W[:,IX('spine3')]=A['w'][:,2]; W/=W.sum(1,keepdims=True); O.add('head',P,T,W,A['uv'],'face',col=np.c_[tb,tb*0,tb*0+1,tb*0+1])
# ================= 身體（Blender）：脖子、胸口、手臂的皮膚 =================
P,F,W,_=sub(b,'body',lambda V:((V[:,1]>1.15)|(np.abs(V[:,0])>.31)|((V[:,1]>.98)&(np.abs(V[:,0])<.2)&(AS in('t1','t2'))))&((V[:,1]>.80)&(V[:,1]<1.67)&(np.maximum(foret(V,'L'),foret(V,'R'))<1.03))&((np.maximum(ramt(V,'L'),ramt(V,'R'))>-.6)|((V[:,2]>-.02)&(V[:,1]>1.18))|(V[:,1]>1.5)) if AS not in('t1','t2') else ((V[:,1]>1.15)|(np.abs(V[:,0])>.31)|((V[:,1]>.98)&(np.abs(V[:,0])<.2)))&((V[:,1]>.98)|(np.maximum(ramt(V,'L'),ramt(V,'R'))>.3))&(V[:,1]<1.67)&(np.maximum(foret(V,'L'),foret(V,'R'))<1.03))
def hug(P,k0,k1):
    w=ss(k0,k1,P[:,1])*(np.abs(P[:,0])<.16)
    for i in np.where(w>0)[0]: q=bvh.find_nearest(V(P[i])); P[i]+=(np.array(q[0])-P[i])*w[i]
    return P
P=hug(P,1.520,1.565); o=obj('nk',P,F,W); mod(o,'SUBSURF',levels=1,render_levels=1); P,F,W=read(o); T=tri(F); P=hug(P,1.535,1.572); f=np.where(np.abs(P[:,0])<.16,P[:,1]-cl(P,1.584),-1); A,T,f=cut(dict(P=P,W=W),T,f); T=T[~side(T,f)]; A,T=pick(A,T)
def cav(P,F,k=14): S_=smooth(P,F,k,.6); n=vn(P,np.array(F)); return ((S_-P)*n).sum(1)
c=cav(A['P'],T.tolist()); ao=np.clip(1-c*90,.55,1.12)/1.12; SK=(A,T,ao)
P,F,W,_=sub(b,'body',lambda V:np.maximum(foret(V,'L'),foret(V,'R'))>.85); O.add('hands',P,tri(F),W,P[:,:2],'skin',col=np.tile([1.,.5,1,1],(len(P),1)))
# ================= 衣服：從 Meshy 模型剝下來，順著骨頭搬到這副身體上 =================
Jm,acc,img=glb.load(f'mc/{CFG["src"]}_rig.glb'); pr=Jm['meshes'][0]['primitives'][0]; at=pr['attributes']; sk=Jm['skins'][0]; nm=[Jm['nodes'][j]['name'] for j in sk['joints']]; IB=acc(sk['inverseBindMatrices']).reshape(-1,4,4); mj={m:np.linalg.inv(IB[k].T)[:3,3] for k,m in enumerate(nm)}
P0=acc(at['POSITION']).astype(float); U0=acc(at['TEXCOORD_0']).astype(float); T0=acc(pr['indices']).reshape(-1,3).astype(int); ji=acc(at['JOINTS_0']).astype(int); jw=acc(at['WEIGHTS_0']).astype(float); MW=np.zeros((len(P0),len(nm))); [np.add.at(MW,(np.arange(len(P0)),ji[:,k]),jw[:,k]) for k in range(4)]; MW/=MW.sum(1,keepdims=True); M_=nm.index
mats=Jm['materials'][0]; txi=lambda k:Jm['textures'][k]['source']; TB=img(txi(mats['pbrMetallicRoughness']['baseColorTexture']['index'])).convert('RGB'); TN=img(txi(mats['normalTexture']['index'])).convert('RGB'); TR=img(txi(mats['pbrMetallicRoughness']['metallicRoughnessTexture']['index'])).convert('RGB'); tb_=np.asarray(TB,float)/255
samp=lambda uv,im=tb_: im[np.clip((uv[:,1]%1)*im.shape[0],0,im.shape[0]-1).astype(int),np.clip((uv[:,0]%1)*im.shape[1],0,im.shape[1]-1).astype(int)]
nz=lambda v:v/np.linalg.norm(v)
def dye(a):
    if not CFG.get('dye'): return a
    a=np.asarray(a,float)[...,:3]; mx,mn=a.max(2),a.min(2); sat=(mx-mn)/np.maximum(mx,.01); hu=np.degrees(np.arctan2(np.sqrt(3)*(a[...,1]-a[...,2]),2*a[...,0]-a[...,1]-a[...,2]))%360; sk=((hu<30)|(hu>345))&(sat>.20)&(mx>.52); out=a.copy()
    for k,col,ref in CFG['dye']:
        m={'hi':(mx>.17)&(sat<.38),'teal':(mx>.14)&(hu>120)&(hu<250)&(sat>.055),'gray':(mx>.17)&(sat<=.10),'lo':(mx<=.19)&(sat<.6),'blue':(hu>185)&(hu<260)&(sat>.22)&(mx<.6),'white':(mx>.42)&(sat<.26),'brown':(hu>8)&(hu<60)&(sat>.18)&(mx<.50)}[k]&~sk
        m=nd.gaussian_filter(m.astype(float),1.0)[...,None]; t=np.clip(mx/ref,0,1.9)[...,None]; g=np.array(col)**(1/2.2); out=out*(1-m)+np.clip(g*t**.85,0,1)*m
    return out
def seg(a0,a1,b0,b1,rs):   # 一段骨頭 → 我的那一段：轉向、拉長、粗細
    d0,d1=a1-a0,b1-b0; L0,L1=np.linalg.norm(d0),np.linalg.norm(d1); u,v=d0/L0,d1/L1; x=np.cross(u,v); c=u@v; K_=np.array([[0,-x[2],x[1]],[x[2],0,-x[0]],[-x[1],x[0],0]]); R=np.eye(3)+K_+K_@K_/(1+c); S=rs*np.eye(3)+(L1/L0-rs)*np.outer(u,u); return lambda P:(P-a0)@(R@S).T+b0
if CFG.get('keep'):   # 腳掌方向照 Meshy（原本拿大拇趾當方向，腳會被轉成內八、腳跟往外甩）
    for s_,S_ in(('L','Left'),('R','Right')): _v=mj[S_+'ToeBase']-mj[S_+'Foot']; jp[IX('toe'+s_)][0]=J('foot'+s_)[0]+(J('toe'+s_)-J('foot'+s_))[2]*_v[0]/_v[2]
ky=(J('uarmL')[1]-J('thighL')[1])/(mj['LeftArm'][1]-mj['LeftUpLeg'][1]); G=1.86/1.75
bodyV=b['V'][np.unique(np.concatenate([f for f,g in zip(b['F'],b['G']) if g=='body']))]; ring=lambda X,y,xm:X[(np.abs(X[:,1]-y)<.015)&(np.abs(X[:,0])<xm)]
def tors(P):
    y=J('thighL')[1]+(P[:,1]-mj['LeftUpLeg'][1])*ky; y=np.where(P[:,1]>mj['LeftArm'][1],J('uarmL')[1]+(P[:,1]-mj['LeftArm'][1])*ky*.90,y); return np.c_[P[:,0]*G*1.02*CFG.get('torx',1.),y,P[:,2]*G*1.02+ZO]
zc_=lambda X:(X[:,2].max()+X[:,2].min())/2; m0=(MW[:,[M_(k) for k in('Hips','Spine','Spine01','Spine02')]].sum(1)>.8); ZO=0.; ZO=np.mean([zc_(ring(bodyV,y1,.13))-zc_(ring(np.c_[P0[m0][:,0],P0[m0][:,1],P0[m0][:,2]*G*1.02],y0,.12)) for y0,y1 in((1.10,1.10*G*.985),(1.20,1.20*G*.985))]); print('前後對位',round(float(ZO),3),'軀幹',round(float(ky),3))
X=np.zeros_like(P0); done=np.zeros(len(P0)); tk=[M_(k) for k in('Hips','Spine','Spine01','Spine02','neck','Head','LeftShoulder','RightShoulder','head_end','headfront')]; X+=tors(P0)*MW[:,tk].sum(1)[:,None]
for s,S in(('L','Left'),('R','Right')):
    a,e,w=mj[S+'Arm'],mj[S+'ForeArm'],mj[S+'Hand']; A1=tors(a[None])[0]*.35+J('uarm'+s)*.65; X+=seg(a,e,A1,J('larm'+s),G*CFG.get('armr',1.02))(P0)*MW[:,M_(S+'Arm')][:,None]; X+=seg(e,w,J('larm'+s),J('hand'+s),G*CFG.get('armr',1.02))(P0)*(MW[:,M_(S+'ForeArm')]+MW[:,M_(S+'Hand')])[:,None]
    a,k,f_=mj[S+'UpLeg'],mj[S+'Leg'],mj[S+'Foot']; yf=f_[1]*G; t_=(J('shin'+s)[1]-yf)/(J('shin'+s)[1]-J('foot'+s)[1]); F1=J('shin'+s)+(J('foot'+s)-J('shin'+s))*t_
    A2=J('thigh'+s).copy(); X+=seg(a,k,A2,J('shin'+s),G*CFG.get('thighr',1.02))(P0)*MW[:,M_(S+'UpLeg')][:,None]; X+=seg(k,f_,J('shin'+s),F1,G*CFG.get('shinr',1.))(P0)*MW[:,M_(S+'Leg')][:,None]
    fo=P0[(MW[:,M_(S+'Foot')]+MW[:,M_(S+'ToeBase')])>.6]; cz=(fo[:,2].max()+fo[:,2].min())/2; cx=np.median(fo[:,0]); fb=bodyV[(bodyV[:,1]<.06)&(np.sign(bodyV[:,0])==np.sign(J('foot'+s)[0]))]; fz=(fb[:,2].max()+fb[:,2].min())/2; fx=np.median(fb[:,0]); fx=J('foot'+s)[0]+(cx-mj[S+'Foot'][0])*G if CFG.get('keep') else fx; an=np.arctan2(*(J('toe'+s)-J('foot'+s))[[0,2]]); an0=np.arctan2(*(mj[S+'ToeBase']-mj[S+'Foot'])[[0,2]]); d=an-an0; q=P0-[cx,0,cz]; X+=(np.c_[q[:,0]*np.cos(d)+q[:,2]*np.sin(d),q[:,1],-q[:,0]*np.sin(d)+q[:,2]*np.cos(d)]*G+[fx,0,fz])*(MW[:,M_(S+'Foot')]+MW[:,M_(S+'ToeBase')])[:,None]
# 往外推：衣服不能陷進身體
Bf=[f for f,g in zip(b['F'],b['G']) if g=='body']; bb=BVHTree.FromPolygons([tuple(p) for p in b['V']],[tuple(f) for f in Bf]); wa={s:MW[:,[M_(S+k) for k in('Arm','ForeArm','Hand')]].sum(1) for s,S in(('L','Left'),('R','Right'))}; wl={s:MW[:,[M_(S+k) for k in('UpLeg','Leg','Foot','ToeBase')]].sum(1) for s,S in(('L','Left'),('R','Right'))}
foot=MW[:,[M_(S+k) for S in('Left','Right') for k in('Foot','ToeBase')]].sum(1)
KEEP=CFG.get('keep',0); LEGW=wl['L']+wl['R']
def push(X,gap):
    Y=X.copy(); mv=np.zeros(len(X))
    for i in range(len(X)):
        if foot[i]>.5 or (KEEP and LEGW[i]>.5): continue   # 褲子照 Meshy 原本的形狀，不被底下的身體撐開
        q=bb.find_nearest(V(X[i]),.12)
        if q[0] is None: continue
        d=(X[i]-np.array(q[0]))@np.array(q[1]);
        if d<gap[i]: mv[i]=gap[i]-d; Y[i]=X[i]+np.array(q[1])*mv[i]
    return Y,mv
_,wd=np.unique(np.round(P0,5),axis=0,return_inverse=True); wd=wd.ravel(); nW=wd.max()+1; Tw=wd[T0]; Tw=Tw[(Tw[:,0]!=Tw[:,1])&(Tw[:,1]!=Tw[:,2])&(Tw[:,0]!=Tw[:,2])]
from scipy.sparse import coo_matrix
E=np.r_[Tw[:,[0,1]],Tw[:,[1,2]],Tw[:,[2,0]]]; AD=coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(nW,nW)).tocsr(); AD.data[:]=1; dg=np.maximum(np.asarray(AD.sum(1)).ravel(),1)
def wmean(v): r=np.zeros((nW,)+v.shape[1:]); np.add.at(r,wd,v); c=np.bincount(wd,minlength=nW); return r/c.reshape((-1,)+(1,)*(v.ndim-1))
def lap(v,n,w=.5):
    for _ in range(n): v=v+(AD@v/dg.reshape((-1,)+(1,)*(v.ndim-1))-v)*w
    return v
gap=np.full(len(P0),.0055);
for it in range(3):
    Y,mv=push(X,gap); D_=lap(wmean(Y-X),6)[wd]; X=X+D_; print('  推出去',(mv>0).sum(),(mv.max()*1000).round(1),'mm')
X,_=push(X,gap*.6)
# 脖子根、肩膀上緣：真正看得到的皮膚（頸圈＋頭模型的脖子）比底模高，領子再往外讓，才不會從布裡鼓出來
hp_=[p for p in O.parts if p['name']=='head'][0]; sA,sT,_a=SK; kh=(np.asarray(hp_['P'])[hp_['T']][:,:,1].max(1)<1.66); bs_=BVHTree.FromPolygons([tuple(p) for p in np.r_[sA['P'],hp_['P']]],[tuple(map(int,t)) for t in np.r_[sT,np.asarray(hp_['T'])[kh]+len(sA['P'])]]); nz_=np.where((X[:,1]>1.36)&(X[:,1]<1.64)&(np.abs(X[:,0])<.26))[0]
for it in range(5):
    Y=X.copy(); n_=0; mx_=0
    for i in nz_:
        q_=bs_.find_nearest(V(X[i]),.05)
        if q_[0] is None: continue
        d_=(X[i]-np.array(q_[0]))@np.array(q_[1])
        if d_<.008: Y[i]=X[i]+np.array(q_[1])*(.008-d_)*(.7 if it<4 else 1.); n_+=1; mx_=max(mx_,.008-d_)
    X=X+(lap(wmean(Y-X),4)[wd]*1.0 if it<4 else (Y-X)); print('  領口往外',n_,round(mx_*1000,1),'mm')
# 權重：從身體搬過來，手臂歸手臂、左腿歸左腿
BW_=b['W']; ub=np.unique(np.concatenate(Bf)); BP,BWv=b['V'][ub],BW_[ub]; grp=lambda pre,s:BWv[:,[i for i,n in enumerate(mh.NAMES) if n[-1]==s and n[:-1] in pre]].sum(1); ARM=('uarm','uarmT','larm','larmT'); LEG=('thigh','thighT','shin','foot','toe'); aL,aR,lL,lR=grp(ARM,'L'),grp(ARM,'R'),grp(LEG,'L'),grp(LEG,'R'); hnd=BWv[:,[i for i,n in enumerate(mh.NAMES) if n[:4]=='hand' or n[0]=='f' and n[1].isdigit()]].sum(1)
def trans(sel,Q,k=6): t=cKDTree(BP[sel]); d,i=t.query(Q,k); w=1/(d+.004)**2; w/=w.sum(1,keepdims=True); return (BWv[sel][i]*w[...,None]).sum(1)
W=np.zeros((len(P0),BWv.shape[1])); wt=1-wa['L']-wa['R']-wl['L']-wl['R']; W+=trans((aL+aR+hnd<.45)&(BP[:,1]>.86)&(BP[:,1]<1.66),X)*np.clip(wt,0,1)[:,None]
for s,ag,lg in(('L',aL,lL),('R',aR,lR)): W+=trans((ag>.5)&(hnd<.5),X)*wa[s][:,None]; W+=trans((lg>.45),X)*wl[s][:,None]
W=lap(wmean(W),10,.55)[wd]; W/=W.sum(1,keepdims=True)
VEST_=min(CFG['cuff'])<0 and not CFG.get('keep')
if CFG.get('keep') or VEST_:   # 腋下到腰的衣身跟著身體，不跟著手臂（不然手一抬，兩側就鼓成布袋）
    ai_=[i for i,n in enumerate(mh.NAMES) if n[:4] in('uarm','larm')]; a_=W[:,ai_].sum(1); lo_=np.clip((J('uarmL')[1]-.055-X[:,1])/.07,0,1); a2_=a_*(1-lo_)+(ss(.93,1.0,a_) if VEST_ else ss(.62,.93,a_))*lo_; WT_=trans((aL+aR+hnd<.12)&(BP[:,1]>.86)&(BP[:,1]<1.66),X); WT_[:,ai_]=0; WT_/=WT_.sum(1,keepdims=True)+1e-9; W2_=W.copy(); W2_[:,ai_]*=(a2_/np.maximum(a_,1e-6))[:,None]; W2_+=WT_*(a_-a2_)[:,None]; W=lap(wmean(W2_),3,.5)[wd]; W/=W.sum(1,keepdims=True); print('衣身不跟手',int(((a_-a2_)>.1).sum()))
# ---- 裁 ----
fo_t=np.where(P0[:,0]>0,((P0-mj['LeftForeArm'])@(mj['LeftHand']-mj['LeftForeArm']))/((mj['LeftHand']-mj['LeftForeArm'])@(mj['LeftHand']-mj['LeftForeArm'])),((P0-mj['RightForeArm'])@(mj['RightHand']-mj['RightForeArm']))/((mj['RightHand']-mj['RightForeArm'])@(mj['RightHand']-mj['RightForeArm']))); armw=wa['L']+wa['R']; fo_t=np.where(armw>.35,fo_t,-3); cu=np.where(P0[:,0]>0,CFG['cuff'][0],CFG['cuff'][1])
up_t=np.where(P0[:,0]>0,((P0-mj['LeftArm'])@(mj['LeftForeArm']-mj['LeftArm']))/((mj['LeftForeArm']-mj['LeftArm'])@(mj['LeftForeArm']-mj['LeftArm'])),((P0-mj['RightArm'])@(mj['RightForeArm']-mj['RightArm']))/((mj['RightForeArm']-mj['RightArm'])@(mj['RightForeArm']-mj['RightArm']))); bare=np.where(P0[:,0]>0,CFG['cuff'][0]<0,CFG['cuff'][1]<0)
C0=dict(P=X,W=W,uv=U0,q=P0,aw=armw,ut=up_t,fc=np.where(bare,-9.,fo_t-cu)); T1=T0
if any(c>=0 for c in CFG['cuff']): C0,T1,f=cut(C0,T1,C0['fc']); T1=T1[~side(T1,f)]
def colr(uv,T): c=samp(uv[T].mean(1)); mx,mn=c.max(1),c.min(1); return c,(mx-mn)/np.maximum(mx,1e-3),mx
armw_,up_=C0['aw'],C0['ut']; cR,sat,val=colr(C0['uv'],T1); hue=np.degrees(np.arctan2(np.sqrt(3)*(cR[:,1]-cR[:,2]),2*cR[:,0]-cR[:,1]-cR[:,2]))%360; q=C0['q'][T1].mean(1)
skin=(hue>8)&(hue<32)&(sat>CFG.get('sat',.27))&(val>CFG.get('val',.34))
hz=(q[:,1]>1.18)&(np.abs(q[:,0])<.11) if AS not in('t1','t2') else (q[:,1]>.93)&(np.abs(q[:,0])<.19)&(q[:,2]>-.02)
head=(q[:,1]>CFG['neck'])|((q[:,1]>1.40)&(np.abs(q[:,0])<.105)&skin); drop=head|(hz&skin)
if CFG['rope']: drop|=(q[:,1]>.36)&(q[:,1]<(CFG['hem'] or 0)+.02)&(hue>24)&(hue<66)&(sat>.30)&(val>.30)
if AS in('t1','t2'):   # 前面脖子那一段原模型是鬍子、鬍渣（不是布）；敞開的胸口旁邊亮的都是原模型的皮膚
    beard=(np.abs(q[:,0])<.10)&(q[:,1]>1.405)&(q[:,2]>.030); lite=hz&(val>.52)&(hue<50); print('鬍子',beard.sum(),'胸口亮邊',(lite&~skin).sum()); head|=beard; drop|=beard|lite
else: lite=None
if any(c<0 for c in CFG['cuff']): ab=np.where(q[:,0]>0,CFG['cuff'][0]<0,CFG['cuff'][1]<0); aw_=(np.abs(q[:,0])>.17)&(q[:,1]>.70); aT=armw_[T1].mean(1); uT=up_[T1].mean(1); drop|=ab&(aT>.5)&(skin|(uT>.42)); hdn=(np.abs(q[:,0])>.22)&(q[:,1]>.62)&ab&(aT>.2); drop|=hdn
# 小碎片補回去／清掉：看鄰居多數
ek={};
key=wd_=None
_,g1=np.unique(np.round(C0['P'],5),axis=0,return_inverse=True); g1=g1.ravel(); TT=g1[T1]; from collections import defaultdict
ed=defaultdict(list)
for t,tr in enumerate(TT):
    for a,b_ in((0,1),(1,2),(2,0)): ed[(min(tr[a],tr[b_]),max(tr[a],tr[b_]))].append(t)
nb=[[] for _ in T1]
for v in ed.values():
    if len(v)==2: nb[v[0]].append(v[1]); nb[v[1]].append(v[0])
NBR=np.array([(n+[i]*3)[:3] for i,n in enumerate(nb)]); d_=drop.astype(float); pin=head|(hz&skin&(sat>.33) if AS=='boy' else lite if lite is not None else np.zeros(len(T1),bool))
for _ in range(14): d_=np.where(pin,1.,d_*.4+d_[NBR].mean(1)*.6)
drop=d_>.5
def comps(sel):   # 連通塊
    lab=np.full(len(T1),-1); k=0
    for i in np.where(sel)[0]:
        if lab[i]>=0: continue
        st=[i]; lab[i]=k
        while st:
            x=st.pop()
            for y in nb[x]:
                if sel[y] and lab[y]<0: lab[y]=k; st.append(y)
        k+=1
    return lab,k
if any(c<0 for c in CFG['cuff']):   # 無袖：袖口旁邊還留著的膚色邊（原模型的手臂）一圈一圈剝掉；中間零星的膚色斑改貼旁邊的布
    uq=C0['uv'][T1]; sk_=np.zeros(len(T1),bool)
    for w3 in((1,0,0),(0,1,0),(0,0,1),(.5,.5,0),(0,.5,.5),(.5,0,.5)): c_=samp((uq*np.array(w3)[None,:,None]).sum(1)); m1,m0=c_.max(1),c_.min(1); h_=np.degrees(np.arctan2(np.sqrt(3)*(c_[:,1]-c_[:,2]),2*c_[:,0]-c_[:,1]-c_[:,2]))%360; sk_|=(h_>6)&(h_<30)&((m1-m0)/np.maximum(m1,1e-3)>.25)&(m1>CFG.get('val',.34)+.08)
    if AS=='t2': sk_=skin
    zn=ab&(np.abs(q[:,0])>.10)&(q[:,1]>.80)&(skin|sk_)&~head
    for _ in range(26): drop=drop|(zn&(drop[NBR].any(1)))
    bad=ab&(np.abs(q[:,0])>.09)&(q[:,1]>.80)&skin&~drop; good=np.where(ab&(np.abs(q[:,0])>.09)&(q[:,1]>.80)&~skin&~drop)[0]
    if bad.any():
        kt=cKDTree(q[good]); _,ii=kt.query(q[bad]); src=T1[good[ii]]; n0=len(C0['P']); old=T1[bad]; C0={k:np.r_[v,v[old.ravel()]] for k,v in C0.items()}; C0['uv'][n0:]=np.repeat(C0['uv'][src].mean(1),3,0); T1=T1.copy(); T1[bad]=np.arange(len(old)*3).reshape(-1,3)+n0; print('補膚色斑',bad.sum())
lab,k=comps(~drop); sz=np.bincount(lab[lab>=0],minlength=k); drop|=(lab>=0)&(sz[np.maximum(lab,0)]<60); print('裁掉',drop.sum(),'留',(~drop).sum(),'塊',(sz>=60).sum())
# 順著線剪：每個頂點算一個「要剪掉多少」，磨順之後沿著 .5 剪開，袖口、領口就不會是鋸齒
_,g1=np.unique(np.round(C0['P'],5),axis=0,return_inverse=True); g1=g1.ravel(); ng=g1.max()+1; w_=np.bincount(g1[T1].ravel(),minlength=ng).astype(float); vf=np.bincount(g1[T1].ravel(),np.repeat(drop.astype(float),3),ng)/np.maximum(w_,1)
E_=np.r_[g1[T1[:,[0,1]]],g1[T1[:,[1,2]]],g1[T1[:,[2,0]]]]; E_=np.unique(np.r_[E_,E_[:,::-1]],axis=0); dg_=np.bincount(E_[:,0],minlength=ng).astype(float)
for _ in range(9): vf=vf+(np.bincount(E_[:,0],vf[E_[:,1]],ng)/np.maximum(dg_,1)-vf)*.55
n0=len(T1); C0=dict(C0,dv=vf[g1]); C0,T1,f=cut(C0,T1,C0['dv'],.5); T1=T1[~side(T1,f,.5)]; _,g1=np.unique(np.round(C0['P'],5),axis=0,return_inverse=True); g1=g1.ravel(); TT=g1[T1]; ed=defaultdict(list)
for t,tr in enumerate(TT):
    for a,b_ in((0,1),(1,2),(2,0)): ed[(min(tr[a],tr[b_]),max(tr[a],tr[b_]))].append(t)
nb=[[] for _ in T1]
for v in ed.values():
    for i_ in range(1,len(v)): nb[v[0]].append(v[i_]); nb[v[i_]].append(v[0])
lab,k=comps(np.ones(len(T1),bool)); sz=np.bincount(lab,minlength=k); T1=T1[sz[lab]>=60]; print('剪完',n0,len(T1))
C0,T1=pick(C0,T1)
if any(c<0 for c in CFG['cuff']):   # 無袖：袖洞裂到腋下以下那一段縫起來（原模型手臂黏著衣身，拿掉以後會裂到肋骨旁邊）
    _,g_=np.unique(np.round(C0['P'],5),axis=0,return_inverse=True); g_=g_.ravel(); rep=np.zeros(g_.max()+1,int); rep[g_]=np.arange(len(g_)); Eg=g_[T1]; cnt=defaultdict(int); org={}
    for t_ in range(len(Eg)):
        for a_,b_ in((0,1),(1,2),(2,0)):
            u_,v_=Eg[t_,a_],Eg[t_,b_]
            if u_!=v_: cnt[(min(u_,v_),max(u_,v_))]+=1; org[u_,v_]=(T1[t_,a_],T1[t_,b_])
    be=defaultdict(set)
    for (u_,v_),c_ in cnt.items():
        if c_==1: be[u_].add(v_); be[v_].add(u_)
    RP=C0['P'][rep]; torso=(aL+aR+hnd<.25)&(BP[:,1]>.80)&(BP[:,1]<1.62); kt_=cKDTree(BP[torso]); yA=J('uarmL')[1]-.105
    for S_,sg in(('L',1),('R',-1)):
        if (CFG['cuff'][0] if sg>0 else CFG['cuff'][1])>=0: continue
        cand=[v for v in be if RP[v][0]*sg>.10 and .85<RP[v][1]<J('uarmL')[1]+.12]; seen=set(); best=[]
        for v0 in cand:
            if v0 in seen: continue
            st=[v0]; cc_=[]; seen.add(v0)
            while st:
                x_=st.pop(); cc_.append(x_)
                for y_ in be[x_]:
                    if y_ not in seen: seen.add(y_); st.append(y_)
            c3=RP[cc_]
            if len(cc_)>len(best) and (c3[:,0]*sg).min()>.08 and c3[:,1].max()>1.45: best=cc_
        if not best: print('袖洞',S_,'找不到'); continue
        if os.environ.get('DBG'): c_=[best[0]]; [c_.append(v) for _ in range(400) for v in list(be[c_[-1]])[:3] if v not in c_][:0]; print(S_,[tuple(RP[v].round(2)) for v in c_][::2])
        xl_=np.abs(RP[best][:,0]); xl_=np.percentile(xl_,30); ar_=(aL+aR>.5)&(BP[:,0]*sg>xl_-.01)&(BP[:,0]*sg<xl_+.035)&(hnd<.2); yA=BP[ar_][:,1].min()-.010 if ar_.any() else J('uarmL')[1]-.12   # 手臂底下
        # 從最低點往前、往後各走到腋下
        bt=min(best,key=lambda v:RP[v][1]); ch=[]
        for s0 in sorted(be[bt],key=lambda v:-RP[v][2])[:2]:
            c_=[bt,s0]
            while RP[c_[-1]][1]<yA and len(c_)<400:
                nx=[v for v in be[c_[-1]] if v not in c_]
                if not nx: break
                c_.append(max(nx,key=lambda v:(RP[v]-RP[c_[-1]])@(RP[c_[-1]]-RP[c_[-2]])))
            ch.append(c_)
        if len(ch)<2: print('袖洞',S_,'不是一圈'); continue
        F_,B_=(ch if RP[ch[0]][:,2].mean()>RP[ch[1]][:,2].mean() else ch[::-1]); h_=yA-RP[bt][1]; w_=np.linalg.norm(RP[F_[-1]]-RP[B_[-1]])
        print('袖洞',S_,'一圈',len(best),'低點',RP[bt].round(3),'腋下',round(yA,3),'高 %.3f 寬 %.3f'%(h_,w_),len(F_),len(B_),'頂',RP[F_[-1]].round(3),RP[B_[-1]].round(3))
        if h_<.015: continue
        # 每 6mm 一排：前緣、後緣各取同一個高度，中間補布，往外貼著身體
        def rs(c_,n):
            p=RP[c_]; l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; l/=l[-1]; k=np.clip(np.searchsorted(l,np.linspace(0,1,n)),1,len(c_)-1); u=((np.linspace(0,1,n)-l[k-1])/np.maximum(l[k]-l[k-1],1e-9))[:,None]; a,b_=rep[np.array(c_)[k-1]],rep[np.array(c_)[k]]; return a,b_,u
        n_=max(4,int(h_/.008)); m_=max(4,int(w_/.012)//2*2); fa,fb,fu=rs(F_,n_); ba,bb_,bu=rs(B_,n_); N0=len(C0['P']); new={k:[] for k in C0}
        near=C0['P'][rep[best]]; iF=rep[F_[len(F_)//2]]; iB=rep[B_[len(B_)//2]]
        for half in(0,1):
            for r_ in range(n_):
                for c_ in range(m_//2+1):
                    x_=(c_+(m_//2 if half else 0))/m_
                    for k,v in C0.items():
                        vf_=v[fa[r_]]*(1-fu[r_,0])+v[fb[r_]]*fu[r_,0]; vb_=v[ba[r_]]*(1-bu[r_,0])+v[bb_[r_]]*bu[r_,0]
                        if k=='uv': val=v[fa[r_]] if half==0 else v[ba[r_]]
                        elif k=='dv': val=np.float64(.5 if r_==n_-1 else 0)
                        else: val=vf_*(1-x_)+vb_*x_
                        if k=='P' and 0<x_<1 and r_>0:
                            d_,i_=kt_.query(val,4); c0=BP[torso][i_].mean(0); ax=np.array([J('spine2')[0],val[1],J('spine2')[2]]); o_=c0-ax; o_[1]=0; o_/=np.linalg.norm(o_)+1e-9; dd=(val-c0)@o_; val=val+o_*max(0,.012-dd)
                        new[k].append(val)
        C0={k:np.r_[v,np.asarray(new[k]).reshape((-1,)+v.shape[1:]).astype(v.dtype)] for k,v in C0.items()}; tr=[]; mm=m_//2+1
        for half in(0,1):
            o0=N0+half*n_*mm
            for r_ in range(n_-1):
                for c_ in range(mm-1): a_=o0+r_*mm+c_; tr+=[(a_,a_+1,a_+mm+1),(a_,a_+mm+1,a_+mm)]
        tr=np.array(tr); p_=C0['P'][tr]; nn_=np.cross(p_[:,1]-p_[:,0],p_[:,2]-p_[:,0]).sum(0)
        if nn_[0]*sg<0: tr=tr[:,::-1]
        T1=np.r_[T1,tr]; print('  補布',len(tr))
FULL=(C0,T1)
if CFG.get('clean'):   # 垂在褲子上的帶子：改貼旁邊乾淨的褲子
    q=C0['q'][T1].mean(1); _,_,v_=colr(C0['uv'],T1); y_=(q[:,1]>CFG['clean'][0])&(q[:,1]<CFG['clean'][1]); bad=y_&(v_<CFG['clean'][2]); e_=np.zeros(len(C0['P']),bool); e_[T1[bad]]=1; bad=y_&e_[T1].any(1); good=np.where(y_&~bad)[0]; kt=cKDTree(q[good]*[1,2,1]); _,ii=kt.query(q[bad]*[1,2,1]); src=T1[good[ii]]; n0=len(C0['P']); old=T1[bad]; C0={k:np.r_[v,v[old.ravel()]] for k,v in C0.items()}; C0['uv'][n0:]=np.repeat(C0['uv'][src].mean(1),3,0); T1=T1.copy(); T1[bad]=np.arange(len(old)*3).reshape(-1,3)+n0; print('補褲子',bad.sum())
HEM=CFG['hem']
if HEM:
    yb,yh=CFG['belt'],HEM; A1,TT1,f=cut(C0,T1,C0['q'][:,1],yb); m=A1['q'][TT1].mean(1); aw_=np.abs(m[:,0])>.24; upT=TT1[(m[:,1]>yb)]; A2,TT2,f=cut(C0,T1,C0['q'][:,1],yh-.012); m2=A2['q'][TT2].mean(1); loT=TT2[m2[:,1]<yh-.012]; A0,TT0,f=cut(C0,T1,C0['q'][:,1],yb-.12); m0=A0['q'][TT0].mean(1); parts=[('top',A0,TT0[m0[:,1]>yb-.12]),('legs',A2,loT)];   # 上衣往下多留一截藏在下襬裡，彎腰才不會露出一條黑縫
    mh_=A1['q'][TT1].mean(1); HT_=(A1,TT1[(mh_[:,1]<yb+.004)&(mh_[:,1]>yh-.03)&(np.abs(mh_[:,0])<.235)])
else: parts=[('all',C0,T1)]
for n,A_,T_ in parts:
    B,U=pick({k:v for k,v in A_.items() if k!='fc'},T_); N=vn(B['P'],U)
    if n!='legs':   # 布邊往裡摺一點，看得到厚度
        ylo_=B['q'][:,1].min(); P_e=B['P'][edges(U)].mean(1); QY=cKDTree(B['P']); sl_=lambda m:(lambda i_:(B['q'][i_][:,1]>(yb+.03 if HEM else ylo_+.02))&(np.abs(B['dv'][i_]-.5)<.03))(QY.query(m)[1]); n0=len(B['P']); cb=samp(B['uv']); nU0=len(U); Nw=N.copy(); eu_=np.unique(edges(U)); bp_=cKDTree(B['P']); nl_=bp_.query_ball_point(B['P'][eu_],.022); Nw[eu_]=np.array([(lambda v:v/(np.linalg.norm(v)+1e-9))(N[l_].mean(0)) for l_ in nl_]); B,U=wall(B,U,Nw,0,-.0042,sl_); nw_=np.arange(n0,len(B['P']))
        if len(nw_):   # 滾邊一整圈同一個顏色，不吃到原模型手臂的膚色
            mxc,mnc=cb.max(1),cb.min(1); h_=np.degrees(np.arctan2(np.sqrt(3)*(cb[:,1]-cb[:,2]),2*cb[:,0]-cb[:,1]-cb[:,2]))%360; okc=~((h_>6)&(h_<34)&((mxc-mnc)/np.maximum(mxc,1e-3)>.2)&(mxc>.42)) if any(c<0 for c in CFG['cuff']) else np.ones(n0,bool); gi=np.where(okc)[0]; kt=cKDTree(B['P'][gi]); uw,iw=np.unique(np.round(B['P'][nw_]/.09).astype(int),axis=0,return_inverse=True); iw=iw.ravel()
            for q_ in range(len(uw)): m_=nw_[iw==q_]; nn=gi[kt.query(B['P'][m_].mean(0),24)[1]] if AS!='boy' else np.arange(0,n0,7); cc_=cb[nn]; B['uv'][m_]=B['uv'][nn[np.argmin(np.linalg.norm(cc_-np.median(cc_,0),axis=1))]]
        if len(U)>nU0:   # 滾邊每一格各自一個顏色，不然相鄰兩格的貼圖位置差很遠，中間會拉出花紋
            R_=U[nU0:]; hw=len(R_)//2; uv1=B['uv'][R_[:hw,1]]; o_=R_.ravel(); n1=len(B['P']); B={k:np.r_[v,v[o_]] for k,v in B.items()}; B['uv']=B['uv'].copy(); B['uv'][n1:]=np.repeat(np.r_[uv1,uv1],3,0); U=np.r_[U[:nU0],np.arange(len(o_)).reshape(-1,3)+n1]; B,U=pick(B,U)
        N=vn(B['P'],U)
    O.add('w_'+n,B['P'],U,B['W'],B['uv'],'wear',N=N,col=np.ones((len(B['P']),4)))
print('衣服三角形',sum(len(p['T']) for p in O.parts if p['mat']=='wear'))
# 皮膚：被衣服整個蓋住的地方不畫（省、也不會穿出來）
wb=BVHTree.FromPolygons([tuple(p) for p in C0['P']],[tuple(map(int,t)) for t in T1]); A,T,ao=SK; N=vn(A['P'],T); ft_=np.maximum(foret(A['P'],'L')*(CFG['cuff'][0]<.9),foret(A['P'],'R')*(CFG['cuff'][1]<.9)); cu_=np.where(A['P'][:,0]>0,CFG['cuff'][0],CFG['cuff'][1]); cov=np.array([wb.ray_cast(V(p+n*.0005),V(n),.10 if ft_[i]<-5 or abs(p[0])<.17 else .035)[0] is not None and not (ft_[i]>-1 and ft_[i]>max(cu_[i],0)+.05 and cu_[i]<.9) for i,(p,n) in enumerate(zip(A['P'],N))])
dp_=np.zeros(len(A['P']))   # 肩膀、脖子根的皮膚比衣服還高（衣服在皮膚底下）：也算蓋住，沉到布下面
for i,(p,n) in enumerate(zip(A['P'],N)):
    if cov[i] or p[1]<1.2 or abs(p[0])>.24: continue
    h_=wb.ray_cast(V(p+n*.0005),V(-n),.034)
    if h_[0] is not None and np.array(h_[1])@n>.2: cov[i]=True; dp_[i]=h_[3]
print('皮膚高過衣服',int((dp_>0).sum()),(dp_.max()*1000).round(1),'mm')
ra_=np.maximum(ramt(A['P'],'L'),ramt(A['P'],'R')); X0_=A['P']; cov=cov|((N[:,2]<.15)&(X0_[:,1]<CFG['neck']-.075)&(X0_[:,1]>.8)&(np.abs(X0_[:,0])<(.19 if min(CFG['cuff'])>=0 else .11)))|((cu_>=0)&(ra_>.05)&(np.abs(X0_[:,0])>.17)&(ft_<cu_-.10))|((cu_>=0)&(np.abs(X0_[:,0])>.150)&(ra_>-.55)&(ft_<cu_-.10)&(X0_[:,1]<CFG['neck']-.02)); keep=(~cov)[T].any(1)
nz2=(X0_[:,1]>1.2)&(X0_[:,1]<1.66)&(np.abs(X0_[:,0])<.21); un_=nz2&~cov; dn_=np.full(len(X0_),9.); dn_[nz2]=cKDTree(X0_[un_]).query(X0_[nz2])[0] if un_.any() else 9.; nk_=(nz2&(dn_<.110))[T].all(1)   # 領口往裡 5.5 公分的皮膚留著，從領口斜斜看進去才不會空一塊
for _ in range(5 if any(c<0 for c in CFG['cuff']) else 2): vv=np.zeros(len(A['P']),bool); vv[T[keep]]=True; keep=vv[T].any(1)
keep=keep|nk_
if AS=='t2': keep=keep|((X0_[:,1]>.96)&(X0_[:,1]<1.52)&(N[:,2]>-.55)&(np.abs(X0_[:,0])<.24))[T].all(1)   # 敞胸的背心：胸口兩側的身體都留著，從前襟斜斜看進去才不會空一塊
at_=np.maximum(ramt(A['P'],'L'),ramt(A['P'],'R')); A=dict(A,ao=ao);
_,gs=np.unique(np.round(A['P'],5),axis=0,return_inverse=True); gs=gs.ravel(); ns=gs.max()+1; es=np.r_[gs[T[:,[0,1]]],gs[T[:,[1,2]]],gs[T[:,[2,0]]]]; es=np.unique(np.r_[es,es[:,::-1]],axis=0); ds=np.bincount(es[:,0],minlength=ns).astype(float); cf=np.zeros(ns); np.maximum.at(cf,gs,cov.astype(float)); c0=cf.copy()
for _ in range(6): cf=np.minimum(c0,cf+(np.bincount(es[:,0],cf[es[:,1]],ns)/np.maximum(ds,1)-cf)*.6)
dv_=np.zeros(ns); np.maximum.at(dv_,gs,dp_); P_=A['P']-N*(np.where(cov,np.maximum(.0025+(.017 if any(c<0 for c in CFG['cuff']) else .013)*cf[gs],np.where(dv_[gs]>0,dv_[gs]+.006,0)),0)*np.where(nz2&(dp_<=0),np.clip((dn_-.004)/.024,0,1),1))[:,None]; 
if nz2.any():   # 蓋在領子底下的皮膚跟布吃同樣的骨頭比重，轉頭、抬手時才不會從布裡冒出來
    ic_=np.where(nz2&cov)[0]; kc_=cKDTree(C0['P']); dq_,iq_=kc_.query(A['P'][ic_],4); wq_=1/(dq_+.003)**2; wq_/=wq_.sum(1,keepdims=True); Wc_=(C0['W'][iq_]*wq_[...,None]).sum(1); k_=np.clip(dn_[ic_]/.03,.35,1)[:,None]; Ws_=np.asarray(A['W']).copy(); nb_=Ws_.shape[1]; Wc_=Wc_ if Wc_.shape[1]==nb_ else (np.pad(Wc_,((0,0),(0,nb_-Wc_.shape[1]))) if Wc_.shape[1]<nb_ else Wc_[:,:nb_]); Ws_[ic_]=Ws_[ic_]*(1-k_)+Wc_*k_; Ws_/=Ws_.sum(1,keepdims=True); A['W']=Ws_; print('比重',C0['W'].shape,nb_,len(ic_))
A['P']=P_; A,T=pick(A,T[keep]); O.add('skin',A['P'],T,A['W'],A['P'][:,:2],'skin',col=np.c_[A['ao']*0+1,A['ao']*0+.35,A['ao'],A['ao']*0+1])
for p_ in O.parts:   # 頭模型下面那圈脖子也一樣：比領子高的沉到領子底下
    if p_['name']!='head': continue
    HPp=np.asarray(p_['P'],float).copy(); HN=vn(HPp,p_['T']); mvd=np.zeros(len(HPp))
    for i in np.where(HPp[:,1]<1.62)[0]:
        h_=wb.ray_cast(V(HPp[i]+HN[i]*.0005),V(-HN[i]),.034)
        if h_[0] is not None and np.array(h_[1])@HN[i]>.2: mvd[i]=h_[3]+.006
    _,gh=np.unique(np.round(HPp,5),axis=0,return_inverse=True); gh=gh.ravel(); mm=np.zeros(gh.max()+1); np.maximum.at(mm,gh,mvd); print('頸圈沉下去',int((mvd>0).sum()),(mvd.max()*1000).round(1),'mm'); p_['P']=(HPp-HN*mm[gh][:,None]).astype(np.asarray(p_['P']).dtype)
# 褲子上段（下襬掀起來才看得到）
if HEM:
    y1=(HEM-mj['LeftUpLeg'][1])*ky+J('thighL')[1]; P,F,W1,_=sub(b,'helper-tights',lambda V_:(V_[:,1]<1.12)&(V_[:,1]>y1-.10)&(np.abs(V_[:,0])<.32)); N_=vnormal(P,F); o=obj('tr',P+N_*.007,F,W1); mod(o,'SUBSURF',levels=1,render_levels=1); P,F,W1=read(o); T_=tri(F); N_=vn(P,T_); an=np.arctan2(N_[:,0],N_[:,2]); fo=legfold(P,an,.8,.50); lgp=[p for p in O.parts if p['name']=='w_legs'][0]['P']; lgp=lgp[(lgp[:,1]>y1-.05)&(lgp[:,1]<y1+.03)]; bd=np.array([(p-np.array(q[0]))@np.array(q[1]) for p in lgp for q in [bb.find_nearest(V(p))]]); kt=cKDTree(lgp*[1,.15,1]); dq,iq=kt.query(P*[1,.15,1],8); wq=1/(dq+.01)**2; ext=(bd[iq]*wq).sum(1)/wq.sum(1); wl_=ss(y1+.17,y1+.005,P[:,1]); P2=P+N_*(np.clip(ext-.0095,0,.045)*wl_*ss(.0,.05,np.abs(P[:,0]))+fo*(1-.6*wl_))[:,None]; O.add('under',P2,T_,W1,np.c_[an*.09,P[:,1]],'trouser',N=vn(P2,T_),col=np.c_[np.zeros((len(P),3)),np.clip(1+fo*42*(1-.6*wl_),.35,1)])
    lg=[p for p in O.parts if p['name']=='w_legs'][0]; cl_=samp(lg['uv'][lg['P'][:,1]>y1-.20]); CT=np.median(cl_,0); CT=dye(np.tile(CT,(9,9,1)))[4,4] if CFG.get('dye') and CT.max()<=1 else CT; print('褲色',CT); print('褲子顏色',CT.round(3))
# ================= 會動的下襬：從外面往裡照，把布的樣子烤成兩片 =================
S=[]
def sheet(name,P,rest,pin,W,mat,kind,**ex): S.append(dict(name=name,P=np.asarray(P,'f4'),rest=np.asarray(rest,'f4'),pin=np.asarray(pin,'f4'),W=np.asarray(pad(np.asarray(W).reshape(-1,np.asarray(W).shape[-1])).reshape(np.asarray(W).shape[:-1]+(NB,)),'f4'),mat=mat,kind=kind,ex=ex)); print('  布',name,np.asarray(P).shape[:2])
ub_=C0['P'][(np.abs(C0['q'][:,1]-CFG['belt'])<.03)&(np.abs(C0['q'][:,0])<.21)]; zc=(ub_[:,2].max()+ub_[:,2].min())/2; ang=np.arctan2(ub_[:,0],ub_[:,2]-zc); rad=np.hypot(ub_[:,0],ub_[:,2]-zc); NA=80; th=np.arange(NA)/NA*2*np.pi; gapf=lambda t:next(q for w_ in(.09,.14,.2,.3,.5,.9,3.2) for q in[rad[np.abs((ang-t+np.pi)%(2*np.pi)-np.pi)<w_]] if len(q)>2); r=np.array([np.percentile(gapf(t),80) for t in th])
for _ in range(4): r=(np.roll(r,1)+2*r+np.roll(r,-1))/4
R=lambda t:np.interp(np.mod(t,2*np.pi),np.r_[th,2*np.pi],np.r_[r,r[0]]); yB=float(np.median(ub_[:,1])); sW=W0_=trans((aL+aR+hnd<.2)&(np.abs(BP[:,1]-yB)<.03),np.array([[0,yB,zc+.1],[0,yB,zc-.1],[.1,yB,zc],[-.1,yB,zc]])).mean(0); print('腰高',round(yB,3),'腰圍半徑',r.min().round(3),r.max().round(3))
if HEM:
    for p in O.parts:
        if p['name']!='w_top': continue
        X_=p['P']; a_=np.arctan2(X_[:,0],X_[:,2]-zc); r_=np.hypot(X_[:,0],X_[:,2]-zc); lo=(X_[:,1]<yB-.004)&(np.abs(X_[:,0])<.27)&(p['q_'] if 'q_' in p else True); rm=R(a_)-(.005 if 'flare' not in CFG else .014)-(.16 if 'flare' not in CFG else .34)*(yB-X_[:,1]); k_=np.where(lo&(r_>rm),rm/np.maximum(r_,1e-6),1); X_[:,0]*=k_; X_[:,2]=zc+(X_[:,2]-zc)*k_; p['P']=X_; T_=p['T']; bt_=(X_[T_][:,:,1]<yB-.003).all(1); cl=np.where((np.abs(X_[:,1]-yB-.16)<.07)&(np.abs(X_[:,0])<.16))[0]; cc_=samp(p['uv'][cl]); o_=cl[np.argmin(np.linalg.norm(cc_-np.percentile(cc_,62,axis=0),axis=1))]; n0=len(X_); old=T_[bt_].ravel()
        for kk in ('P','W','uv','N'): p[kk]=np.r_[p[kk],p[kk][old]]
        p['ex']=dict(p['ex'],**{kk:np.r_[v,v[old]] for kk,v in p['ex'].items() if hasattr(v,'shape') and len(v)==n0}); p['uv']=p['uv'].copy(); p['uv'][n0:]=p['uv'][o_]; p['T']=T_.copy(); p['T'][bt_]=np.arange(len(old)).reshape(-1,3)+n0; p['N']=vn(p['P'],p['T']); print('藏進下襬',int((k_<1).sum()))
    A1,T_h=HT_; hv=BVHTree.FromPolygons([tuple(p) for p in A1['q']],[tuple(map(int,t)) for t in T_h]); RX,RY=512,256; atlas=np.zeros((RY,RX*2,3)); okm=np.zeros((RY,RX*2),bool); nrm=np.zeros((RY,RX*2,3)); q0=A1['q'][T_h].mean(1); zq=(q0[:,2].max()+q0[:,2].min())/2; NN=np.asarray(TN,float)/255
    from mathutils.geometry import barycentric_transform
    ylo=(HEM-mj['LeftUpLeg'][1])*ky+J('thighL')[1]; sl=.06
    for pi_,(nm_,ta,tb1) in enumerate((('hemF',-np.pi/2+sl,np.pi/2-sl),('hemB',np.pi/2+sl,3*np.pi/2-sl))):
        for y in range(RY):
            yq=yb+.002+(yh+.004-yb-.002)*y/(RY-1)
            for x in range(RX):
                t=ta+(tb1-ta)*(x+.5)/RX; d_=np.array([np.sin(t),0,np.cos(t)]); hit=hv.ray_cast(V(np.array([0,yq,zq])+d_*.6),V(-d_),.6)
                if hit[0] is None: continue
                tr=T_h[hit[2]]; a,b1,c=[V(A1['q'][i]) for i in tr]; u=[V((A1['uv'][i][0],A1['uv'][i][1],0)) for i in tr]; uv=barycentric_transform(hit[0],a,b1,c,*u); px=(min(TB.width-1,int((uv[0]%1)*TB.width)),min(TB.height-1,int((uv[1]%1)*TB.height))); atlas[y,pi_*RX+x]=tb_[px[1],px[0]]; okm[y,pi_*RX+x]=1
        FL=CFG.get('flare',(.045,1.06,.30)); nu,nv=20,10; P=np.zeros((nv,nu,3)); Xr=np.zeros((nv,nu,2)); t=np.linspace(ta-(FL[3] if len(FL)>3 else .05),tb1+(FL[3] if len(FL)>3 else .05),nu); q=np.array([[np.sin(a)*(R(a)+.001),zc+np.cos(a)*(R(a)+.001)] for a in t]); arc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; y0=yB-.012
        for j in range(nv):
            v=j/(nv-1)
            for i in range(nu): r_=R(t[i])+.001+.012*min(1,v*3)+FL[0]*v; P[j,i]=[np.sin(t[i])*r_,y0-(y0-ylo)*v,zc+np.cos(t[i])*r_] if j else [q[i,0],y0,q[i,1]]
            Xr[j,:,0]=arc*(FL[1]+FL[2]*v); Xr[j,:,1]=(y0-ylo)*v*1.01
        pin=np.zeros((nv,nu)); pin[0]=1; Wh=np.tile(sW,(nv,nu,1)); Wh[0]=trans((aL+aR+hnd<.2)&(np.abs(BP[:,1]-yB)<.07),P[0]); Wh[1]=Wh[0]*.6+Wh[1]*.4; sheet(nm_,P,Xr,pin,Wh,'vest','skirt',slim=1 if CFG.get('keep') else 0,ta=float(t[0]),tb=float(t[-1]),bw=-1,bake=pi_)
    import cv2
    im8=(atlas*255).astype('u1'); mx,mn=atlas.max(2),atlas.min(2); rope=(CFG['rope']==1)&((mx-mn)/np.maximum(mx,.01)>.30)&(np.degrees(np.arctan2(np.sqrt(3)*(atlas[...,1]-atlas[...,2]),2*atlas[...,0]-atlas[...,1]-atlas[...,2]))%360>25)&(np.degrees(np.arctan2(np.sqrt(3)*(atlas[...,1]-atlas[...,2]),2*atlas[...,0]-atlas[...,1]-atlas[...,2]))%360<65); rope=nd.binary_dilation(rope,iterations=4); hole=(~okm|rope).astype('u1')*255; print('下襬烤圖 空洞',(~okm).mean().round(3),'繩子',rope.mean().round(3)); im8=cv2.inpaint(im8,hole,5,cv2.INPAINT_TELEA); im8=(np.clip(dye(im8/255.),0,1)*255).astype('u1'); Image.fromarray(im8).save(f'web/assets/{WHO}_h.webp',quality=90,method=6)
# 腰繩垂下來的兩條
if CFG['rope']:
    for q,(a,ln) in enumerate(((.42,.40),(.56,.27))):
        nv=13; P=np.zeros((nv,2,3)); Xr=np.zeros((nv,2,2))
        for j in range(nv):
            v=j/(nv-1)
            for i in range(2): t=a+(i-.5)*.05; r_=R(t)+.016+.05*v; P[j,i]=[np.sin(t)*r_,yB+.004-ln*v,zc+np.cos(t)*r_]; Xr[j,i]=[i*.011,ln*v]
        pin=np.zeros((nv,2)); pin[0]=1; Wh=np.tile(sW,(nv,2,1)); Wh[0]=trans((aL+aR+hnd<.2)&(np.abs(BP[:,1]-yB)<.07),P[0]); sheet(f'sash{q}',P,Xr,pin,Wh,'cord','sash',bw=-1,th=.012*q)
# ================= 右腕纏布 =================
for sd in ['R']*CFG['wrapR']+['L']*CFG.get('wrapL',0):
    P,F,W1,_=sub(b,'helper-tights',lambda V_:(foret(V_,sd)>.40)&(np.abs(V_[:,0])>.30)); N_=vnormal(P,F); o=obj('fa',P+N_*.0035,F,W1); mod(o,'SUBSURF',levels=1,render_levels=1); P,F,W1=read(o); T_f=tri(F); N_=vn(P,T_f); t=foret(P,sd); a_=np.arctan2(N_[:,1],N_[:,2]); A2=dict(P=P,W=W1,N=N_,t=t,uv=np.c_[a_*.055,t*.27])
    for lv in(.56,.985): A2,T_f,f=cut(A2,T_f,A2['t'],lv)
    tt=A2['t'][T_f].mean(1); T_f=T_f[(tt>.56)&(tt<.985)]; A2,T_f=pick(A2,T_f); sp=(A2['t']*11+np.arctan2(A2['N'][:,1],A2['N'][:,2])/(2*np.pi))%1; A2['P']=A2['P']+A2['N']*(.0015+.0028*(1-sp))[:,None]; C,U2=wall(A2,T_f,A2['N'],0,-.006); O.add('wrist'+sd,C['P'],U2,C['W'],C['uv'],'wrap')
# ================= 頭髮：先有蓬度，再有會飄的馬尾、瀏海、鬢髮 =================
KC=np.array([0,1.752,.050]); K=Kit(bvh,KC,rng); WH=np.zeros(NB); WH[IX('head')]=1
HERO=CFG.get('hero')
hl=lambda az:np.interp(np.degrees(abs((az+np.pi)%(2*np.pi)-np.pi)),[0,20,38,52,66,80,95,110,135,180],[38,39,37,28,15,3,-6,-16,-32,-38])
if HERO: hl=lambda az:np.interp(np.degrees(abs((az+np.pi)%(2*np.pi)-np.pi)),[0,20,38,52,66,80,95,110,135,180],[31,31.5,30,26,19,7,-4,-15,-32,-38])
def lockS(name,az0,el0,ln,wd,sg,n=3,fwd=.0,curl=.0,side=0.):   # 一束會動的頭髮
    NW=11; D_=K.dirv(az0,np.radians(el0)); r0=K.C+D_*(K.rad(D_)+.010); P=np.zeros((NW,2,3)); Xr=np.zeros((NW,2,2)); pin=np.zeros((NW,2)); tg=np.array([np.cos(az0),0,-np.sin(az0)]); out=D_*np.array([1,0,1]); out/=np.linalg.norm(out)+1e-9; p=r0.copy(); L_=0
    for j in range(NW):
        v=j/(NW-1)
        if j: st=ln/(NW-1); dr=out*(.95*(1-v)**2+fwd)+np.array([0,-.35-1.0*v,0])+tg*(curl*np.sin(v*3.1)+side*(1-v)**.8); dr/=np.linalg.norm(dr); p=p+dr*st; L_+=st; dh=p-K.C; rr=np.linalg.norm(dh); mn=K.rad(dh)+.006; p=K.C+dh/rr*max(rr,mn) if dh[1]>-.12 else p
        for i in range(2): P[j,i]=p+tg*(i-.5)*wd; Xr[j,i]=[i*wd,L_]
    pin[:2]=1; sheet(name,P,Xr,pin,np.tile(WH,(NW,2,1)),'hair','lock',cards=np.array([[u,np.clip(u+rng.uniform(-.35,.35),0,1),0.,rng.uniform(.55,1.),rng.uniform(.0045,.0105),rng.uniform(-.006,.010),int(rng.integers(0,4)),rng.uniform(.82,1.15)] for u in np.linspace(.0,1.,n)]))
def band_hit(p):   # 這一撮會不會從頭巾裡面穿出來（根部在頭巾底下、或半路鑽進布裡）
    p=np.array(p); p=np.concatenate([p[:-1]+(p[1:]-p[:-1])*u for u in np.linspace(0,1,6)]); v=p-K.C; r=np.linalg.norm(v,axis=1); el=np.degrees(np.arcsin(v[:,1]/r)); az=np.arctan2(v[:,0],v[:,2]); aa=np.abs(az); e0=np.interp(aa,[0,.6,1.4,2.2,np.pi],[28,27,18,8,4]); top=30 if CFG['hair']=='cloth' else 10
    for q in np.where((el>e0-9)&(el<e0+top))[0]:
        if r[q]<K.rad(v[q]/r[q])+.0215+.0075+.0095*float(ss(1.05,1.75,aa[q]))+.004: return True
    return False
def tuft(n,az0,az1,el,ln,up):   # 頭頂、腦後翹起來的碎髮
    for i in range(n if CFG['hair'] not in('cloth','mess') else n*3):
        az=rng.uniform(az0,az1); D_=K.dirv(az,np.radians(hl(az)+rng.uniform(*el))); p0=K.C+D_*(K.rad(D_)+.006); L_=rng.uniform(*ln); dr=D_*rng.uniform(.5,1.)*up+np.array([rng.normal(0,.35),rng.uniform(-.2,.5),rng.normal(-.25,.3)]); dr/=np.linalg.norm(dr); p=[p0+dr*L_*q+np.array([0,-1.,0])*L_*.65*q*q for q in np.linspace(0,1,6)]
        if CFG['hair'] in('cloth','mess') and band_hit(p): continue
        K.H.add(p,[D_+dr*.2]*6,np.linspace(.011,.004,6),.1,1,rng.integers(0,4),rng.uniform(.85,1.2),1.,.5,.4)
HM=CFG['hair']
if HM in('tail','mess','bun','cloth'):
    kn=K.dirv(np.pi,np.radians(44 if HM=='tail' else 58)); vol=1.75 if HM=='tail' else 1.35
    K.cap(kn,hl,[(0,.007*vol,230),(4,.0115*vol,120),(12,.0130*vol,62),(22,.0115*vol,48),(36,.009*vol,30)],full=True,mess=2.4 if HM!='cloth' else 1.2,fine=True); Kp=K.C+kn*(K.rad(kn)+.010)
    tuft(90 if HM=='mess' else 46,-np.pi,np.pi,(6,34),(.05,.11),1.0) if not HERO else tuft(26,.9,2*np.pi-.9,(8,30),(.04,.08),.8)
if HM=='none':
    kn=K.dirv(np.pi,np.radians(30)); K.cap(kn,hl,[(0,.0030,200),(5,.0048,110),(14,.0050,60)],full=True,mess=1.1,fine=True)
if HM=='tail':
    # 束起來的那一圈
    ex=np.array([1.,0,0]); ez=np.cross(ex,kn)
    for i in range(34):
        t=i/34*2*np.pi; p=[];n=[]
        for k_ in range(7): u=k_/6; r_=.021+.008*np.sin(u*np.pi*.5)+.012*u*u; q=Kp+(ex*np.sin(t)+ez*np.cos(t))*r_+kn*(.002+(.040 if HERO else .055)*u); p.append(q); n.append(ex*np.sin(t)+ez*np.cos(t))
        K.H.add(p,n,np.linspace(.013,.016,7),0,1,rng.integers(0,4),rng.uniform(.85,1.1))
    # 馬尾：從頭頂後方噴出來再垂下去，寬、厚、分層
    NU,NW=11,18; np_=4; P=np.zeros((NW,NU,3)); Xr=np.zeros((NW,NU,2)); pin=np.zeros((NW,NU)); base=Kp+kn*(.016 if HERO else .050); ln=CFG.get('tail',.50)
    for i in range(NU):
        u=1-i/(NU-1)*2; p=base+ex*u*(.013 if HERO else .011);
        for j in range(NW):
            v=j/(NW-1);
            if j: st=ln/(NW-1); dr=kn*(1.-v)**3*1.25+np.array([u*.62*(1-v)**1.2,-.30-1.15*min(1,v*2.2),-.55*(1-v)]); dr/=np.linalg.norm(dr); p=p+dr*st
            P[j,i]=p; pin[j,i]=j<np_
    for j in range(1,NW): Xr[j,:,1]=Xr[j-1,:,1]+np.linalg.norm(P[j]-P[j-1],axis=1).mean()
    for j in range(NW): Xr[j,:,0]=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P[j],axis=0),axis=1))]
    G_=[]
    for layer,(n,off,v0,v1) in enumerate(((26,-.030,(.0,.10),(.50,.90)),(32,-.014,(.0,.10),(.62,1.)),(36,.002,(.0,.08),(.66,1.)),(36,.017,(.0,.06),(.60,1.)),(30,.032,(.0,.05),(.42,.90)))):
        for i in range(n): u=(i+rng.uniform(.1,.9))/n; G_.append([u,np.clip(u+(.5-u)*rng.uniform(-.35,.75)+rng.uniform(-.14,.14),.0,1.),rng.uniform(*v0),rng.uniform(*v1),rng.uniform(.018,.034),off+rng.uniform(-.004,.005),int(rng.integers(0,4)),rng.uniform(.80,1.14)])
    sheet('hairB',P,Xr,pin,np.tile(WH,(NW,NU,1)),'hair','hair',cards=np.array(G_),k=dict(bend=.16,air=2.3,drag=.85,th=.016))
if HERO:   # 主角：偏分的厚瀏海，兩層往兩邊帶，鬢角蓋住太陽穴；外面幾束會飄
    PT=.13; sm=lambda t:t*t*(3-2*t)
    def bang(a0,e0,a1,e1,lift,w,sh=1.,m=12,wv=0.):
        p=[];n=[]
        for q in range(m):
            t=q/(m-1); az=a0+(a1-a0)*(t**.85)+wv*np.sin(t*5.)*t; el=e0+(e1-e0)*(t**1.25); D_=K.dirv(az,np.radians(el)); base=max(K.rad(D_),K.rad(K.dirv(az*.96,np.radians(el+5)))-.004); p.append(K.C+D_*(base+.0065+lift*np.sin(np.pi*min(1,t*1.12+.06))**.8+.0035*t)); n.append(D_)
        t=np.linspace(0,1,m); K.H.add(p,n,np.interp(t,[0,.25,.7,1],[w*.75,w,w*.86,w*.30]),.0,1.,int(rng.integers(0,3)),sh,1.,.5,.48)
    for sg in (1,-1):
        for lay,(n_,lift,w,e_in) in enumerate(((15,.0035,.030,9),(14,.0085,.028,13),(11,.0130,.024,17))):
            for i in range(n_):
                u=(i+rng.uniform(.15,.85))/n_; a0=PT+sg*(.02+1.12*u**1.05)*(1. if sg<0 else .92); sw=(.16+.40*np.sin(np.pi*min(1,u*1.25+.10))) if sg<0 else (.14+.34*np.sin(np.pi*min(1,u*1.3+.10))); a1=a0+sg*sw+rng.uniform(-.05,.05)
                e1=np.interp(u,[0,.18,.42,.70,1],[15,11,7,0,-20])+rng.uniform(-4.,5.)+(3.5*lay if u<.5 else 0); bang(a0,hl(a0)+e_in+rng.uniform(-2,2),a1,e1,lift*rng.uniform(.8,1.25),w*rng.uniform(.8,1.12),rng.uniform(.84,1.14),wv=rng.uniform(-.05,.05))
    for i in range(16):   # 分線兩邊往上翻一點再落下，頭頂才不會扁
        a0=PT+rng.uniform(-.9,.8); sg=1 if a0>PT else -1; bang(a0,58+rng.uniform(-6,8),a0+sg*rng.uniform(.10,.30),hl(a0)-rng.uniform(4,16),.0165*rng.uniform(.8,1.2),.026,rng.uniform(.9,1.15))
    def lockW(name,az,el,ln,wd,n_,side,fwd,curl,w=(.017,.027)):
        lockS(name,az,el,ln,wd,np.sign(az),n=n_,fwd=fwd,curl=curl,side=side); c=S[-1]['ex']['cards'] if isinstance(S[-1],dict) else None
        c[:,4]=rng.uniform(*w,len(c)); c[:,6]=rng.integers(0,3,len(c)); c[:,5]=np.linspace(-.004,.010,len(c)); S[-1]['ex']['k']=dict(rg=.012); c[:,4]*=.62 if abs(az)>1.2 else .85
    for q,(az,el,ln,wd,sd,n_,cu) in enumerate(((.40,42,.130,.024,1.25,5,.10),(.80,33,.150,.026,.95,6,.06),(-.22,43,.130,.024,-1.5,5,-.10),(-.52,40,.150,.026,-1.25,6,-.08),(-.90,30,.165,.026,-.85,6,-.05),(1.34,12,.165,.018,-.10,5,.04),(-1.34,12,.155,.018,.10,5,-.04))): lockW(f'lk{q}',az,el,ln,wd,n_,sd,.10,cu)
elif HM in('tail','mess'):
    k0=1.0 if HM=='tail' else 1.15
    for q,(az,el,ln,wd,sd,n_) in enumerate(((.10,46,.17,.020,1.5,7),(.26,43,.18,.022,1.25,8),(.46,39,.20,.022,.95,8),(.70,32,.23,.022,.45,7),(-.05,47,.15,.018,-1.5,6),(-.22,44,.17,.022,-1.35,8),(-.42,40,.19,.022,-1.0,8),(-.66,33,.22,.022,-.5,7),(1.12,14,.30,.020,.05,7),(-1.12,14,.28,.020,-.05,7),(1.34,2,.24,.016,.0,5),(-1.34,2,.25,.016,.0,5))): lockS(f'lk{q}',az,el,ln*k0,wd,np.sign(az),n=n_,fwd=.10,curl=.12*np.sign(sd or 1),side=sd)
if HM in('mess','bun','cloth'): K.bun(Kp-kn*.009,kn,.024 if HM!='bun' else .027,.046)
O.parts.append(K.part(WH,'hair'))
# 綁頭髮的布條
if HM in('tail','mess'):
    Q=[];UV=[]; n=26; c0=Kp+kn*.016; ex=np.array([1.,0,0]); ez=np.cross(ex,kn)
    for i in range(n+1):
        a=i/n*2*np.pi; d_=ex*np.sin(a)+ez*np.cos(a)
        for k_,(o_,h_) in enumerate(((.022,-.012),(.0275,-.009),(.0285,0),(.0275,.009),(.022,.012))): Q.append(c0+d_*(o_+.0012*np.sin(a*7+h_*200))+kn*h_); UV.append([i*.008,h_+.02])
    F=[[i*5+k_,(i+1)*5+k_,(i+1)*5+k_+1,i*5+k_+1] for i in range(n) for k_ in range(4)]; Q=np.array(Q); T6=tri(F); N6=vn(Q,T6); T6=T6 if ((Q-c0)*N6).sum(1).mean()>0 else T6[:,::-1]; O.add('tie',Q,T6,np.tile(WH,(len(Q),1)),UV,'sash')
    for q,sg in enumerate((-1,1)):
        nv=11; P=np.zeros((nv,2,3)); Xr=np.zeros((nv,2,2)); ln=.20+.05*q; b0=c0+ez*.0+np.array([sg*.024,0,-.012])
        for j in range(nv):
            for i in range(2): P[j,i]=b0+np.array([(.5-i)*.014+sg*.012*min(1,j/4),-ln*j/(nv-1)+.006,-.006*j]); Xr[j,i]=[i*.014,ln*j/(nv-1)]
        pin=np.zeros((nv,2)); pin[0]=1; sheet(f'tail{q}',P,Xr,pin,np.tile(WH,(nv,2,1)),'sash','ribbon',k=dict(th=.016+.010*q),bw=-1)
if HM in('cloth','mess'):   # 頭巾
    Q=[];UV=[]; n=72; full=HM=='cloth'
    for i in range(n+1):
        az=i/n*2*np.pi; e0=np.radians(np.interp(abs((az+np.pi)%(2*np.pi)-np.pi),[0,.6,1.4,2.2,np.pi],[28,27,18,8,4])); RW=((-6.0,.010),(-5.4,.0135),(-2,.0150+.0012*np.sin(az*9)),(2,.0150+.0014*np.sin(az*7+2)),(6,.0150),(7,.011)) if not full else ((-6.0,.010),(-5.4,.0140),(-1,.0165+.0014*np.sin(az*9)),(5,.0175+.0016*np.sin(az*7+2)),(12,.0185+.0016*np.sin(az*5)),(20,.0180+.0018*np.sin(az*6+1)),(27,.013))
        for k_,(de,o_) in enumerate(RW): D_=K.dirv(az,e0+np.radians(de)); Q.append(K.C+D_*(K.rad(D_)+o_+.0075+.0095*float(ss(1.05,1.75,abs((az+np.pi)%(2*np.pi)-np.pi))))); UV.append([i*.009,k_*.008])
    m_=len(RW); F=[[i*m_+k_,(i+1)*m_+k_,(i+1)*m_+k_+1,i*m_+k_+1] for i in range(n) for k_ in range(m_-1)]; Q=np.array(Q); T6=tri(F); N6=vn(Q,T6); T6=T6 if ((Q-K.C)*N6).sum(1).mean()>0 else T6[:,::-1]; O.add('headband',Q,T6,np.tile(WH,(len(Q),1)),UV,'coat')
    for q,sg in enumerate((-1,1)):
        nv=11; P=np.zeros((nv,2,3)); Xr=np.zeros((nv,2,2)); ln=.19+.05*q; D_=K.dirv(np.pi+sg*.10,np.radians(5)); b0=K.C+D_*(K.rad(D_)+.030)
        for j in range(nv):
            for i in range(2): P[j,i]=b0+np.array([(.5-i)*.026+sg*.010,-ln*j/(nv-1),-.004*j]); Xr[j,i]=[i*.026,ln*j/(nv-1)]
        pin=np.zeros((nv,2)); pin[0]=1; sheet(f'bt{q}',P,Xr,pin,np.tile(WH,(nv,2,1)),'coat','ribbon',k=dict(th=.016+.012*q),bw=-1)
if CFG.get('mask'):   # 蒙面布：從鼻樑蓋到下巴，後面打結
    q=O.parts[[p['name'] for p in O.parts].index('head')]; A_=dict(P=np.asarray(q['P'],float).copy(),W=np.asarray(q['W'],float)); T_m=np.asarray(q['T']).astype(int); yn=float(HP[(HP[:,2]>HP[:,2].max()-.004)][:,1].mean()); print('鼻尖高',yn); az=np.arctan2(A_['P'][:,0],A_['P'][:,2]-KC[2]); topy=yn+.020-.012*np.abs(np.sin(az))+.006*np.cos(az*2)
    A_,T_m,f=cut(A_,T_m,topy-A_['P'][:,1]); T_m=T_m[side(T_m,f)] if A_['P'][T_m[side(T_m,f)]].mean(1)[:,1].mean()<yn else T_m[~side(T_m,f)]; A_,T_m,f=cut(A_,T_m,A_['P'][:,1]-(yn-.118)); k_=side(T_m,f); T_m=T_m[k_] if A_['P'][T_m[k_]].mean(1)[:,1].mean()>yn-.118 else T_m[~k_]; m=A_['P'][T_m].mean(1); zc_m=m[(m[:,1]<yn-.055)&(m[:,1]>yn-.085)][:,2].max(); T_m=T_m[(m[:,2]>KC[2]-.030)&(np.abs(m[:,0])<.12)&~((m[:,1]<yn-.078)&(m[:,2]<zc_m-.042))]; A_,T_m=pick(A_,T_m)
    for _ in range(3): A_['P']=np.asarray(smooth(A_['P'],T_m.tolist(),6,.5))
    o=obj('mk',A_['P'],T_m.tolist(),A_['W']); mod(o,'DECIMATE',ratio=.28); P_,F_m,W_m=read(o); T_m=tri(F_m); A_=dict(P=np.asarray(P_,float),W=np.asarray(W_m,float))
    N_=vn(A_['P'],T_m); lo=np.clip((yn-A_['P'][:,1])/.10,0,1); A_['P']=A_['P']+N_*(.0062+.0055*lo)[:,None]; n_=len(A_['P'])
    # 在鼻子兩側拉平
    uv=np.c_[np.arctan2(A_['P'][:,0],A_['P'][:,2]-KC[2])*.095,A_['P'][:,1]]; T2=np.r_[T_m,T_m[:,::-1]+n_]; P2=np.r_[A_['P'],A_['P']-N_*.0012]; O.add('mask',P2,T2,np.r_[A_['W'],A_['W']],np.r_[uv,uv],'coat')
# ================= 貼圖、存檔 =================
TB=Image.fromarray((np.clip(dye(np.asarray(TB,float)/255),0,1)*255).astype('u1')) if CFG.get('dye') else TB
SZ=int(os.environ.get('TX','1024')); TB.resize((SZ,SZ),Image.LANCZOS).save(f'web/assets/{WHO}_wb.webp',quality=88,method=6); n_=np.asarray(TN.resize((SZ,SZ),Image.LANCZOS),float); r_=np.asarray(TR.resize((SZ,SZ),Image.LANCZOS),float); Image.fromarray(np.stack([n_[...,0],n_[...,1],r_[...,1]],-1).astype('u1')).save(f'web/assets/{WHO}_wn.webp',quality=88,method=6)
LP=np.concatenate([p['P'] for p in O.parts if p['name'] in('w_legs','w_all','under')]); LW=np.concatenate([p['W'][:,[i for i,n in enumerate(mh.NAMES) if n[:5] in('thigh','shinL','shinR','footL','footR')]].sum(1) for p in O.parts if p['name'] in('w_legs','w_all','under')]); LP=LP[(LW>.45)&(LP[:,0]>.012)]
def crad(a,b_,t0,t1,q): d=b_-a; t=((LP-a)@d)/(d@d); qv=LP-a-np.outer(t,d); r_=np.linalg.norm(qv,axis=1); m=(t>t0)&(t<t1)&(r_<.17)&((qv[:,0]>-.01)|(not HEM)); return float(np.percentile(r_[m],q)) if m.sum()>8 else .1
T_,S_,F_=J('thighL'),J('shinL')+[0,0,-.012],J('footL')+[0,.02,-.012]; CAPR=[round(crad(*x),4) for x in((T_,S_,.12,.35,78),(T_,S_,.80,1.02,84),(S_,F_,.0,.2,84),(S_,F_,.75,1.,84))]; print('腿膠囊',CAPR)
def bulge():
    a,b_=T_,S_; d=b_-a; t=((LP-a)@d)/(d@d); q=LP-a-np.outer(t,d); r_=np.linalg.norm(q,axis=1); m=(t>.2)&(t<.95)&(r_<.19)&(q[:,2]>0); return float(np.percentile((r_-(CAPR[0]+(CAPR[1]-CAPR[0])*t))[m],96)) if m.sum()>8 else 0
PP=np.concatenate([p['P'] for p in O.parts if p['name'] in('w_legs','w_all','under')]); pc=J('pelvis')+[0,.02,.012]; m=(PP[:,1]>pc[1]-.10)&(PP[:,1]<pc[1]+.05); dx=np.maximum(np.abs(PP[:,0]-pc[0])-.062,0); rp=float(np.percentile(np.hypot(dx,PP[:,2]-pc[2])[m],90)); print('骨盆半徑',round(rp,3))
ex_=max(0,min(.03,bulge()));
def cfit(t0,t1):   # 膠囊貼著褲子外側，粗細照前後的厚度
    a,b_=T_,S_; d=b_-a; t=((LP-a)@d)/(d@d); q=LP-a-np.outer(t,d); m=(t>t0)&(t<t1)&(np.linalg.norm(q,axis=1)<.19); q=q[m]; rz=(np.percentile(q[:,2],96)-np.percentile(q[:,2],4))/2+.004; xo=np.percentile(q[:,0],96); return float(rz),float(max(0,xo-rz))
OFF=[0,0]
if HEM: (r0_,o0_),(r1_,o1_)=cfit(.12,.35),cfit(.75,1.0); OFF=[round(o0_,4),round(o1_,4)]; CAPR[0],CAPR[1]=round(r0_,4),round(r1_,4); ex_=0; print('腿膠囊改',CAPR[:2],OFF)
CAPR=[CAPR[0]+ex_*.6,CAPR[1]+ex_,CAPR[2],CAPR[3],min(.17,max(.108,min(rp,float(r.min())-.004)))]; CAPR=CAPR+OFF; CAPR=[(c if o is None else o) for c,o in zip(CAPR,CFG.get('capr',[None]*7))] if CFG.get('capr') else CAPR; print('腿膠囊加',round(ex_,3))
k_=CFG['s']
for p in O.parts: p['P']=(np.asarray(p['P'])*k_).astype('f4')
for q in S: q['P']=q['P']*k_; q['rest']=q['rest']*k_
jp=jp*k_; HP=HP*k_
pickle.dump(dict(parts=O.parts,jp=np.r_[jp,[[0,0,0]]],par=np.r_[b['par'],IX('handR')],names=mh.NAMES+['wpn'],tint=tint,sheets=S,extra=dict(face=dict(k=h['k']*k_,y=h['sy']*k_,z=.060*k_,f=h['face']['f'],lid=h['face']['lid']),pant=[float(x) for x in (CT if HEM else [0,0,0])],pal=CFG.get('pal',{}),wt=CFG.get('wt',[1,1,1]),skin=CFG.get('skin',[1,1,1]),cap=[k_,CAPR],tuck=CFG.get('tuck',.024)),hd=h['dir'],HP=HP),open(f'b/{WHO}_1.pkl','wb')); print('總三角形',sum(len(p['T']) for p in O.parts))
