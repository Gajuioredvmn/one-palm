"""老人的頭髮鬍鬚重做（實心髮束）：半束白髮髻＋披到背後的長髮、兩縷長鬢、長眉、垂鬚、一把長鬚 → b/master_5.pkl"""
import pickle,numpy as np
from clumps import *
d=pickle.load(open('b/master_4.pkl','rb')); rng=np.random.default_rng(4); PT={p['name']:p for p in d['parts']}; IX=d['names'].index; ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1)); mix=lambda a,b,t:a+(b-a)*t
B,DM=PT['w_all'],PT['dome']; P=np.r_[B['P'],DM['P']].astype(float); T=np.r_[B['T'],DM['T']+len(B['P'])]; c=P[T].mean(1); hT=T[(c[:,1]>1.44)&(np.abs(c[:,0])<.12)]; ear=((np.abs(P[hT][:,:,0])>.079)&(P[hT][:,:,1]<1.598)&(P[hT][:,:,1]>1.50)&(np.abs(P[hT][:,:,2]+.02)<.05)).any(1)
KC=np.array([0,1.605,-.027]); H=Head(P,hT[~ear],KC,smooth=.7); h=Hair(rng); mark=[]
bT=T[(c[:,1]>1.0)&(c[:,1]<1.62)&(np.abs(c[:,0])<.16)]; A_,B_,C_=P[bT[:,0]],P[bT[:,1]],P[bT[:,2]]
def hit(x,y,s=1):   # 從正面（s=1）或背後（s=-1）看過去的表面 z
    d1,d2=B_[:,:2]-A_[:,:2],C_[:,:2]-A_[:,:2]; q=np.array([x,y])-A_[:,:2]; det=d1[:,0]*d2[:,1]-d1[:,1]*d2[:,0]; det=np.where(np.abs(det)<1e-14,1e-14,det); u=(q[:,0]*d2[:,1]-q[:,1]*d2[:,0])/det; v=(d1[:,0]*q[:,1]-d1[:,1]*q[:,0])/det; m=(u>=0)&(v>=0)&(u+v<=1)
    if not m.any(): return None
    z=(A_[:,2]+u*(B_[:,2]-A_[:,2])+v*(C_[:,2]-A_[:,2]))[m]; return z.max() if s>0 else z.min()
hl=lambda az:np.interp(np.degrees(np.abs((az+np.pi)%(2*np.pi)-np.pi)),[0,14,30,46,58,70,80,90,104,114,126,180],[31,32,33.5,27,17,4,-6,-1,-2,-12,-24,-34])
K=dirv(np.pi,60*D); TIE=KC+K*(H.rad(K)+.012); vol=lambda t,az:.0030+.0085*np.sin(np.pi*np.clip(t,0,1)**.85)**.9
h.cap(H,K,hl,vol,sh=.80); h.fine(H,K,hl,260,1.0); h.comb(H,K,hl,vol,60,(.014,.024),(.82,.98))
# 髻：繞兩圈
ex=np.array([1.,0,0]); ez=np.cross(ex,K)
for i in range(30):
    a=i/30*2*np.pi; t=np.linspace(0,1,9); p=np.array([TIE-K*.012+K*.046*u+(ex*np.sin(a+1.3*u)+ez*np.cos(a+1.3*u))*(.013+.0145*np.sin(np.pi*(.10+.80*u))**.8) for u in t]); n=np.array([ex*np.sin(a+1.3*u)+ez*np.cos(a+1.3*u)+K*(u-.4)*1.2 for u in t]); h.clump(p,n,.0095*np.interp(t,[0,.5,1],[1,1.1,.35]),.002,rng.uniform(.9,1.08))
def strand(p0,dr,L,w,out=.010,seg=15,sh=1.,spread=0.,chest=.85,curl=0.,s=1,th=.0030,wp=((0,.10,.5,.85,1),(.30,.85,1,.55,.03)),n0=None,solid=1):
    p=[np.array(p0,float)]; v=np.array(dr,float); v/=np.linalg.norm(v); ph=rng.uniform(0,6.28)
    for i in range(1,seg):
        u=i/(seg-1); v=v*.70+np.array([spread*(1-u),-1.,.02*s])*.30; v/=np.linalg.norm(v); q=p[-1]+v*L/(seg-1); q[0]+=np.sin(ph+u*4.6)*curl*u*.010; q[2]+=np.cos(ph+u*4.)*curl*u*.006*s; f=hit(q[0],q[1],s)
        if f is not None and abs(f-q[2])<.30: q[2]=max(q[2],f+out) if s>0 else min(q[2],f-out)
        p.append(q)
    p=np.array(p)
    for _ in range(3): p[1:-1]=p[1:-1]*.5+(p[:-2]+p[2:])*.25
    u=np.linspace(0,1,seg); n=np.tile([0,.05,1.*s],(seg,1)) if n0 is None else np.tile(np.asarray(n0,float),(seg,1)); n[:,0]+=np.clip(p[:,0]*7,-.8,.8)*(1-u*.5); k0=h.n; h.clump(p,n,w*np.interp(u,*wp),th,sh*rng.uniform(.95,1.05),solid,None,.42 if solid else .47); mark.append((k0,h.n,seg,chest))
