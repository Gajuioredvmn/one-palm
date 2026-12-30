from garment import *; from cc import *; import pickle
b=mh.hero(); jp=b['jp']; J=lambda n:jp[mh.NAMES.index(n)]; IX=mh.NAMES.index; O=Out(); NB=len(mh.NAMES)
ss=lambda a,b_,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b_-a),0,1))
def armt(P,s): a,e=J('uarm'+s),J('larm'+s); d=e-a; return np.where(np.sign(P[:,0])==np.sign(a[0]),((P-a)@d)/(d@d),-9)
def armd(P,W=None):
    f=np.full(len(P),-9.); aw=0 if W is None else W[:,[i for i,n in enumerate(mh.NAMES) if n[:4] in('uarm','larm','hand')]].sum(1)
    for s in 'LR':
        a,e=J('uarm'+s),J('larm'+s); d=e-a; t=armt(P,s); q=P-a-np.outer(np.clip(t,0,2),d); f=np.maximum(f,np.minimum(t,.36+(.112-np.linalg.norm(q,axis=1))*8))
    if W is not None: f=np.minimum(f,.36+(aw-.30)*2)
    return f
def foret(P,s): a,e=J('larm'+s),J('hand'+s); d=e-a; return np.where(np.sign(P[:,0])==np.sign(a[0]),((P-a)@d)/(d@d),-9)
# ---- 頭、脖子 ----
from cc import headto
import cc
A,T,h,_=headto('j1',b,.97,1.795,1.565,1.46); A['P'][:,2]+=.058-_; HP=A['P'].copy(); HT=T.copy(); tint=h['m']['tint']; print('膚色',tint)
reset(); 
hd=mesh('hd',HP,HT); from mathutils.bvhtree import BVHTree
bvh=BVHTree.FromPolygons([tuple(p) for p in HP],[tuple(map(int,t)) for t in HT])
Y,Z=A['P'][:,1],A['P'][:,2]; ycut=1.512+.10*np.clip(.02-Z,0,.06)
A,T,f=cut(A,T,A['P'][:,1]-(1.512+.25*np.clip(.02-A['P'][:,2],0,.08))); T=T[side(T,f)]; A,T=pick(A,T); P=A['P']
tb=ss(1.606,1.560,P[:,1])*ss(.115,.085,P[:,2]); W=np.zeros((len(P),NB)); W[:,IX('head')]=A['w'][:,0]; W[:,IX('neck')]=A['w'][:,1]; W[:,IX('spine3')]=A['w'][:,2]; W/=W.sum(1,keepdims=True)
O.add('head',P,T,W,A['uv'],'face',col=np.c_[tb,tb*0,tb*0+1,tb*0+1])
# 素體的脖子與胸口（領口裡看得到的皮膚）：接近頭模的地方貼到頭模表面
P,F,W,_=sub(b,'body',lambda V:(V[:,1]>1.24)&(V[:,1]<1.60)&(np.abs(V[:,0])<.15)); w=ss(1.470,1.512,P[:,1])
for i in range(len(P)):
    if w[i]>0:
        q=bvh.find_nearest(V(P[i])); P[i]+=(np.array(q[0])-P[i])*w[i]
o=obj('nk',P,F,W); mod(o,'SUBSURF',levels=1,render_levels=1); P,F,W=read(o); T=tri(F); w=ss(1.480,1.515,P[:,1])
for i in range(len(P)):
    if w[i]>0:
        q=bvh.find_nearest(V(P[i])); P[i]+=(np.array(q[0])-P[i])*w[i]
A,T,f=cut(dict(P=P,W=W),T,P[:,1]-(1.522+.25*np.clip(.02-P[:,2],0,.08))); T=T[~side(T,f)]; A,T=pick(A,T); O.add('neck',A['P'],T,A['W'],A['P'][:,:2],'skin',col=np.tile([1.,0,1,1],(len(A['P']),1)))
# ---- 長袍上身 ----
z=np.load('b/hero_top.npz'); A=dict(P=z['P'].astype(float),W=z['W']); T=z['T']; zB=-.012; _t=armd(A['P'],A['W']); A['P']=smooth(A['P'],T.tolist(),14,.6,1-ss(-.22,-.02,_t))
def xc(y): t=np.clip((y-1.10)/.435,-.2,1.3); return -.104+.176*t+.022*np.sin(np.pi*np.clip(t,0,1))   # 前襟的斜線（微彎）
def fr(P,s,off=0.): return s*P[:,0]-xc(P[:,1])+off*(1-.62*ss(1.40,1.525,P[:,1]))                                               # 前面：衣襟外側為正
def bk(P,off=0.): return 1.548-.10*np.maximum(0,np.abs(P[:,0])-.03)+off-P[:,1]                      # 後領
def fld(P,s,o1=0.,o2=0.):
    a=ss(-.012,.012,P[:,2]-zB); return fr(P,s,o1)*a+bk(P,o2)*(1-a)
