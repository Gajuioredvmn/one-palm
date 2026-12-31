"""傷妝：在主角臉的正面圖上畫瘀青、擦傷、裂口、血、灰土 → web/assets/boy_w1.webp（瘀、紅、血）wd2.webp（土、先後、厚度）"""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G, zoom, map_coordinates
D=np.load('/tmp/boyp.npz'); col,Z,f,x0,y1,px=D['col'],D['Z'],D['f'],D['x0'],D['y1'],D['px']; N=1024; R=np.random.RandomState(5); Y,X=np.mgrid[0:N,0:N].astype(float)
def noise(s,seed=0,o=4):   # 0..1 分形雜訊，s＝最大塊的像素
    r=np.random.RandomState(seed); a=np.zeros((N,N)); w=1; t=0
    for i in range(o):
        n=int(np.ceil(N/s))+3; g=r.rand(n,n); q=zoom(g,(s,s),order=3)[:N,:N] if s>=1 else r.rand(N,N); a+=w*q[:N,:N]; t+=w; w*=.55; s=max(1,int(s/2))
    return a/t
def warp(A,s,k,seed): dx=(noise(s,seed)-.5)*k*2; dy=(noise(s,seed+1)-.5)*k*2; return map_coordinates(A,[Y+dy,X+dx],order=1,mode='nearest')
def ell(cx,cy,rx,ry,a=0): c,s=np.cos(np.radians(a)),np.sin(np.radians(a)); u=(X-cx)*c+(Y-cy)*s; v=-(X-cx)*s+(Y-cy)*c; return np.sqrt((u/rx)**2+(v/ry)**2)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def seg(P,W):   # 折線：回傳到線的距離／當地寬度，還有走到哪（0..1）
    P=np.array(P,float); W=np.array(W,float); d=np.full((N,N),1e9); t_=np.zeros((N,N)); L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    for i in range(len(P)-1):
        a,b=P[i],P[i+1]; q=b-a; l2=(q**2).sum()+1e-9; pad=max(W[i],W[i+1])*6+30; y0,y2=int(max(0,min(a[1],b[1])-pad)),int(min(N,max(a[1],b[1])+pad)); x_,x2=int(max(0,min(a[0],b[0])-pad)),int(min(N,max(a[0],b[0])+pad)); s=np.s_[y0:y2,x_:x2]
        t=np.clip(((X[s]-a[0])*q[0]+(Y[s]-a[1])*q[1])/l2,0,1); e=np.hypot(X[s]-a[0]-q[0]*t,Y[s]-a[1]-q[1]*t)/(W[i]+(W[i+1]-W[i])*t+1e-6); m=e<d[s]; d[s]=np.where(m,e,d[s]); t_[s]=np.where(m,(L[i]+t*(L[i+1]-L[i]))/L[-1],t_[s])
    return d,t_
def smooth(P,n=60): from scipy.interpolate import PchipInterpolator as C; P=np.array(P,float); u=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=np.linspace(0,u[-1],n); return np.c_[C(u,P[:,0])(t),C(u,P[:,1])(t)]
bru=np.zeros((N,N)); red=np.zeros((N,N)); bl=np.zeros((N,N)); dirt=np.zeros((N,N)); thk=np.zeros((N,N))
n1,n2,n3,n4=noise(90,1),noise(36,2),noise(12,3,3),noise(5,4,2); fine=R.rand(N,N); pet=G((fine>.990).astype(float),1.2); pet/=pet.max()
eyeR=(349,328); eyeL=(675,326)
# ---- 左眼（畫面右）：順著眼眶的黑眼圈。眼袋那條最深，往外退成紅、再退成黃
o=ell(690,338,112,72,4); ring=np.exp(-((o-.92)/.30)**2)*ss(300,372,Y+n1*30-15)*1.0; under=np.exp(-ell(672,384,78,17,7)**2)*1.15; lid=np.exp(-ell(700,293,74,15,4)**2)*.80; inner=np.exp(-ell(597,350,20,30,-20)**2)*.65; e=np.maximum.reduce([ring*.75,under,lid,inner]); e=warp(e,60,16,11); e*=.62+.62*n2; bru=np.maximum(bru,np.clip(e,0,1.05)); red=np.maximum(red,np.exp(-(ell(700,392,140,78,10))**2.4)*.62*(.6+.7*n1)); red=np.maximum(red,np.exp(-ell(720,300,100,36,0)**2)*.40)
# ---- 右顴骨（畫面左）：蹭在地上磨破的擦傷，一條一條同方向、滲出小血點、嵌著沙
a=np.radians(-24); u=(X-262)*np.cos(a)+(Y-430)*np.sin(a); v=-(X-262)*np.sin(a)+(Y-430)*np.cos(a); m=np.exp(-((u/74)**4+(v/40)**4)); mw=warp(m,40,14,21)
st=np.zeros((N,N)); r=np.random.RandomState(8)
for i in range(120):
    v0=r.normal(0,20); u0=r.normal(-6,30); l=r.uniform(14,64); w=r.uniform(.5,1.7); k=r.uniform(.25,1); cu=r.normal(0,.0010); d=np.abs(v-v0-cu*(u-u0)**2-1.2*(n3-.5)); t=np.clip((u-u0)/l,-1,1); st=np.maximum(st,k*ss(1.25,.45,d/w)*(1-t**4)*(np.abs(u-u0)<l))
