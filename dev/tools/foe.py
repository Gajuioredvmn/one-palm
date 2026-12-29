"""對手：j3 頭模、壯漢、無袖短打、毛領斗篷、護腕、大刀"""
from garment import *; from cc import *; import pickle,sys
import os
WHO=os.environ.get('WHO','foe'); PM='macrodetails/'
CFG=dict(foe=dict(hd='j3',s=1.,cloak=1,fur=1,band=1,beard=1,bun=1),
 f1=dict(hd='j7',s=.955,cloak=0,fur=0,band=1,beard=0,bun=1,blade=(.80,.90),body=[(PM+'asian-male-young',1),(PM+'universal-male-young-averagemuscle-minweight',.45),(PM+'universal-male-young-averagemuscle-averageweight',.55),(PM+'proportions/male-young-averagemuscle-averageweight-idealproportions',.4),(PM+'height/male-young-averagemuscle-averageweight-maxheight',.25)]),
 f2=dict(hd='h10',s=.985,cloak=0,fur=0,band=0,beard=1,bun=1,blade=(1.0,1.),body=[(PM+'asian-male-young',1),(PM+'universal-male-young-averagemuscle-maxweight',.70),(PM+'universal-male-young-maxmuscle-maxweight',.30),(PM+'height/male-young-maxmuscle-averageweight-maxheight',.2)]),
 f3=dict(hd='j10',s=1.045,cloak=1,fur=1,band=0,beard=0,bun=0,blade=(1.5,1.12),rings=9,body=[(PM+'asian-male-young',1),(PM+'universal-male-young-maxmuscle-averageweight',.35),(PM+'universal-male-young-maxmuscle-maxweight',.65),(PM+'proportions/male-young-maxmuscle-averageweight-idealproportions',.4),(PM+'height/male-young-maxmuscle-averageweight-maxheight',.2)]))[WHO]
b=mh.build(CFG['body'],1.86) if 'body' in CFG else mh.foe(); jp=b['jp']; J=lambda n:jp[mh.NAMES.index(n)]; IX=mh.NAMES.index; O=Out(); NB=len(mh.NAMES)+1; rng=np.random.default_rng(11)
ss=lambda a,b_,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b_-a),0,1))
def pad(W): return np.c_[W,np.zeros((len(W),NB-W.shape[1]))] if W.shape[1]<NB else W
_add=O.add; O.add=lambda n,P,T,W,uv,m,**k:_add(n,P,T,pad(np.asarray(W)),uv,m,**k)
def armt(P,s): a,e=J('uarm'+s),J('larm'+s); d=e-a; return np.where(np.sign(P[:,0])==np.sign(a[0]),((P-a)@d)/(d@d),-9)
def foret(P,s): a,e=J('larm'+s),J('hand'+s); d=e-a; return np.where(np.sign(P[:,0])==np.sign(a[0]),((P-a)@d)/(d@d),-9)
def armd(P,W=None):
    f=np.full(len(P),-9.); aw=0 if W is None else W[:,[i for i,n in enumerate(mh.NAMES) if n[:4] in('uarm','larm','hand')]].sum(1)
    for s in 'LR':
        a,e=J('uarm'+s),J('larm'+s); d=e-a; t=armt(P,s); q=P-a-np.outer(np.clip(t,0,2),d); f=np.maximum(f,np.minimum(t,.36+(.130-np.linalg.norm(q,axis=1))*8))
    if W is not None: f=np.minimum(f,.36+(aw-.30)*2)
    return f
if 'sim' in sys.argv:
    reset(); P,F,W,_=sub(b,'helper-tights',lambda V:V[:,1]>.70); col=mesh('col',P-vnormal(P,F)*.002,F)
    P,F,W,_=sub(b,'helper-tights',lambda V:(V[:,1]>.98)&(V[:,1]<1.68)&(np.maximum(armt(V,'L'),armt(V,'R'))<.8)); N=vnormal(P,F); P=smooth(P+N*.014,F,3,.5); o=obj('top',P,F,W); mod(o,'SUBSURF',levels=2,render_levels=2); P,F,W=read(o); Y=P[:,1]
    pin=np.clip((1.165-Y)/.02,0,1); pin=np.maximum(pin,np.clip((Y-1.60)/.02,0,1)); 
    for s in 'LR': t=armt(P,s); pin=np.maximum(pin,np.where(t>-5,np.clip((t-.45)/.08,0,1),0))
    drape(o,col,pin,frames=36,grow=.08,bend=.05,mass=.35); P,F,W=read(o); np.savez(f'b/{WHO}_top.npz',P=P,T=tri(F),W=W); print('模擬好了',len(P)); sys.exit()