P=A['P']; P0,T0=P.copy(),T.copy()
# 布摺：腰上收束的直摺、腋下放射摺、背心下垂的弧摺；先把肌肉線條抹掉、布往外鬆一點
def rid(p): return np.sqrt(np.cos(p/2)**2+.035)-.60
def wn(P,s,k): return np.sin(P@np.array([5.1,3.7,4.3])*k+s)+.6*np.sin(P@np.array([-7.3,6.1,5.7])*k+s*2.1)
def drapefold(P,T,lim):
    y=P[:,1]; torso=ss(.30,.02,armd(P,A['W'])); low=smooth(P,T.tolist(),70,.6,1-torso*ss(1.44,1.36,y)*ss(1.10,1.16,y)); N=vn(low,T); zc_=.0; th=np.arctan2(low[:,0],low[:,2]-.01)
    Q=low+N*((.010*torso*ss(1.46,1.40,y)+.017*np.exp(-((y-1.205)/.040)**2)*torso)*ss(1.145,1.175,y))[:,None]
    a1=.0135*np.exp(-np.maximum(y-1.180,0)/.075)*ss(1.150,1.175,y)*torso; h=a1*rid(th*21+1.5*np.sin(th*3+1)+.9*wn(P,1.,1.3)+(y-1.17)*6*np.sin(th*2))
    for s_ in (1,-1):
        Pa=np.array([s_*.185,1.345]); d=np.c_[low[:,0]*s_-.185,y-1.345]; r=np.hypot(*d.T); ph=np.arctan2(d[:,1],d[:,0]); f=np.where(low[:,2]>.0,0.,1.7); a2=.0115*ss(.015,.055,r)*ss(.25,.07,r)*torso*np.clip(1.1-np.abs(np.abs(ph)-2.45)/.95,0,1); h=h+a2*rid(ph*12+f+s_+r*9+.7*wn(P,2.+f,1.1))
    bk_=ss(-.02,-.07,low[:,2])*torso*ss(.165,.10,np.abs(low[:,0]))*ss(1.215,1.27,y)*ss(1.455,1.41,y); h=h+.0040*bk_*rid((y-2.6*low[:,0]**2)*78+1.3*wn(P,4.,.9))
    m=ss(.0,.030,lim)*ss(1.150,1.165,y); return Q*m[:,None]+P*(1-m)[:,None]+N*(h*m)[:,None],h*m,m
def curve(s,o1=0.,o2=0.):
    B,U,f=cut(dict(P=P0),T0,fld(P0,s,o1,o2)); q=B['P'][len(P0):]; q=q[(q[:,1]>1.09)&((q[:,2]>zB)|(np.abs(q[:,0])<.080))]; return q
c1,c2=curve(1),curve(-1); d1,d2=cKDTree(c1).query(P)[0],cKDTree(c2).query(P)[0]; _f1,_f2=np.sign(fld(P,1))*d1,np.sign(fld(P,-1))*d2; P,_h,_m=drapefold(P,T,np.minimum(np.abs(_f1-.026),np.abs(_f2-.026))-.030); A['P']=P; A['ao']=np.clip(1+_h*58,.36,1.08); N=vn(P,T)
g1,g2_=np.sign(fld(P,1))*d1,np.sign(fld(P,-1))*d2; A.update(N=N,g1=g1,g2=g2_)
bw=.052; iw=.030
def recut(A,T,key,lv): A,T,f=cut(A,T,A[key],lv); return A,T
for k in ('g1','g2'):
    for lv in (0.,bw): A,T=recut(A,T,k,lv)