raw=mw*ss(.36,.66,n2*.55+n3*.45); red=np.maximum(red,np.clip(mw*1.0*(.55+.5*n2)+raw*.35,0,1)); red=np.maximum(red,np.exp(-ell(262,436,118,72,-20)**2.2)*.55*(.7+.5*n1)); bl=np.maximum(bl,st*mw**.6*.50); bl=np.maximum(bl,raw*.36*ss(.35,.8,n4)); bru=np.maximum(bru,np.exp(-ell(272,468,86,40,-12)**2.4)*.62*(.55+.8*n2)); bl=np.maximum(bl,mw*pet*.8); dirt=np.maximum(dirt,mw*ss(.56,.75,n4)*.55)
# ---- 眉尾裂口：畫面左眉尾，斜斜一道，邊緣翻紅、中間深、結了一點血塊
P=smooth([(236,214),(262,228),(290,238),(312,254)]); W=np.interp(np.linspace(0,1,60),[0,.15,.5,.85,1],[.4,2.0,3.4,2.2,.4]); d,t=seg(P,W); d=d+(n3-.5)*.7; cut=ss(1.25,.55,d); red=np.maximum(red,ss(9,1,d)*.85); bru=np.maximum(bru,np.exp(-ell(272,240,64,36,20)**2.2)*.55*(.6+.7*n2)); bl=np.maximum(bl,cut); thk=np.maximum(thk,ss(2.2,.8,d)*.8); bl=np.maximum(bl,ss(3.4,1.2,d)*.42*ss(.35,.6,n3))
def drip(P,W,seed,brk=.0,dry=1.):   # 血流下來：寬窄不一、中間乾掉變薄、邊上一圈深、最下面一滴
    global bl,thk
    n=len(W); P=smooth(P,90); r=np.random.RandomState(seed); wob=np.interp(np.linspace(0,1,90),np.linspace(0,1,14),r.normal(0,1.6,14)); P[:,0]+=wob; w=np.interp(np.linspace(0,1,90),np.linspace(0,1,n),W)*(1+.28*np.interp(np.linspace(0,1,90),np.linspace(0,1,22),r.normal(0,1,22))).clip(.45,1.7); d,t=seg(P,w); d=d+(n3-.5)*.55; body=ss(1.12,.74,d); edge=np.exp(-((d-.80)/.18)**2); thin=.44+.30*n2+.26*ss(.55,.0,t); k=body*np.clip(thin,0,1)*dry+edge*.30; gap=1-brk*ss(.50,.62,noise(26,seed+50,2))*ss(.25,.5,t); bl=np.maximum(bl,np.clip(k*gap,0,1)); thk=np.maximum(thk,ss(1.,.2,d)*(.30+.35*(1-t))*gap); return P[-1],w[-1]