A,T,h,_=headto(CFG['hd'],b,1.0,1.862,1.62,1.50); A['P'][:,2]+=.060-_; HP=A['P'].copy(); HT=T.copy(); tint=h['m']['tint']; print('膚色',tint)
from mathutils.bvhtree import BVHTree
reset(); bvh=BVHTree.FromPolygons([tuple(p) for p in HP],[tuple(map(int,t)) for t in HT])
cl=lambda P,y0:y0+.25*np.clip(.02-P[:,2],0,.08)
A,T,f=cut(A,T,A['P'][:,1]-cl(A['P'],1.572)); T=T[side(T,f)]; A,T=pick(A,T); P=A['P']; tb=ss(1.660,1.618,P[:,1])*ss(.125,.095,P[:,2]); W=np.zeros((len(P),NB)); W[:,IX('head')]=A['w'][:,0]; W[:,IX('neck')]=A['w'][:,1]; W[:,IX('spine3')]=A['w'][:,2]; W/=W.sum(1,keepdims=True); O.add('head',P,T,W,A['uv'],'face',col=np.c_[tb,tb*0,tb*0+1,tb*0+1])
# 身體皮膚：胸口＋整條手臂
P,F,W,_=sub(b,'body',lambda V:((V[:,1]>1.20)&(V[:,1]<1.67)&(np.abs(V[:,0])<.60))&((np.maximum(armt(V,'L'),armt(V,'R'))>-.6)|(V[:,2]>-.02)|(V[:,1]>1.5))); w=ss(1.520,1.565,P[:,1])*(np.abs(P[:,0])<.16)
for i in np.where(w>0)[0]: q=bvh.find_nearest(V(P[i])); P[i]+=(np.array(q[0])-P[i])*w[i]
o=obj('nk',P,F,W); mod(o,'SUBSURF',levels=1,render_levels=1); P,F,W=read(o); T=tri(F); w=ss(1.535,1.572,P[:,1])*(np.abs(P[:,0])<.16)
for i in np.where(w>0)[0]: q=bvh.find_nearest(V(P[i])); P[i]+=(np.array(q[0])-P[i])*w[i]
f=np.where(np.abs(P[:,0])<.16,P[:,1]-cl(P,1.584),-1); A,T,f=cut(dict(P=P,W=W),T,f); T=T[~side(T,f)]; A,T=pick(A,T); N=vn(A['P'],T); 
# 凹的地方暗一點（肌肉線條）
def cav(P,F,k=14): S_=smooth(P,F,k,.6); n=vn(P,np.array(F)); return ((S_-P)*n).sum(1)
c=cav(A['P'],T.tolist()); ao=np.clip(1-c*90,.55,1.12)/1.12; O.add('skin',A['P'],T,A['W'],A['P'][:,:2],'skin',col=np.c_[ao*0+1,ao*0+.35,ao,ao*0+1])
P,F,W,_=sub(b,'body',lambda V:np.maximum(foret(V,'L'),foret(V,'R'))>.85); O.add('hands',P,tri(F),W,P[:,:2],'skin',col=np.tile([1.,.5,1,1],(len(P),1)))
# ---- 無袖短打 ----
z=np.load(f'b/{WHO}_top.npz'); A=dict(P=z['P'].astype(float),W=z['W']); T=z['T']; zB=-.012
def xc(y): t=np.clip((y-1.12)/.45,-.2,1.3); return -.095+.185*t+.028*np.sin(np.pi*np.clip(t,0,1))
def fr(P,s): return s*P[:,0]-xc(P[:,1])
def bk(P): return 1.590-.12*np.maximum(0,np.abs(P[:,0])-.03)-P[:,1]
def fld(P,s): a=ss(-.012,.012,P[:,2]-zB); return fr(P,s)*a+bk(P)*(1-a)
P0,T0=A['P'].copy(),T.copy()
def curve(s): B,U,f=cut(dict(P=P0),T0,fld(P0,s)); q=B['P'][len(P0):]; return q[(q[:,1]>1.10)&((q[:,2]>zB)|(np.abs(q[:,0])<.09))]
N=vn(P0,T0); A['N']=N; A['g1']=np.sign(fld(P0,1))*cKDTree(curve(1)).query(P0)[0]; A['g2']=np.sign(fld(P0,-1))*cKDTree(curve(-1)).query(P0)[0]; A['tl']=armd(P0,A['W']); bw=.045
for k in ('g1','g2'):
    for lv in (0.,bw): A,T,_f=cut(A,T,A[k],lv)
lvS=.05
for lv in (lvS-.12,lvS): A,T,_f=cut(A,T,A['tl'],lv)
T=T[A['tl'][T].mean(1)<lvS]; A,T,f=cut(A,T,A['P'][:,1],1.075); T=T[side(T,f,1.075)]; G1,G2,TL=A['g1'][T].mean(1),A['g2'][T].mean(1),A['tl'][T].mean(1); M_=A['P'][T].mean(1); front=M_[:,2]>zB; ok=front|(np.abs(M_[:,0])<.13)&(M_[:,1]>1.50); L=G1>0; R=(~L)&(G2>0); bl_=L&(G1<=bw)&ok; br_=((R&(G2<=bw))|(~front&(G2<=bw)&(G2>0)))&ok&~bl_; hole=TL>lvS-.12; robe=(L|R)&~bl_&~br_
def uvr(P): 
    u=np.arctan2(P[:,0],P[:,2]+.03)*.17; return np.c_[u,P[:,1]]
def put(sel,name,mat,rise,down=.005,uv=None):
    B,U=pick(A,T[sel]); X=B['P']+B['N']*rise; C=dict(P=X,W=B['W'],uv=uvr(B['P']) if uv is None else uv(B),N=B['N']); C2,U2=wall(C,U,B['N'],0,-(rise+down)) if rise else (C,U); O.add(name,C2['P'],U2,C2['W'],C2['uv'],mat)