# 袖口、腰的下緣切齊
A['tl']=armd(A['P'],A['W']); A,T,f=cut(A,T,A['tl'],.36); T=T[~side(T,f,.36)]; A,T,f=cut(A,T,A['P'][:,1],1.055); T=T[side(T,f,1.055)]
G1,G2=A['g1'][T].mean(1),A['g2'][T].mean(1); Zc=A['P'][T][:,:,2].mean(1); front=Zc>zB
L=G1>0; R=(~L)&(G2>0); back=~front; robe=(L&(G1>bw))|(R&(G2>bw)); 
bl_=L&(G1<=bw)&(front|(np.abs(A['P'][T][:,:,0].mean(1))<.125)&(A['P'][T][:,:,1].mean(1)>1.46)); br_=(R&(G2<=bw)|(back&(G2<=bw)&(G2>0)))&(front|(np.abs(A['P'][T][:,:,0].mean(1))<.125)&(A['P'][T][:,:,1].mean(1)>1.46))&~bl_
# 背後兩條領子會重疊：後面只看離領口的距離
db=np.minimum(np.abs(A['g1']),np.abs(A['g2'])); robe=(L|R)&~bl_&~br_
def uvrobe(P,W):
    a=np.arctan2(P[:,0],P[:,2]+.03); u=a*.15; v=P[:,1].copy(); 
    for s in 'LR':
        t=armt(P,s); m=t>.12; e=J('larm'+s)-J('uarm'+s); l=np.linalg.norm(e); q=P-J('uarm'+s)-np.outer(t,e); ang=np.arctan2(q[:,2],q[:,1]); u=np.where(m,ang*.07,u); v=np.where(m,-t*l+1.44,v)
    return np.c_[u,v]
tl=armd(A['P'],A['W']); k_=ss(-.12,.22,tl)
for s in 'LR':
    a,e=J('uarm'+s),J('larm'+s); d=e-a; t=armt(A['P'],s); q=A['P']-a-np.outer(np.clip(t,0,2),d); m=(t>0); l=np.linalg.norm(q,axis=1); A['P'][m]-=(q/np.maximum(l,1e-6)[:,None]*np.clip(l-.062+.020*ss(.19,.25,tl),0,.026+.040*ss(.19,.25,tl))[:,None]*k_[:,None])[m]
def part(sel): return pick(A,T[sel])
B,U=part(robe); O.add('robe',B['P'],U,B['W'],uvrobe(B['P'],B['W']),'robe',N=B['N'],col=np.c_[np.zeros((len(B['P']),3)),np.clip(B['ao'],0,1)])
from scipy.sparse.csgraph import minimum_spanning_tree
def order(c,s):   # 沿著領子的長度：後領中央＝0，往前往下變長
    q=np.unique(np.round(c,4),axis=0); q=q[np.argsort(-q[:,1])]; return q
def band(sel,key,s,name,mat,lo,hi,rise,down):
    B,U=part(sel); P_=B['P']; g=B[key]; v=np.clip((g-lo)/(hi-lo),0,1); prof=rise*(1-.25*np.abs(2*v-1)**4); 
    X=P_+B['N']*prof[:,None]; u=np.where(P_[:,2]>zB,1.535-P_[:,1]+.10*0+(.11),np.arctan2(np.abs(P_[:,0]),-(P_[:,2]-.02))*.072); C=dict(P=X,W=B['W'],uv=np.c_[u*s,v],N=B['N']); nrm=vn(X,U); C2,U2=wall(C,U,B['N'],0.,-(rise+down)); O.add(name,C2['P'],U2,C2['W'],C2['uv'],mat)
band(bl_,'g1',1,'collarL','trim',0,bw,.0045,.004); band(br_,'g2',-1,'collarR','trim',0,bw,.0030,.004)
# 白色內領：比外領往裡 3 公分
A2=dict(P=z['P'].astype(float),W=z['W']); T2=z['T']; P=A2['P']; A2['N']=N; e1,e2=curve(1,iw,iw*.55),curve(-1,iw,iw*.55)
f1,f2=fld(P,1,iw,iw*.55),fld(P,-1,iw,iw*.55); A2['g1']=np.sign(f1)*cKDTree(e1).query(P)[0]; A2['g2']=np.sign(f2)*cKDTree(e2).query(P)[0]
for k,lvs in (('g1',(0.,.045)),('g2',(0.,.045))):
    for lv in lvs: A2,T2=recut(A2,T2,k,lv)