def srf(x,y): z=hit(x,y,1); return None if z is None else np.array([x,y,z])
# 披在背後的長髮：底下幾片寬的實心髮片，上面蓋一層一絲一絲的（鏤空），尾巴散開
def back(e0,L,wd,o,nb,solid,shr,th=.0022):
    for i in range(nb):
        a=np.pi+mix(-1.10,1.10,(i+.5+rng.uniform(-.3,.3))/nb); v=dirv(a,(e0+rng.uniform(-4,4))*D); p0=KC+v*(H.rad(v)+vol(.5,a)+.002); dn=np.array([v[0]*.35,-1.,v[2]*.30]); strand(p0,dn,L*(1-.16*abs(np.sin(a-np.pi)))*rng.uniform(.86,1.06),wd*rng.uniform(.8,1.2),o,seg=20,sh=rng.uniform(*shr),spread=-v[0]*.30,chest=1.0,curl=.7,s=-1,n0=[v[0]*1.2,.05,v[2]],wp=((0,.08,.3,.7,1),(.25,.8,1,1,.75)) if not solid else ((0,.08,.3,.6,.85,1),(.2,.7,1,.95,.5,.04)),solid=solid,th=th)
back(0,.30,.034,.004,11,1,(.72,.84)); back(26,.38,.034,.008,11,1,(.76,.88)); back(46,.42,.030,.011,9,1,(.80,.90)); back(10,.36,.026,.012,22,0,(.86,1.02)); back(40,.46,.024,.016,24,0,(.90,1.06)); back(50,.50,.018,.020,16,0,(.95,1.08))
# 上面再蓋一層一絲一絲往後梳的
for i in range(120):
    a=(i+rng.uniform(-.45,.45))/120*2*np.pi; t0=rng.uniform(0,.30); v0=dirv(a,(hl(a)+.5)*D); t=np.linspace(t0,.98,13); v=np.array([slerp(v0,K,x) for x in t]); p=KC+v*(H.rad(v)+vol(t,a)+.0028)[:,None]; h.clump(p,v,.017*np.interp((t-t0)/(.98-t0),[0,.2,.7,1],[.8,1,.9,.5]),.0010,rng.uniform(.9,1.06),0,None,.47,3,.5)
P_,N_,T_,U_,C2,F_=h.done(); W=np.zeros((len(P_),B['W'].shape[1]),'f4'); W[:,IX('head')]=1
for a,b,seg,ch in mark: k=ch*ss(.18,.95,np.repeat(np.linspace(0,1,seg),5)); W[a:b]=0; W[a:b,IX('head')]=1-k; W[a:b,IX('spine3')]=k*.74; W[a:b,IX('neck')]=k*.26
O=PT['hair']; q=O['P']; i0=int(np.where((q[:,1]<1.47)&(q[:,2]>.05))[0][0]); i0-=i0%2; tk=(O['T']>=i0).all(1); n0=len(P_); print('舊的鬍鬚從',i0,'到',len(q)); P_=np.r_[P_,q[i0:]]; N_=np.r_[N_,O['N'][i0:]]; U_=np.r_[U_,O['uv'][i0:]]; F_=np.r_[F_,O['T'][tk]-i0+n0]; W=np.r_[W,O['W'][i0:]].astype('f4'); c4=O['ex']['col'][i0:].copy(); c4[:,3]=1; C2=np.r_[C2,c4]; T_=np.r_[T_,O['ex']['tan'][i0:]]
PT['hair'].update(P=P_.astype('f4'),N=N_.astype('f4'),uv=U_.astype('f4'),T=F_.astype('i8'),W=W,ex=dict(col=C2.astype('f4'),tan=T_.astype('f4')))
# 木簪移到新的髻
pn=PT['pin']; pn['P']=(pn['P']-pn['P'].mean(0)+TIE+K*.012).astype('f4')
e=d['extra']; e['solidHair']=1; e['skn']=[.800,.940,1.10,1]; e['skin']=[round(a*b,3) for a,b in zip(e['skin'],(.941,1.132,1.375))]; e['hair']=[.170,.168,.161]; pickle.dump(d,open('b/master_5.pkl','wb')); print('老人頭髮',len(P_),len(F_),'簪',pn['P'].mean(0))