put(robe&~hole,'vest','vest',0); put(bl_,'cL','leather',.0055,uv=lambda B:np.c_[B['P'][:,1],B['g1']]); put(br_,'cR','leather',.004,uv=lambda B:np.c_[B['P'][:,1],B['g2']]); put(hole&(robe),'armh','leather',.0035)
# ---- 腰帶 ----
yb=1.125; X=z['P'][(np.abs(z['P'][:,1]-yb)<.055)&(np.abs(z["P"][:,0])<(.26 if WHO in("foe","f1") else .36))]; zc=(X[:,2].max()+X[:,2].min())/2; NA=80; th=np.arange(NA)/NA*2*np.pi; ang=np.arctan2(X[:,0],X[:,2]-zc); rad=np.hypot(X[:,0],X[:,2]-zc); gapf=lambda t:next(q for w_ in (.09,.14,.2,.3,.5,.9,3.2) for q in [rad[np.abs((ang-t+np.pi)%(2*np.pi)-np.pi)<w_]] if len(q)>2); r=np.array([np.percentile(gapf(t),92) for t in th])
for _ in range(6): r=(np.roll(r,1)+2*r+np.roll(r,-1))/4
sW=z['W'][(np.abs(z['P'][:,1]-yb)<.02)&(np.abs(z['P'][:,0])<.2)].mean(0); sW/=sW.sum(); sW=np.r_[sW,0]; print('腰',r.min().round(3),r.max().round(3),round(zc,3))
def ring(name,mat,prof,y0,wob=0):
    n=len(prof); Q=[];UV=[]
    for i in range(NA+1):
        t=th[i%NA]
        for k,(o_,y) in enumerate(prof): R_=r[i%NA]+o_+wob*np.sin(y*260+3*np.sin(t*2))*.0018; yy=y+wob*.004*np.sin(t*3+k); Q.append([np.sin(t)*R_,y0+yy,zc+np.cos(t)*R_]); UV.append([i/NA*np.sum(r)*2*np.pi/NA,y])
    F=[[i*n+k,(i+1)*n+k,(i+1)*n+k+1,i*n+k+1] for i in range(NA) for k in range(n-1)]; Q=np.array(Q); O.add(name,Q,tri(F),np.tile(sW,(len(Q),1)),UV,mat)
H=.072; ys=np.linspace(-H,H,15); ring('sashw','sash',[(-.004,-H-.004)]+[(.010+.003*np.cos(y/H*1.4),y) for y in ys]+[(-.004,H+.004)],yb,1)
ring('belt','leather',[(.010,-.028),(.0175,-.027),(.0190,-.020),(.0190,.020),(.0175,.027),(.010,.028)],yb+.004); 
for y in (-.022,.022): c=[(.0190+.0018*np.cos(a),y+.0018*np.sin(a)) for a in np.linspace(0,2*np.pi,7)]; ring('stitch','cord',c,yb+.004)
def place(Q,t,y,out): 
    f_=lambda q:np.interp(q%(2*np.pi),np.r_[th,2*np.pi],np.r_[r,r[0]])+out; e=.02; p=np.array([np.sin(t)*f_(t),yb+.004+y,zc+np.cos(t)*f_(t)]); p2=np.array([np.sin(t+e)*f_(t+e),yb+.004+y,zc+np.cos(t+e)*f_(t+e)]); ex=(p2-p)/np.linalg.norm(p2-p); ey=np.array([0,1.,0]); return p+Q@np.array([ex,ey,np.cross(ex,ey)])
def dome(rx,ry,rz,n=10,m=4):
    Q=[[0,0,rz]];F=[]
    for j in range(1,m+1):
        a=j/m*np.pi/2; Q+=[[np.sin(a)*np.cos(i/n*2*np.pi)*rx,np.sin(a)*np.sin(i/n*2*np.pi)*ry,np.cos(a)*rz] for i in range(n)]
    F=[[0,1+i,1+(i+1)%n] for i in range(n)]+[[1+j*n+i,1+j*n+i+n,1+j*n+(i+1)%n+n,1+j*n+(i+1)%n] for j in range(m-1) for i in range(n)]; return np.array(Q),F
Q_,T_,k=[],[],0
for t in np.linspace(-2.7,2.7,19):
    if abs(t)<.25: continue
    Q,F=dome(.008,.008,.005,8,3); Q=place(Q,t,0,.0190); Q_.append(Q); T_.append(tri(F)+k); k+=len(Q)
# 獸面圓牌：同心圓＋放射凸紋
n,m=40,9; Q=[];F=[]
for j in range(m):
    for i in range(n): a=i/n*2*np.pi; u=j/(m-1); hh=[.0095,.0105,.0085,.0070,.0092,.0078,.0082,.0062,-.004][j]+(.0014*np.cos(a*8) if 3<=j<=5 else 0); Q.append([np.cos(a)*.040*u,np.sin(a)*.036*u,hh])