G1,G2=A2['g1'][T2].mean(1),A2['g2'][T2].mean(1); yy=A2['P'][T2][:,:,1].mean(1); zz=A2['P'][T2][:,:,2].mean(1); xx=np.abs(A2['P'][T2][:,:,0].mean(1)); fz=(zz>zB)|(xx<.085)
A_,T_=A,T; A,T=A2,T2
band((G1>0)&(G1<.045)&fz&(yy>1.10),'g1',1,'innerL','white',0,.045,-.0015,.004); band((G1<=0)&(G2>0)&(G2<.045)&fz&(yy>1.10),'g2',-1,'innerR','white',0,.045,-.0035,.004)
A,T=A_,T_
# ---- 腰封 ----
yb=1.100; X=z['P'][(np.abs(z['P'][:,1]-yb)<.055)&(np.abs(z['P'][:,0])<.24)]; zc=(X[:,2].max()+X[:,2].min())/2; NA=96; th=np.arange(NA)/NA*2*np.pi; ang=np.arctan2(X[:,0],X[:,2]-zc); rad=np.hypot(X[:,0],X[:,2]-zc); r=np.array([np.percentile(rad[np.abs((ang-t+np.pi)%(2*np.pi)-np.pi)<.08],92) for t in th])
for _ in range(6): r=(np.roll(r,1)+2*r+np.roll(r,-1))/4
sW=z['W'][(np.abs(z['P'][:,1]-yb)<.02)&(np.abs(z['P'][:,0])<.2)].mean(0); sW/=sW.sum(); print('腰',r.min().round(3),r.max().round(3),'zc',round(zc,3),{mh.NAMES[i]:round(float(x),2) for i,x in enumerate(sW) if x>.02})
def ring(name,mat,prof,y0,closed=False,vs=1.,NAk=1):
    """prof：[(往外, 高度)...] 繞腰一圈"""
    n=len(prof); Q=[];UV=[]
    for i in range(NA+1):
        t=th[i%NA]; 
        for k,(o_,y) in enumerate(prof): R_=r[i%NA]+o_; Q.append([np.sin(t)*R_,y0+y,zc+np.cos(t)*R_]); UV.append([i/NA*np.sum(r)*2*np.pi/NA,k/(n-1)*vs])
    F=[]; 
    for i in range(NA):
        for k in range(n-1): a=i*n+k; F.append([a,a+n,a+n+1,a+1])
    Q=np.array(Q); O.add(name,Q,tri(F),np.tile(sW,(len(Q),1)),UV,mat); return Q
H=.058; ring('belt','brocade',[(-.004,-H-.003),(.006,-H-.001),(.0085,-H+.006),(.0095,-H/2),(.0095,0),(.0095,H/2),(.0085,H-.006),(.006,H+.001),(-.004,H+.003)],yb)
for y in (-H,H): c=[(.0085+.0045*np.cos(a),y+.0045*np.sin(a)) for a in np.linspace(0,2*np.pi,9)]; ring('pipe','silver',c,yb)
ring('strap','leather',[(.0085,-.017),(.0125,-.016),(.0135,-.010),(.0135,.010),(.0125,.016),(.0085,.017)],yb)
waist=dict(r=r,zc=zc,yb=yb,H=H,sW=sW)
# 腰帶上的金屬牌與玉
def box(w,h_,d,bev=.35,n=5):
    a=np.linspace(-1,1,n); Q=[];F=[]
    for j in range(n):
        for i in range(n): u,v=a[i],a[j]; e=max(abs(u),abs(v)); Q.append([u*w/2,v*h_/2,d*(1-max(0,(e-.6)/.4)**2*bev)])
    for j in range(n-1):
        for i in range(n-1): p=j*n+i; F.append([p,p+1,p+n+1,p+n])
    rim=[i for i in range(n)]+[j*n+n-1 for j in range(1,n)]+[(n-1)*n+i for i in range(n-2,-1,-1)]+[j*n for j in range(n-2,0,-1)]; m=len(Q); 
    for i in rim: Q.append([Q[i][0],Q[i][1],-.002])
    for k in range(len(rim)): k2=(k+1)%len(rim); F.append([m+k,m+k2,rim[k2],rim[k]])
    return np.array(Q),F
def place(Q,t,y,out): 
    R_=np.interp(t%(2*np.pi),np.r_[th,2*np.pi],np.r_[r,r[0]])+out; e=.02; R2=np.interp((t+e)%(2*np.pi),np.r_[th,2*np.pi],np.r_[r,r[0]])+out; p=np.array([np.sin(t)*R_,yb+y,zc+np.cos(t)*R_]); p2=np.array([np.sin(t+e)*R2,yb+y,zc+np.cos(t+e)*R2]); ex=(p2-p)/np.linalg.norm(p2-p); ey=np.array([0,1,0]); ez=np.cross(ex,ey); return p+Q@np.array([ex,ey,ez])