drip([(246,226),(232,262),(222,300),(221,342),(229,392),(236,436),(233,486),(240,540)],[2.6,3.4,3.0,2.6,2.8,2.0,1.6,1.2],31,.55)
drip([(222,318),(213,352),(206,392),(205,424)],[1.6,1.8,1.3,.7],33,.7,.8)
drip([(262,232),(270,254),(284,272),(286,288)],[1.4,1.5,1.0,.5],34,.5,.8)
for cx,cy,rr in [(241,546,3.2),(205,428,2.0),(250,500,1.4),(214,470,1.1)]: q=ell(cx,cy,rr,rr*1.35)+(n3-.5)*.4; bl=np.maximum(bl,ss(1.1,.7,q)*.85); thk=np.maximum(thk,ss(1.,.3,q)*.6)
# ---- 鼻梁：一小道破皮＋悶紅
P=smooth([(490,418),(505,424),(524,421),(538,426)]); d,t=seg(P,np.interp(np.linspace(0,1,60),[0,.3,.7,1],[.3,1.7,1.4,.3])); d=d+(n3-.5)*.8; bl=np.maximum(bl,ss(1.3,.6,d)*.85); red=np.maximum(red,ss(9,1,d)*.70); red=np.maximum(red,np.exp(-ell(512,430,46,60)**2.2)*.46*(.6+.7*n2)); bru=np.maximum(bru,np.exp(-ell(520,400,34,34)**2.2)*.40*(.5+.8*n2))
# ---- 鼻血：流到上唇，被手背抹過，往畫面右邊糊開
drip([(556,566),(554,582),(549,602),(545,628),(542,650)],[3.6,4.0,3.4,3.0,2.0],41,.12); q=np.exp(-ell(556,563,11,5)**2); bl=np.maximum(bl,q*.9); drip([(470,566),(473,580),(476,596),(477,612)],[2.2,2.2,1.6,.8],42,.4,.8)
a=np.radians(-13); u=(X-548)*np.cos(a)+(Y-606)*np.sin(a); v=-(X-548)*np.sin(a)+(Y-606)*np.cos(a); sm=ss(-8,14,u)*ss(150,12,u)*np.exp(-(v/(13+u.clip(0)*.05))**4); str_=zoom(np.random.RandomState(9).rand(260,9),(N/260,N/9),order=1)[:N,:N]; vv=(v*2.2+400).clip(0,N-1); uu=(u*1.3+300).clip(0,N-1); sg=map_coordinates(noise(8,61,3),[vv,uu*.06],order=1); bl=np.maximum(bl,sm*ss(.36,.72,sg)*.40*(.6+.5*n2)); red=np.maximum(red,sm*.45)
# ---- 嘴角、下唇裂開：腫、一道深縫、血凝在縫裡，再流到下巴
P=smooth([(584,694),(586,704),(583,716),(585,728)]); d,t=seg(P,np.interp(np.linspace(0,1,60),[0,.3,.7,1],[1.6,2.8,2.4,.8])); d=d+(n3-.5)*.8; bl=np.maximum(bl,ss(1.35,.6,d)); thk=np.maximum(thk,ss(2.2,.7,d)); bl=np.maximum(bl,ss(4.2,1.5,d)*.5*ss(.36,.62,n3)); red=np.maximum(red,np.exp(-ell(588,708,34,24)**2.2)*.85)
q=ell(604,700,10,5.5,10)+(n3-.5)*.7; bl=np.maximum(bl,ss(1.15,.7,q)*.88); thk=np.maximum(thk,ss(1.1,.3,q)*.8); bru=np.maximum(bru,np.exp(-ell(612,716,40,30,20)**2.2)*.62*(.6+.7*n2))
drip([(606,704),(613,722),(616,748),(611,776),(606,806),(608,838),(603,866)],[3.0,3.6,3.0,2.6,2.8,2.0,1.5],51,.45); drip([(584,728),(582,744),(585,760)],[1.6,1.6,.8],52,.4,.8)
q=ell(602,872,3.2,4.6)+(n3-.5)*.4; bl=np.maximum(bl,ss(1.1,.7,q)*.9); thk=np.maximum(thk,ss(1.,.3,q)*.7)
# ---- 畫面右下頷、額角：挨拳的瘀青
for cx,cy,rx,ry,an,k in [(742,628,62,44,-38,.86),(430,142,56,34,8,.52)]: q=warp(np.exp(-ell(cx,cy,rx,ry,an)**2.6),50,18,int(cx)); bru=np.maximum(bru,q*k*(.50+.75*n2)); red=np.maximum(red,np.exp(-ell(cx,cy,rx*1.5,ry*1.5,an)**2.4)*k*.62*(.6+.7*n1))
bru=np.clip(bru+pet*ss(.10,.45,bru)*.16,0,1); red=np.clip(red+pet*ss(.2,.6,red)*.25,0,1)
# ---- 灰土：額頭、顴骨、下巴凸的地方沾得多，汗流過的地方被沖掉
hz=np.where(Z>-8,Z,Z[Z>-8].min()); con=np.clip((hz-G(hz,40))/.006,0,1); du=(.45*np.exp(-ell(400,110,150,80,10)**2)+.85*np.exp(-ell(250,470,120,110)**2)+.75*np.exp(-ell(500,850,150,70)**2)+.6*np.exp(-ell(780,520,80,140)**2)+.25*con); dirt=np.maximum(dirt,np.clip(du,0,1)*ss(.40,.74,n1*.45+n2*.35+n3*.20)*(.55+.45*n4)); 
for xs,ya,yb in [(330,60,215),(612,40,200),(208,300,620),(830,250,620)]: q=np.abs(X-xs-9*np.sin(Y*.021+xs)-(n1-.5)*26); dirt*=1-.75*ss(7,2,q)*(Y>ya)*(Y<yb)
# 先後：先左眼、再右顴、嘴、眉、鼻
C=[(700,350,.0),(262,440,.25),(600,730,.45),(300,250,.62),(742,630,.35),(512,440,.70),(520,600,.55),(240,520,.70),(430,142,.60)]; w=np.stack([1/(((X-a)**2+(Y-b)**2)+900)**2 for a,b,_ in C]); od=(w*np.array([c[2] for c in C])[:,None,None]).sum(0)/w.sum(0)
eye=np.zeros((N,N))
for (cx,cy),hw in ((eyeR,82),(eyeL,80)): eye=np.maximum(eye,ss(1.06,.94,ell(cx,cy+2,hw,31)))
bl*=1-eye*.98; red*=1-eye*.6; bru*=1-eye; dirt*=1-eye; thk=np.clip(np.maximum(thk*(bl>.02),bl*.35),0,1)
ff=ss(0,40,X)*ss(N,N-40,X)*ss(0,40,Y)*ss(N,N-40,Y); A=[bru*ff,red*ff,bl*ff]; Bm=[dirt*ff,od,thk*ff]
im=lambda L,s,o:Image.fromarray((np.stack([np.clip(G(q,.5),0,1) for q in L],-1)*255+.5).astype('u1')).resize((s,s),Image.LANCZOS).save(o,quality=90,method=6)
im(A,1024,'web/assets/boy_w1.webp'); im(Bm,512,'web/assets/boy_w2.webp')
# 預覽：跟著色器同一條公式
li=col**2.2; b=bru[...,None]; r_=red[...,None]; q=bl[...,None]; dd=dirt[...,None]; mixf=lambda a,b,t:a*(1-t)+b*t; S=lambda a,b,x:ss(a,b,x)
c=mixf(li,li*np.array([1.06,.62,.58]),S(.02,.9,r_)); yel=S(.04,.22,b)*(1-S(.22,.5,b)); c=mixf(c,c*np.array([.88,.78,.44]),yel*.55); c=mixf(c,li*np.array([.52,.27,.36]),S(.16,.70,b)*.92); c=mixf(c,li*np.array([.24,.15,.25]),S(.62,1.,b)*.75)
c=mixf(c,np.array([.115,.085,.055]),dd*.62); th=S(0,.55,q); c=mixf(c,c*np.array([.80,.16,.12]),th); c=mixf(c,np.array([.085,.006,.005]),S(.38,.95,q))
Image.fromarray((np.clip(c,0,1)**(1/2.2)*255).astype('u1')).save('r/wd.png'); import os; print(os.path.getsize('web/assets/boy_w1.webp'),os.path.getsize('web/assets/boy_w2.webp'))