F=[[j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n] for j in range(m-1) for i in range(n)]; Q=place(np.array(Q),0,0,.0190); Q_.append(Q); T_.append(tri(F)+k); k+=len(Q); O.add('studs',np.concatenate(Q_),np.concatenate(T_),np.tile(sW,(k,1)),np.concatenate(Q_)[:,:2],'iron')
# ---- 護腕（皮革＋鐵片）、綁手 ----
P,F,W,_=sub(b,'helper-tights',lambda V:(np.maximum(foret(V,'L'),foret(V,'R'))>.02)&(np.abs(V[:,0])>.30)); N_=vnormal(P,F); o=obj('fa',P+N_*.004,F,W); mod(o,'SUBSURF',levels=1,render_levels=1); P,F,W=read(o); T_f=tri(F); N_=vn(P,T_f); t=np.maximum(foret(P,'L'),foret(P,'R')); a_=np.arctan2(N_[:,1],N_[:,2]); A2=dict(P=P,W=W,N=N_,t=t,uv=np.c_[a_*.055,t*.27]); 
for lv in (.22,1.0): A2,T_f,f=cut(A2,T_f,A2['t'],lv)
tt=A2['t'][T_f].mean(1); T_f=T_f[(tt>.22)&(tt<1.0)]; A2,T_f=pick(A2,T_f); t=A2['t']; e=np.minimum(t-.22,1.0-t)*.27; A2['P']=A2['P']+A2['N']*(.004+.0030*ss(.008,.003,e)+.0016*(np.sin(t*2*np.pi*5)>.72))[:,None]; C,U2=wall(A2,T_f,A2['N'],0,-.008); O.add('bracer',C['P'],U2,C['W'],C['uv'],'leather')
# 護腕外側的鐵片：沿前臂三片
for s in 'LR':
    a,w=J('larm'+s),J('hand'+s); d=(w-a)/np.linalg.norm(w-a); L_=np.linalg.norm(w-a); out=np.array([0,1.,0])+np.array([np.sign(a[0])*.55,0,-.1]); out-=d*(out@d); out/=np.linalg.norm(out); sd=np.cross(d,out); Bv=BVHTree.FromPolygons([tuple(p) for p in A2['P']],[tuple(map(int,t_)) for t_ in T_f]); nI=IX('larmT'+s)
    for q,(l0,l1) in enumerate(((.27,.48),(.50,.71),(.73,.92))):
        Q=[];nu,nv=9,5
        for j in range(nv):
            for i in range(nu):
                u=i/(nu-1)*2-1; v=j/(nv-1); wd_=.98 if q<2 else .9; an=u*.82*wd_*(1-.12*(v-.5)**2*4); c=a+d*L_*(l0+(l1-l0)*(v if abs(u)<.99 else v)); dr=out*np.cos(an)+sd*np.sin(an); hit=Bv.ray_cast(V(c+dr*.2),V(-dr)); p=np.array(hit[0]) if hit[0] is not None else c+dr*.05; Q.append(p+dr*(.0045+.003*(1-abs(u)**4)*(1-abs(2*v-1)**6)))
        F=[[j*nu+i,j*nu+i+1,(j+1)*nu+i+1,(j+1)*nu+i] for j in range(nv-1) for i in range(nu-1)]; Q=np.array(Q); T3=tri(F); N3=vn(Q,T3); T3=T3 if (N3@out).mean()>0 else T3[:,::-1]; N3=vn(Q,T3); C,U2=wall(dict(P=Q),T3,N3,0,-.007); W3=np.zeros((len(C['P']),NB)); W3[:,nI]=ss(.1,.6,((C['P']-a)@d)/L_); W3[:,IX('larm'+s)]=1-W3[:,nI]; O.add('plate',C['P'],U2,W3,C['P'][:,[2,1]],'iron')
# ---- 褲子、綁腿、靴 ----
P,F,W,_=sub(b,'helper-tights',lambda V:(V[:,1]<1.10)&(V[:,1]>.28)&(np.abs(V[:,0])<.32)); N_=vnormal(P,F); o=obj('tr',P+N_*.010,F,W); mod(o,'SUBSURF',levels=2,render_levels=2); P,F,W=read(o); T_=tri(F); N_=vn(P,T_); y=P[:,1]; an=np.arctan2(N_[:,0],N_[:,2]); bag=.040*np.exp(-((y-.47)/.10)**2)*ss(.375,.43,y)+.010*np.exp(-((y-.70)/.15)**2)-.026*ss(.395,.372,y); fo=legfold(P,an,1.35,.50)*ss(.375,.41,y); P2=P+N_*(bag+fo)[:,None]; O.add('trousers',P2,T_,W,np.c_[an*.09,y],'trouser',N=vn(P2,T_),col=np.c_[np.zeros((len(P),3)),np.clip(1+fo*42,.35,1)])
P,F,W,_=sub(b,'helper-tights',lambda V:(V[:,1]<.45)&(np.abs(V[:,0])<.36)); N_=vnormal(P,F); o=obj('bt',P+N_*.009,F,W); mod(o,'SUBSURF',levels=1,render_levels=1); P,F,W=read(o); T_=tri(F); N_=vn(P,T_); P[:,1]=np.maximum(P[:,1],.020); P[:,1]+=.010*np.clip((P[:,2]-.13)/.10,0,1)**2; A3=dict(P=P,W=W,N=N_); 
for lv in (.135,.385): A3,T_,f=cut(A3,T_,A3['P'][:,1],lv)
ym=A3['P'][T_][:,:,1].mean(1); an=np.arctan2(A3['N'][:,0],A3['N'][:,2]); A3['uv']=np.c_[an*.065,A3['P'][:,1]]
B,U=pick(A3,T_[ym<.135]); C,U2=wall(B,U,B['N'],0,-.004); O.add('boots',C['P'],U2,C['W'],C['uv'],'boot')
B,U=pick(A3,T_[(ym>.135)&(ym<.385)]); y=B['P'][:,1]; an=np.arctan2(B['N'][:,0],B['N'][:,2]); sp=((y-.135)/.040+an/(2*np.pi))%1; B['P']=B['P']+B['N']*(.004+.0045*(1-sp))[:,None]; C,U2=wall(B,U,B['N'],0,-.008); O.add('wraps',C['P'],U2,C['W'],np.c_[C['uv'][:,0],C['P'][:,1]],'coat')
from scipy.spatial import ConvexHull
B0=pick(A3,T_[ym<.135])[0]
for s in 'LR':
    m=(B0['P'][:,1]<.05)&(np.sign(B0['P'][:,0])==(1 if s=='L' else -1)); q=B0['P'][m][:,[0,2]]; hu=q[ConvexHull(q).vertices]; c=hu.mean(0); n=36; per=np.r_[hu,hu[:1]]; L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(per,axis=0),axis=1))]; tt=np.linspace(0,L_[-1],n,endpoint=False); ol=np.c_[np.interp(tt,L_,per[:,0]),np.interp(tt,L_,per[:,1])]
    for _ in range(3): ol=(np.roll(ol,1,0)+2*ol+np.roll(ol,-1,0))/4
    nr=np.roll(ol,-1,0)-np.roll(ol,1,0); nr=np.c_[nr[:,1],-nr[:,0]]; nr/=np.linalg.norm(nr,axis=1,keepdims=True); nr*=np.sign(((ol-c)*nr).sum(1).mean()); Q=[]
    for o_,y_ in ((.004,.026),(.006,.022),(.006,.004),(.003,0)): e=ol+nr*o_; Q+=[[x,y_+.010*np.clip((z_-.13)/.10,0,1)**2,z_] for x,z_ in e]
    F=[[r_*n+i,r_*n+(i+1)%n,(r_+1)*n+(i+1)%n,(r_+1)*n+i] for r_ in range(3) for i in range(n)]; Q+=[[c[0],0,c[1]],[c[0],.026,c[1]]]; F+=[[3*n+(i+1)%n,3*n+i,4*n] for i in range(n)]+[[i,(i+1)%n,4*n+1] for i in range(n)]; Q=np.array(Q); W4=np.zeros((len(Q),NB)); w=ss(J('toe'+s)[2]-.03,J('toe'+s)[2]+.03,Q[:,2]); W4[:,IX('foot'+s)]=1-w; W4[:,IX('toe'+s)]=w; O.add('sole',Q,tri(F),W4,Q[:,[0,2]],'leather')