MQ,MT,k=[],[],0; JQ,JT,kj=[],[],0
def dome(rx,ry,rz,n=10,m=5):
    Q=[[0,0,rz]];F=[]
    for j in range(1,m+1):
        a=j/m*np.pi/2
        for i in range(n): t=i/n*2*np.pi; Q.append([np.sin(a)*np.cos(t)*rx,np.sin(a)*np.sin(t)*ry,np.cos(a)*rz])
    for i in range(n): F.append([0,1+i,1+(i+1)%n])
    for j in range(m-1):
        for i in range(n): a=1+j*n+i; b_=1+j*n+(i+1)%n; F.append([a,a+n,b_+n,b_])
    return np.array(Q),F
for i,t in enumerate((-1.25,-.92,-.62,-.32,0,.32,.62,.92,1.25)):
    big=i==4; Q,F=box(.062 if big else .034,.050 if big else .036,.0075 if big else .005,n=7 if big else 5); Q=place(Q,t,0,.0135); MQ.append(Q); MT.append(tri(F)+k); k+=len(Q); Q,F=dome(.019 if big else .008,.015 if big else .008,.006 if big else .0045,16 if big else 10); Q=place(Q,t,0,.0135+(.0068 if big else .0045)); JQ.append(Q); JT.append(tri(F)+kj); kj+=len(Q)
O.add('plaque',np.concatenate(MQ),np.concatenate(MT),np.tile(sW,(k,1)),np.concatenate(MQ)[:,:2],'silver'); O.add('jade',np.concatenate(JQ),np.concatenate(JT),np.tile(sW,(kj,1)),np.concatenate(JQ)[:,:2],'jade')
# ---- 手 ----
def keep(V): t=np.maximum(foret(V,'L'),foret(V,'R')); return t>.80
P,F,W,_=sub(b,'body',keep); o=obj('hand',P,F,W); P,F,W=read(o); T_h=tri(F); O.add('hands',P,T_h,W,P[:,:2],'skin',col=np.tile([1.,0,1,1],(len(P),1)))
# ---- 內袖（白）與護腕（皮革） ----
P,F,W,_=sub(b,'helper-tights',lambda V:(np.maximum(foret(V,'L'),foret(V,'R'))>-.12)&(np.abs(V[:,0])>.30)); N_=vnormal(P,F); o=obj('fa',P+N_*.0035,F,W); mod(o,'SUBSURF',levels=1,render_levels=1); P,F,W=read(o); T_f=tri(F); N_=vn(P,T_f); t=np.maximum(foret(P,'L'),foret(P,'R')); rng=np.random.default_rng(3)
fold=-.009+.0022*np.sin(t*42+3*np.sin(np.arctan2(N_[:,1],N_[:,2])*2)+P[:,0]*9)*ss(.30,.18,t); A=dict(P=P+N_*fold[:,None],W=W,N=N_,t=t); a_=np.arctan2(N_[:,1],N_[:,2]); A['uv']=np.c_[a_*.05,t*.26]
A,T_f,f=cut(A,T_f,A['t'],.27); s_=side(T_f,f,.27); B,U=pick(A,T_f[~s_]); O.add('insleeve',B['P'],U,B['W'],B['uv'],'white')
B,U=pick(A,T_f[s_]); B,U,f=cut(B,U,B['t'],1.0); U=U[~side(U,f,1.0)]; B,U=pick(B,U); tt=B['t']; e=np.minimum((tt-.27)*.265,(1.0-tt)*.265); B['P']=B['P']+B['N']*(.0045+.0020*ss(.006,.002,e)+.0012*ss(.0,.6,np.sin(tt*60)*ss(.03,.04,e)))[:,None]; C,U2=wall(B,U,B['N'],0,-.007); O.add('bracer',C['P'],U2,C['W'],C['uv'],'leather')
# ---- 褲子、靴子 ----
P,F,W,_=sub(b,'helper-tights',lambda V:(V[:,1]<1.08)&(V[:,1]>.30)&(np.abs(V[:,0])<.30)); N_=vnormal(P,F); o=obj('tr',P+N_*.010,F,W); mod(o,'SUBSURF',levels=2,render_levels=2); P,F,W=read(o); T_=tri(F); N_=vn(P,T_); y=P[:,1]; an=np.arctan2(N_[:,0],N_[:,2]); bag=.007*np.exp(-((y-.42)/.10)**2)-.012*ss(.60,.76,y)-.022*ss(.385,.360,y); fo=legfold(P,an,.75,.46)*ss(.37,.40,y); P2=P+N_*(bag+fo)[:,None]; O.add('trousers',P2,T_,W,np.c_[an*.08,y],'trouser',N=vn(P2,T_),col=np.c_[np.zeros((len(P),3)),np.clip(1+fo*60,.35,1)])
P,F,W,_=sub(b,'helper-tights',lambda V:(V[:,1]<.42)&(np.abs(V[:,0])<.35)); N_=vnormal(P,F); o=obj('bt',P+N_*.008,F,W); mod(o,'SUBSURF',levels=1,render_levels=1); P,F,W=read(o); T_=tri(F); P=smooth(P,F,10,.5) if False else P
N_=vn(P,T_); y=P[:,1]; foot=ss(.10,.05,y); P[:,1]=np.maximum(P[:,1],.018+.0*y); 
tz=np.clip((P[:,2]-.12)/.10,0,1); P[:,1]+=.012*tz**2; wr=.0022*np.sin(y*150+1.5*np.sin(np.arctan2(N_[:,0],N_[:,2])*3))*np.exp(-((y-.13)/.05)**2); P=P+N_*wr[:,None]; A=dict(P=P,W=W,N=N_); A,T_,f=cut(A,T_,A['P'][:,1],.375); T_=T_[~side(T_,f,.375)]; A,T_=pick(A,T_); cu=ss(.335,.345,A['P'][:,1]); A['P']=A['P']+A['N']*(.0035*cu)[:,None]; a_=np.arctan2(A['N'][:,0],A['N'][:,2]); A['uv']=np.c_[a_*.06,A['P'][:,1]]; C,U2=wall(A,T_,A['N'],0,-.007); O.add('boots',C['P'],U2,C['W'],C['uv'],'boot')
# 鞋底：腳印外框往外一點、兩公分厚
from scipy.spatial import ConvexHull
for s in 'LR':
    m=(A['P'][:,1]<.05)&(np.sign(A['P'][:,0])==(1 if s=='L' else -1)); q=A['P'][m][:,[0,2]]; hu=q[ConvexHull(q).vertices]; c=hu.mean(0); an=np.arctan2(*(hu-c).T); 
    # 以支撐函數近似：方向上的最大投影 → 再內縮成外框
    n=40; per=np.r_[hu,hu[:1]]; L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(per,axis=0),axis=1))]; tt=np.linspace(0,L_[-1],n,endpoint=False); ol=np.c_[np.interp(tt,L_,per[:,0]),np.interp(tt,L_,per[:,1])]
    for _ in range(3): ol=(np.roll(ol,1,0)+2*ol+np.roll(ol,-1,0))/4
    nr=np.roll(ol,-1,0)-np.roll(ol,1,0); nr=np.c_[nr[:,1],-nr[:,0]]; nr/=np.linalg.norm(nr,axis=1,keepdims=True); nr*=np.sign(((ol-c)*nr).sum(1).mean()); Q=[];rows=[(.004,.026),(.007,.022),(.007,.004),(.003,0)]
    for o_,y_ in rows:
        e=ol+nr*o_; lift=.012*np.clip((e[:,1]-.12)/.10,0,1)**2; Q+=[[x,y_+l,z_] for (x,z_),l in zip(e,lift)]
    F=[[r_*n+i,r_*n+(i+1)%n,(r_+1)*n+(i+1)%n,(r_+1)*n+i] for r_ in range(3) for i in range(n)]; Q+=[[c[0],0,c[1]],[c[0],.026,c[1]]]; F+=[[3*n+(i+1)%n,3*n+i,4*n] for i in range(n)]+[[i,(i+1)%n,4*n+1] for i in range(n)]; Q=np.array(Q); 
    if ((ol[1]-ol[0])[0]*(c-ol[0])[1]-(ol[1]-ol[0])[1]*(c-ol[0])[0])<0: F=[f_[::-1] for f_ in F]
    W=np.zeros((len(Q),NB)); w=ss(J('toe'+s)[2]-.03,J('toe'+s)[2]+.03,Q[:,2]); W[:,IX('foot'+s)]=1-w; W[:,IX('toe'+s)]=w; O.add('sole'+s,Q,tri(F),W,Q[:,[0,2]],'sole')
pickle.dump(dict(parts=O.parts,jp=jp,par=b['par'],names=mh.NAMES,extra=dict(face=dict(k=h['k'],y=h['sy'],z=.058,f=h['face']['f'],lid=h['face']['lid'])),waist=waist,HP=HP,HT=HT,tint=tint),open('b/hero3.pkl','wb'))