# ---- 胸前斜背的皮帶（掛刀鞘用） ----
bv=BVHTree.FromPolygons([tuple(p) for p in z['P']],[tuple(map(int,t)) for t in T0]); pth=[]
for q in np.linspace(0,1,60):   # 右肩 → 左腰，再從背後繞回
    a=q*2*np.pi; cdir=np.array([np.sin(a)*.0,0,1.]); 
ax_=np.array([.62,.78,.0]); ax_/=np.linalg.norm(ax_); cen=np.array([0,1.335,.02]); e1=np.array([-.78,.62,0])*-1; e1/=np.linalg.norm(e1); e2=np.array([0,0,1.]); Q=[];UV=[];W5=[]; kd=cKDTree(z['P'])
for i in range(73):
    a=i/72*2*np.pi; dr=e1*np.cos(a)+e2*np.sin(a); hit=bv.ray_cast(V(cen+dr*.6),V(-dr)); p=np.array(hit[0]); n_=np.array(hit[1]); t_=np.cross(ax_,dr)
    for k,(o_,h_) in enumerate(((.001,-.024),(.007,-.022),(.0085,0),(.007,.022),(.001,.024))):
        c2=cen+ax_*h_; hit=bv.ray_cast(V(c2+dr*.6),V(-dr)); pp=np.array(hit[0]) if hit[0] is not None else p+ax_*h_; Q.append(pp+dr*(o_+.002)); UV.append([i*.018,h_]); W5.append(z['W'][kd.query(pp)[1]])
F=[[i*5+k,(i+1)*5+k,(i+1)*5+k+1,i*5+k+1] for i in range(72) for k in range(4)]; Q=np.array(Q); T5=tri(F); N5=vn(Q,T5); T5=T5 if ((Q-cen)*N5).sum(1).mean()>0 else T5[:,::-1]; O.add('bandolier',Q,T5,np.array(W5),UV,'leather')
# ---- 頭髮：往上梳成髻、頭巾、鬢角 ----
from hairkit import *
K=Kit(bvh,np.array([0,1.752,.050]),rng); WH=np.zeros(NB); WH[IX('head')]=1
hl=lambda az:np.interp(np.degrees(abs((az+np.pi)%(2*np.pi)-np.pi)),[0,20,38,52,66,80,95,110,135,180],[36,37,35,27,15,3,-6,-16,-32,-38])
if CFG['bun']:
    kn=K.dirv(np.pi,np.radians(58))
    K.cap(kn,hl,[(0,.010,80),(6,.009,66),(15,.008,54),(27,.006,40),(42,.004,24)],full=True,mess=1.7); Kp=K.C+kn*(K.rad(kn)+.004); K.bun(Kp,kn,.027,.050); 
    for i in range(26):   # 髻尾散開的短髮
        a=i/26*2*np.pi; ex=np.array([1.,0,0]); ez=np.cross(ex,kn); d_=kn*.5+(ex*np.cos(a)+ez*np.sin(a))*.55+np.array([0,-.1,-.25]); d_/=np.linalg.norm(d_); p0=Kp+kn*.046; L_=rng.uniform(.05,.10); p=[p0+d_*L_*q+np.array([0,-.9,-.1])*L_*q*q*.7 for q in np.linspace(0,1,6)]; K.H.add(p,[kn*.4+d_]*6,np.linspace(.012,.006,6),.2,1,rng.integers(0,4),rng.uniform(.8,1.1))

# 下巴的鬍鬚：細細幾束
for i in range(64 if CFG['beard'] else 0):
    az=rng.normal(0,.26); el=np.radians(rng.uniform(-50,-41)); d_=K.dirv(az,el); hit=bvh.ray_cast(V(K.C+d_*.35),V(-d_))
    if hit[0] is None: continue
    p0=np.array(hit[0]); L_=rng.uniform(.016,.032); dn=np.array([0,-1.,0])+d_*np.array([1,0,1])*.45+rng.normal(0,.10,3); dn/=np.linalg.norm(dn); p=[p0-d_*.002+dn*L_*q+d_*.004*np.sin(q*np.pi*.6) for q in np.linspace(0,1,5)]; K.H.add(p,[d_+np.array([0,.6,0])]*5,[.0036,.0040,.0036,.0026,.0014],.35,1,3,rng.uniform(.45,.7),.12)
len(K.H.P) and O.parts.append(K.part(WH,'hair'))
# 頭巾：額頭繞一圈的布帶
Q=[];UV=[]; n=72
for i in range(n+1):
    az=i/n*2*np.pi; e0=np.radians(np.interp(abs((az+np.pi)%(2*np.pi)-np.pi),[0,.6,1.4,2.2,np.pi],[25,24,16,8,4]))
    for k,(de,o_) in enumerate(((-6.0,.0095),(-5.4,.0125),(-2,.0135+.0012*np.sin(az*9)),(1.5,.0130+.0012*np.sin(az*7+2)),(5.2,.0135),(6,.0105))): D_=K.dirv(az,e0+np.radians(de)); Q.append(K.C+D_*(K.rad(D_)+o_+.0115*float(ss(1.05,1.75,abs((az+np.pi)%(2*np.pi)-np.pi))))); UV.append([i*.009,k*.008])
F=[[i*6+k,(i+1)*6+k,(i+1)*6+k+1,i*6+k+1] for i in range(n) for k in range(5)]; Q=np.array(Q); T6=tri(F); N6=vn(Q,T6); T6=T6 if ((Q-K.C)*N6).sum(1).mean()>0 else T6[:,::-1]; CFG['band'] and O.add('headband',Q,T6,np.tile(WH,(len(Q),1)),UV,'sash')
# ---- 毛領：繞著脖子和肩膀一圈短毛 ----
H2=Cards(); rob=dict(P=z['P'],W=z['W']); nF=0; FW=[]
def mant(a,rr):   # 角度 a（0＝正前）、離脖子距離 → 肩上的點
    d_=np.array([np.sin(a),0,np.cos(a)]); c=np.array([0,1.75,-.005]); 
    for k in range(40):
        for q in (rr-k*.004,rr+k*.004):
            if q<.045: continue
            hit=bv.ray_cast(V(c+d_*q),V((0,-1.,0)))
            if hit[0] is not None and hit[1][1]>.05: return np.array(hit[0]),np.array(hit[1]),d_
    return None
for lay in range(9):
    for i in range(330):
        a=np.radians(rng.uniform(36,324)); sidef=abs(np.sin(a)); rr=.070+.0175*lay*(.55+.75*sidef)+rng.uniform(-.010,.010); q=mant(a,rr)
        if q is None: continue
        p0,n_,d_=q; L_=rng.uniform(.042,.074); fl=d_*.75+np.array([0,-.35,0])+rng.normal(0,.26,3); fl-=n_*(fl@n_)*.8; fl/=np.linalg.norm(fl); p=[p0+n_*(.006+.026*np.sin(min(1,q_*1.15)*np.pi*.85)+.006*lay*0)+fl*L_*q_ for q_ in np.linspace(0,1,5)]; s0=len(H2.P); H2.add(p,[n_+d_*.3+rng.normal(0,.25,3)]*5,[.0062,.0076,.0070,.0055,.0030],.12,1,rng.integers(0,3),rng.uniform(.45,1.3),.10,rng.uniform(.25,.75),.075); w_=z['W'][kd.query(p0)[1]]; FW+=[np.r_[w_,0]]*(len(H2.P)-s0)
hp=np.array(H2.P); CFG['fur'] and O.parts.append(dict(name='furcol',P=hp.astype('f4'),T=np.array(H2.F),W=np.array(FW,'f4'),uv=np.array(H2.uv,'f4'),N=(np.array(H2.N)/np.linalg.norm(H2.N,axis=1,keepdims=True)).astype('f4'),mat='hair',ex=dict(col=np.array(H2.c)*[1,1,1,1],tan=np.array(H2.T)))); print('毛領',len(hp))
# 毛領底下的皮墊
Q=[];W7=[];UV=[]; na,nr_=56,5
for i in range(na+1):
    a=np.radians(30+300*i/na)
    for k in range(nr_):
        q=None; rr=.075+.150*k/(nr_-1)*(.55+.6*abs(np.sin(a))); r0=rr
        for dr in np.arange(0,.12,.006):
            q=mant(a,max(.05,r0-dr)) or mant(a,r0+dr)
            if q: break
        p0,n_,d_=q; Q.append(p0+n_*(.010 if 0<k<nr_-1 else .003)); UV.append([i*.02,k*.03]); W7.append(np.r_[z['W'][kd.query(p0)[1]],0])
F=[[i*nr_+k,i*nr_+k+1,(i+1)*nr_+k+1,(i+1)*nr_+k] for i in range(na) for k in range(nr_-1)]; Q=np.array(Q); T7=tri(F); N7=vn(Q,T7); T7=T7 if N7[:,1].mean()>0 else T7[:,::-1]; CFG['fur'] and O.add('mantle',Q,T7,np.array(W7),UV,'fur')
# ---- 會動的布 ----
S=[]
def sheet(name,P,rest,pin,W,mat,kind,**ex): S.append(dict(name=name,P=np.asarray(P,'f4'),rest=np.asarray(rest,'f4'),pin=np.asarray(pin,'f4'),W=np.asarray(W,'f4'),mat=mat,kind=kind,ex=ex)); print('  布',name,np.asarray(P).shape[:2])
# 斗篷：固定在兩肩與後頸，披到小腿
NU,NV=28,21; P=np.zeros((NV,NU,3)); X=np.zeros((NV,NU,2)); pin=np.zeros((NV,NU)); W=np.zeros((NV,NU,NB)); LN=1.18
top=[]; 
for i in range(NU):
    u=i/(NU-1); a=np.radians(259-158*u); rr=.115+.075*abs(np.sin(a)); q=mant(a,rr); p0,n_,d_=q; top.append(p0+n_*.014); w_=np.r_[z['W'][kd.query(p0)[1]],0]; W[:,i]=w_
top=np.array(top); good=np.array([abs(top[i,1]-np.median(top[max(0,i-3):i+4,1]))<.05 for i in range(NU)]); print('斗篷上緣修正',(~good).sum())
for k in range(3): top[:,k]=np.interp(np.arange(NU),np.where(good)[0],top[good,k])
for _ in range(2): top[1:-1]=(top[:-2]+2*top[1:-1]+top[2:])/4
top[:,2]-=.006
arc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(top,axis=0),axis=1))]
for j in range(NV):
    v=j/(NV-1)
    for i in range(NU):
        LN=top[i][1]-.40-.06*abs(i/(NU-1)*2-1)**2; k_=1-np.exp(-v*6); wv=.022*np.sin(i/(NU-1)*np.pi*2*5)*min(1,v*2); P[j,i]=[top[i][0]*(1+.06*k_+.55*v),top[i][1]-LN*v,min(top[i][2],-.02)-.135*k_-.10*v+wv] if j else top[i]; X[j,i]=[arc[i]*(1.04+.95*v),LN*v]; kb=float(ss(0,.12,v)); e_=np.zeros(NB); e_[IX('spine3')]=1; w0=W[0,i].copy(); W[j,i]=w0*(1-kb)+e_*kb
pin[0]=1; CFG['cloak'] and sheet('cloak',P,X,pin,W,'coat','coat',bw=-1,k=dict(mu=.3))
# 短打下襬（前後各一片、兩側開）
R=lambda t:np.interp(np.mod(t,2*np.pi),np.r_[th,2*np.pi],np.r_[r,r[0]]); y0=1.062
def skirt(name,ta,tb_,nu,off,y1,nv=11,mat='vest'):
    P=np.zeros((nv,nu,3)); X=np.zeros((nv,nu,2)); t=np.linspace(ta,tb_,nu); q=np.array([[np.sin(a)*(R(a)+off),zc+np.cos(a)*(R(a)+off)] for a in t]); arc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
    for j in range(nv):
        v=j/(nv-1)
        for i in range(nu): a=t[i]; e=.02+.10*v; r_=R(a)+off+e; P[j,i]=[np.sin(a)*r_,y0-(y0-y1)*v,zc+np.cos(a)*r_] if j else [q[i,0],y0,q[i,1]]
        X[j,:,0]=arc*(1.15+.55*v); X[j,:,1]=(y0-y1)*v
    pin=np.zeros((nv,nu)); pin[0]=1; sheet(name,P,X,pin,np.tile(sW,(nv,nu,1)),mat,'skirt',ta=ta,tb=tb_,bw=-1)
skirt('flapB',np.pi*.57,np.pi*1.43,20,.004,.66); skirt('flapF',-np.pi*.46,np.pi*.46,20,.004,.62)
# 腰帶兩條垂下來的布
for q,(a,ln) in enumerate(((.62,.46),(.80,.38))):
    nv=13; P=np.zeros((nv,3,3)); X=np.zeros((nv,3,2)); 
    for j in range(nv):
        v=j/(nv-1)
        for i in range(3): t=a+(i-1)*.12; r_=R(t)+.030+.05*v; P[j,i]=[np.sin(t)*r_,yb-.02-ln*v,zc+np.cos(t)*r_]; X[j,i]=[i*.026,ln*v]
    pin=np.zeros((nv,3)); pin[0]=1; sheet(f'sash{q}',P,X,pin,np.tile(sW,(nv,3,1)),'sash','sash',bw=-1,th=.012*q)
# 頭巾尾巴
for q,sg in enumerate((-1,1)):
    nv=12; P=np.zeros((nv,2,3)); X=np.zeros((nv,2,2)); W8=np.tile(WH,(nv,2,1)); ln=.30+.05*q; D_=K.dirv(np.pi+sg*.10,np.radians(3)); b0=K.C+D_*(K.rad(D_)+.030)
    for j in range(nv):
        for i in range(2): P[j,i]=b0+np.array([(.5-i)*.030+sg*.012,-ln*j/(nv-1),-.004*j]); X[j,i]=[i*.030,ln*j/(nv-1)]
    pin=np.zeros((nv,2)); pin[0]=1; CFG['band'] and sheet(f'tail{q}',P,X,pin,W8,'sash','ribbon',k=dict(th=.016+.012*q),bw=-1)
# ---- 大刀（掛在另一根虛擬骨頭上：原點＝握把中心，刀身往 +y） ----
Wp=np.zeros(NB); Wp[-1]=1; SW=Out()
def slab(name,mat,ol,th_,uvs=1.,edge=None):   # ol：外框（x,y）點列（逆時針），厚度 th_（可逐點），edge：刀刃那側薄
    ol=np.asarray(ol,float); n=len(ol); th_=np.broadcast_to(th_,n); Q=np.r_[np.c_[ol,th_/2],np.c_[ol,-th_/2]]; F=[]
    from mathutils.geometry import tessellate_polygon
    tr_=tessellate_polygon([[V((x,y,0)) for x,y in ol]]); 
    for t in tr_: t=list(t); a,b_,c=[ol[i] for i in t]; t=t if np.cross(np.r_[b_-a,0],np.r_[c-a,0])[2]>0 else t[::-1]; F.append(t); F.append([i+n for i in t[::-1]])
    ar=.5*np.sum(ol[:,0]*np.roll(ol[:,1],-1)-np.roll(ol[:,0],-1)*ol[:,1]); 
    for i in range(n): j=(i+1)%n; F.append([i,i+n,j+n,j] if ar>0 else [j,j+n,i+n,i])
    return Q,tri(F)
# 刀身：沿長度掃掠（刀背厚、刀刃薄、有血槽）
BW,BL=CFG.get('blade',(1.,1.)); Q=[];F=[]; m=30; pr=8
for i in range(m+1):
    v=i/m; y=.135+.735*v*BL; wd_=BW*np.interp(v,[0,.1,.55,.80,.92,1.],[.050,.054,.070,.086,.070,.004]); back=np.interp(v,[0,.5,.8,.9,1.],[-.020,-.026,-.026,-.006,.040]); th_=np.interp(v,[0,.9,1.],[.0085,.0052,.001]); 
    for (u,t) in ((0,.9),(.10,1.),(.22,1.),(.27,.55),(.42,.55),(.47,.95),(.78,.62),(1.,.02)): Q.append([back+wd_*u,y,th_/2*t])
    for (u,t) in ((1.,-.02),(.78,-.62),(.47,-.95),(.42,-.55),(.27,-.55),(.22,-1.),(.10,-1.),(0,-.9)): Q.append([back+wd_*u,y,th_/2*t])
n=16; F=[[i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k] for i in range(m) for k in range(n)]; Q=np.array(Q); T9=tri(F); N9=vn(Q,T9); k_=(np.abs(Q[:,2])>.0008); T9=T9 if (N9[k_,2]*np.sign(Q[k_,2])).mean()>0 else T9[:,::-1]; SW.add('blade',Q,T9,np.zeros((len(Q),NB)),np.c_[Q[:,0],Q[:,1]],'steel')
def rod(sec,mat,name,n=14):
    Q=[[np.cos(i/n*2*np.pi)*a,y,np.sin(i/n*2*np.pi)*c] for y,a,c in sec for i in range(n)]; m=len(sec); F=[[j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n] for j in range(m-1) for i in range(n)]; Q+=[[0,sec[0][0],0],[0,sec[-1][0],0]]; F+=[[i,(i+1)%n,m*n] for i in range(n)]+[[(m-1)*n+(i+1)%n,(m-1)*n+i,m*n+1] for i in range(n)]; Q=np.array(Q); T_=tri(F); N_=vn(Q,T_); T_=T_ if (N_[:m*n,0]*Q[:m*n,0]).mean()>0 else T_[:,::-1]; SW.add(name,Q,T_,np.zeros((len(Q),NB)),np.c_[np.arctan2(Q[:,2],Q[:,0])*.02,Q[:,1]],mat)
rod([(-.115+.23*i/44,.0150+.0010*(i%2),.0125+.0008*(i%2)) for i in range(45)],'cord','grip'); rod([(.110,.022,.016),(.114,.052,.019),(.124,.056,.017),(.134,.050,.016),(.140,.030,.010)],'iron','guard',24)
def ringt(c,r1,r2,name,ax='z',mat='iron'):
    Q=[];n,m=20,7
    for i in range(n):
        a=i/n*2*np.pi
        for j in range(m): b_=j/m*2*np.pi; R_=r1+r2*np.cos(b_); q=[R_*np.cos(a),R_*np.sin(a),r2*np.sin(b_)]; Q.append(np.array(c)+(q if ax=='z' else [q[2],q[1],q[0]]))
    F=[[i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+(j+1)%m,i*m+(j+1)%m] for i in range(n) for j in range(m)]; Q=np.array(Q); SW.add(name,Q,tri(F),np.zeros((len(Q),NB)),Q[:,:2],mat)
ringt((0,-.150,0),.030,.0048,'pring'); 
for y in (np.linspace(.26,.76*BL,9) if CFG.get('rings') else (.32,.42,.52,.62)): x=np.interp((y-.135)/.735/BL,[0,.5,.8,.9,1.],[-.020,-.026,-.026,-.006,.040]); ringt((x-(.012 if CFG.get('rings') else .004),y,0),.021 if CFG.get('rings') else .0125,.0036 if CFG.get('rings') else .0020,'bring','x')
for p in SW.parts: p['W']=np.tile(Wp,(len(p['P']),1)).astype('f4'); O.parts.append(p)
# 刀柄尾端的紅布
nv=13; P=np.zeros((nv,3,3)); X=np.zeros((nv,3,2)); W9=np.tile(Wp,(nv,3,1)); ln=.40
for j in range(nv):
    for i in range(3): P[j,i]=[(i-1)*.024,-.176-ln*j/(nv-1),0]; X[j,i]=[i*.024,ln*j/(nv-1)]
pin=np.zeros((nv,3)); pin[0]=1; sheet('scarf',P,X,pin,W9,'sash','ribbon',bw=-1,k=dict(th=.004))
k_=CFG['s']
if k_!=1:
    for p in O.parts: p['P']=(np.asarray(p['P'])*k_).astype('f4')
    for q in S: q['P']=q['P']*k_; q['rest']=q['rest']*k_
    jp=jp*k_; HP=HP*k_
names=mh.NAMES+['wpn']; pickle.dump(dict(parts=O.parts,jp=np.r_[jp,[[0,0,0]]],par=np.r_[b['par'],IX('handR')],names=names,tint=tint,sheets=S,extra=dict(face=dict(k=h['k']*k_,y=h['sy']*k_,z=.060*k_,f=h['face']['f'],lid=h['face']['lid'])),hd=CFG['hd'],HP=HP),open(f'b/{WHO}.pkl','wb')); print('總三角形',sum(len(p['T']) for p in O.parts))
