"""主角的頭髮重做：一束一束有厚度、尾巴收尖的實心髮束（不用鏤空貼圖，邊緣才不會鋸齒）。高馬尾、髮際乾淨、兩側長鬢＋分線的長瀏海"""
import pickle,numpy as np,sys
d=pickle.load(open('b/boy_4.pkl','rb')); hd=next(p for p in d['parts'] if p['name']=='head'); old=next(p for p in d['parts'] if p['name']=='hair'); KC=np.array([0,1.710,.045]);
rng=np.random.default_rng(11); D=np.pi/180
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
q=hd['P'].astype(float); P_IN=q.copy(); ax=np.abs(q[:,0]); we=sm(.0745,.083,ax)*sm(1.672,1.688,q[:,1])*(1-sm(1.770,1.785,q[:,1]))*(1-sm(.075,.09,q[:,2])); q[:,0]=np.sign(q[:,0])*(ax-we*(ax-.0745)*.46); q[:,1]-=we*(q[:,1]-1.722)*.10
fr=sm(.01,.06,q[:,2]); lo=sm(1.700,1.625,q[:,1])*(q[:,1]>1.585); CK=float(__import__('os').environ.get('CK','.62'))
for sx in (1,-1):   # 臉頰補肉：顴骨下面那塊凹的填起來，下顎線放圓；下巴短一點
    c=np.array([sx*.056,1.643,.088]); r=(q-c)/np.array([.026,.028,.036]); g=np.exp(-(r*r).sum(1)*.9)*sm(.026,.040,np.abs(q[:,0])); q+=CK*g[:,None]*np.array([sx*.0066,0,.0026]); c=np.array([sx*.055,1.612,.066]); r=(q-c)/np.array([.022,.022,.034]); g=np.exp(-(r*r).sum(1)*.9); q+=CK*g[:,None]*np.array([sx*.0042,-.0005,.0010])
cy=sm(1.628,1.585,q[:,1])*sm(.055,.095,q[:,2])*(q[:,1]>1.555); q[:,1]+=CK*cy*.0032; hd['P']=q.astype(hd['P'].dtype)
_n=np.zeros_like(q); _t=hd['T']; _f=np.cross(q[_t[:,1]]-q[_t[:,0]],q[_t[:,2]]-q[_t[:,0]]); [np.add.at(_n,_t[:,k],_f) for k in range(3)]; _k={}; _key=np.round(hd['P0_'] if 'P0_' in hd else q,5); _i=np.unique(_key,axis=0,return_inverse=True)[1].ravel(); _s=np.zeros((_i.max()+1,3)); np.add.at(_s,_i,_n); _n=_s[_i]; _n/=np.linalg.norm(_n,axis=1,keepdims=True)+1e-12; _n*=np.where((_n*hd['N']).sum(1,keepdims=True)<0,-1,1); _w=(np.clip(np.linalg.norm(q-P_IN,axis=1)/.0012,0,1)*sm(.032,.044,np.abs(q[:,0])))[:,None]; hd['N']=(lambda v:(v/np.linalg.norm(v,axis=1,keepdims=True)).astype(hd['N'].dtype))(hd['N']*(1-_w)+_n*_w); d['extra']['skin']=[.985,1.050,1.085]
P=hd['P'].astype(float); T=hd['T']; ear=((np.abs(P[T][:,:,0])>.0800)&(P[T][:,:,1]<1.734)&(P[T][:,:,1]>1.63)&(P[T][:,:,2]>.000)&(P[T][:,:,2]<.056)).any(1); T=T[~ear];   # 耳朵不算進頭的形狀
A,B,C=P[T[:,0]],P[T[:,1]],P[T[:,2]]; E1,E2=B-A,C-A
dirv=lambda az,el: np.stack([np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)],-1)
NA,NE=128,65; G=np.zeros((NA,NE))
for i in range(NA):
    for j in range(NE):
        v=dirv(i/NA*2*np.pi,(j/(NE-1)-.5)*np.pi); h=np.cross(v,E2); a=(E1*h).sum(1); f=1/np.where(np.abs(a)<1e-14,1e-14,a); s=KC-A; u=f*(s*h).sum(1); q=np.cross(s,E1); w=f*(v*q).sum(1); t=f*(E2*q).sum(1); m=(u>-1e-4)&(w>-1e-4)&(u+w<1.0001)&(t>.02); G[i,j]=min(t[m].max(),.122) if m.any() else np.nan
for _ in range(400):
    bad=np.isnan(G)
    if not bad.any(): break
    st=np.stack([np.roll(G,1,0),np.roll(G,-1,0),np.c_[G[:,1:],G[:,-1:]],np.c_[G[:,:1],G[:,:-1]]]); m_=np.nanmean(np.where(np.isnan(st),np.nan,st),0) if True else 0; G=np.where(bad,m_,G)
from scipy.ndimage import gaussian_filter as _g
_s=_g(G,1.2,mode=('wrap','nearest')); az_=np.abs((np.arange(NA)/NA*2*np.pi+np.pi)%(2*np.pi)-np.pi); w_=((az_>1.3)&(az_<2.1))[:,None]*1.; G=G*(1-w_)+np.maximum(_s,G)*w_
def rad(v):
    v=np.asarray(v,float); v=v/np.linalg.norm(v,axis=-1,keepdims=True); az=np.arctan2(v[...,0],v[...,2])/(2*np.pi)*NA; el=(np.arcsin(np.clip(v[...,1],-1,1))/np.pi+.5)*(NE-1); a=np.floor(az).astype(int); b=np.clip(np.floor(el).astype(int),0,NE-2); u=az-a; w=el-b; g=lambda i,j:G[i%NA,j]; return (g(a,b)*(1-u)+g(a+1,b)*u)*(1-w)+(g(a,b+1)*(1-u)+g(a+1,b+1)*u)*w
def slerp(a,b,t): o=np.arccos(np.clip((a*b).sum(-1),-1,1))[...,None]; return (np.sin((1-t)*o)*a+np.sin(t*o)*b)/np.sin(o)
hl=lambda az:np.interp(np.degrees(np.abs((az+np.pi)%(2*np.pi)-np.pi)),[0,18,36,48,58,68,76,84,92,104,112,121,140,180],[28,28.5,26.5,19,10,0,-8,-8,-8,-10,-17,-28,-38,-43])
TIE=np.array([0,1.791,-.049]); K=(TIE-KC)/np.linalg.norm(TIE-KC)
OP,ON,OT,OU,OC,OF=[],[],[],[],[],[]
def emit(P_,N_,T_,U_,C_,F_): k=sum(len(x) for x in OP); OP.append(P_); ON.append(N_); OT.append(T_); OU.append(U_); OC.append(C_); OF.append(np.array(F_)+k)
def clump(p,n,w,th=.0035,sh=1.,solid=1,slot=0,uc=.5,uw=.42,m=5,flat=0.):   # p 中線 n 外側 w 寬
    p=np.asarray(p,float); n=np.asarray(n,float); k=len(p); t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9; n=n-(n*t).sum(1,keepdims=True)*t; n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9; b=np.cross(t,n); w=np.broadcast_to(w,k); x=np.linspace(-1,1,m); Q=[];NN=[];TT=[];U=[];CC=[]
    for i in range(k):
        for c in x: Q.append(p[i]+b[i]*w[i]*.5*c-n[i]*th*min(1,w[i]/.010)*c*c); q=n[i]+b[i]*c*(1.05-flat); NN.append(q/np.linalg.norm(q)); TT.append(t[i]); U.append([(slot+uc+c*uw)/4,i/(k-1)*.62+.03]); CC.append([sh*(1-.16*c*c),i/(k-1),1.,0. if solid else 1.])
    F=[]
    for i in range(k-1):
        for j in range(m-1): a=i*m+j; F+=[[a,a+m,a+m+1],[a,a+m+1,a+1]]
    emit(np.array(Q),np.array(NN),np.array(TT),np.array(U),np.array(CC),F)
# ---- 底：整片髮面，從髮際到髮束，後腦蓬一點，看不到頭皮
na,nt=112,20; az=np.arange(na)/na*2*np.pi; H0=dirv(az,(hl(az)-1.5)*D); Q=np.zeros((nt,na,3))
vol=lambda t,az:.0045+.0135*np.sin(np.pi*np.clip(t,0,1)**.80)**.9*(1-.25*np.abs(np.sin(az)))
for i in range(nt):
    t=i/(nt-1); v=slerp(H0,np.broadcast_to(K,H0.shape),t); v/=np.linalg.norm(v,axis=1,keepdims=True); Q[i]=KC+v*(rad(v)+(vol(t,az) if t>0 else .0008))[:,None]
dt=np.gradient(Q,axis=0); da=np.roll(Q,-1,1)-np.roll(Q,1,1); nn=np.cross(da,dt); nn/=np.linalg.norm(nn,axis=2,keepdims=True)+1e-9; nn*=np.sign((nn*(Q-KC)).sum(2,keepdims=True)); dt/=np.linalg.norm(dt,axis=2,keepdims=True)+1e-9
uu=np.abs(((np.arange(na)/na*14)%2)-1)*.80+.10; U=np.stack([np.stack([uu/4+(np.arange(na)*0),np.full(na,i/(nt-1)*.55+.03)],1) for i in range(nt)]); CC=np.zeros((nt,na,4)); CC[...,0]=.74; CC[...,1]=np.linspace(0,1,nt)[:,None]; CC[...,2]=.7; CC[...,3]=0
F=[[i*na+j,(i+1)*na+j,(i+1)*na+(j+1)%na] for i in range(nt-1) for j in range(na)]+[[i*na+j,(i+1)*na+(j+1)%na,i*na+(j+1)%na] for i in range(nt-1) for j in range(na)]; emit(Q.reshape(-1,3),nn.reshape(-1,3),dt.reshape(-1,3),U.reshape(-1,2),CC.reshape(-1,4),F)
# ---- 髮際的細毛（有鏤空，讓邊緣是一根一根的）
for i in range(230):
    a=(i+rng.uniform(-.4,.4))/230*2*np.pi; e=hl(a)+rng.uniform(-3.6,1.5); v0=dirv(a,e*D); n_=6; t=np.linspace(0,rng.uniform(.16,.26),n_); v=np.array([slerp(v0,K,x) for x in t]); p=KC+v*(rad(v)+.0012+.0085*(t/t[-1])**.8)[:,None]; clump(p,v,np.interp(t/t[-1],[0,.3,1],[.004,.0085,.0075]),.0008,.86,0,int(rng.integers(0,3)),.5,.46,3,.6)
# ---- 上面一束一束往後梳
for i in range(96):
    a=(i+rng.uniform(-.45,.45))/96*2*np.pi; t0=rng.choice([0,.03,.10,.22,.34],p=[.34,.22,.18,.14,.12]); v0=dirv(a,(hl(a)+1.0)*D); n_=13; t=np.linspace(t0,.985,n_); sw=rng.normal(0,.045); v=np.array([slerp(v0,K,x)+np.cross(slerp(v0,K,x),K)*np.sin(np.pi*x)*sw for x in t]); v/=np.linalg.norm(v,axis=1,keepdims=True); u=(t-t0)/(.985-t0); r_=rng.uniform(.0012,.0052)
    p=KC+v*(rad(v)+vol(t,np.full(n_,a))+r_*np.sin(np.pi*np.clip(u*1.02,0,1))**.6)[:,None]; w=rng.uniform(.013,.022); clump(p,v,np.interp(u,[0,.12,.45,.85,1],[w*.10,w*.72,w,w*.80,w*.35]),.0034,rng.uniform(.80,1.12),1,int(rng.integers(0,3)))
# ---- 分線的長瀏海：從分線往上蓬、往兩邊落，尾巴收尖，露出眉眼
PT=-.16
def bang(a0,e0,a1,e1,w,lift,tw=0.,sh=1.,out=.010,n_=17,th=.0034,ap=.30):
    t=np.linspace(0,1,n_); a=a0+(a1-a0)*t**.82; e=(e0+(e1-e0)*t**1.55)*D; v=dirv(a,e); base=np.maximum(rad(v),rad(dirv(a*.96,e+5*D))-.004); p=KC+v*(base+.0075+lift*np.sin(np.pi*np.clip(t*(1-ap)+ap*.55,0,1))**1.1*(1-.35*t)+out*t**1.6)[:,None]; tt=np.gradient(p,axis=0); b=np.cross(tt/np.linalg.norm(tt,axis=1,keepdims=True),v); n=v+b*tw*t[:,None]; p+=b*(.004*np.sin(t*6+a0*9))[:,None]*t[:,None]
    clump(p,n,np.interp(t,[0,.10,.35,.70,.90,1],[w*.35,w*.8,w,w*.72,w*.32,w*.02]),th,sh,1,int(rng.integers(0,3)))
for sg,S in ((1,[(.02,36,.52,-16,.022,.024),(.08,37,.68,-28,.024,.026),(.17,37,.82,-38,.024,.025),(.28,36,.95,-45,.023,.021),(.42,34,1.05,-48,.022,.016),(.58,30,1.13,-44,.020,.012),(.74,25,1.20,-40,.018,.009),(.12,33,.46,-6,.016,.018),(.36,32,.84,-26,.018,.014)]),(-1,[(.02,36,.38,-10,.020,.023),(.08,37,.56,-24,.023,.025),(.17,37,.72,-34,.023,.024),(.28,36,.86,-42,.022,.020),(.42,34,.98,-46,.021,.015),(.58,30,1.09,-43,.019,.011),(.74,25,1.17,-38,.017,.008),(.13,33,.34,-2,.015,.017),(.36,32,.78,-22,.017,.013)])):
    for a0,e0,a1,e1,w,l in S:
        j=rng.uniform(-.02,.02); bang(PT+sg*a0,e0,PT*.3+sg*a1+j,e1,w,l,sg*.35,rng.uniform(.90,1.08)); bang(PT+sg*(a0+.03),e0-1.5,PT*.3+sg*(a1+rng.uniform(-.10,.08))+j,e1+rng.uniform(-7,5),w*.45,l*1.06,sg*.5,rng.uniform(.95,1.18),.013); 
        if rng.random()<.7: bang(PT+sg*(a0+.05),e0-2,PT*.3+sg*(a1+rng.uniform(-.16,.12))+j,e1+rng.uniform(-10,8),w*.20,l*1.10,sg*.4,1.1,.016,th=.0012)
# 額前幾根細的
for a0,e0,a1,e1,w in ((-.13,33,.05,-3,.0066),(-.18,33,-.36,-8,.0060),(-.10,34,.22,-12,.0050),(-.21,33,-.27,-2,.0042),(-.12,33,-.03,1,.0040)): bang(a0,e0,a1,e1,w,.013,.1,1.05,.004,th=.0012)
# 鬢角：耳朵前面往下收尖的一小束（會動的長鬢另外有）
for sg in (1,-1):
    for a0,e0,a1,e1,w in ((1.14,18,1.24,-34,.012),(1.26,12,1.31,-28,.010),(1.05,22,1.16,-24,.010)): bang(sg*a0,e0,sg*a1,e1,w,.003,0,.92,.002,th=.002,ap=.6)
# ---- 髮束根部：繞一圈收緊
for i in range(26):
    a=i/26*2*np.pi; ex=np.array([1.,0,0]); ez=np.cross(ex,K); r=lambda u:.019*(1-.10*u); t=np.linspace(0,1,7); p=np.array([TIE-K*.016+K*.034*u+(ex*np.sin(a+.5*u)+ez*np.cos(a+.5*u))*(.016+.010*np.sin(np.pi*u)) for u in t]); n=np.array([ex*np.sin(a+.5*u)+ez*np.cos(a+.5*u) for u in t]); clump(p,n,np.full(7,.0085),.002,rng.uniform(.85,1.1),1,int(rng.integers(0,3)))
P_,N_,T_,U_,C_=[np.concatenate([x.reshape(-1,x.shape[-1]) for x in L]) for L in (OP,ON,OT,OU,OC)]; F_=np.concatenate(OF); W=np.zeros((len(P_),old['W'].shape[1]),'f4'); W[:,np.argmax(old['W'][0])]=1
old.update(P=P_.astype('f4'),N=N_.astype('f4'),uv=U_.astype('f4'),T=F_.astype('i8'),W=W,ex=dict(col=C_.astype('f4'),tan=T_.astype('f4'))); d['sheets']=[s for s in d['sheets'] if s['name'] not in('lk0','lk1','lk2','lk3','lk4')]
for s in d['sheets']:
    if s['name']=='hairB': c=s['ex']['cards']; c[:,4]*=.62; c[:,3]=np.clip(c[:,3]+.22,0,1.); v_=np.linspace(0,1,s['P'].shape[0]); hw=np.abs(s['P'][...,0]).max(1); tg=np.interp(v_,[0,.10,.24,.42,.62,.82,1],[.013,.026,.043,.057,.062,.054,.034]); g_=(tg/hw)[:,None]; s['P'][...,0]*=g_; mid=s['rest'][...,0].mean(1,keepdims=True); s['rest'][...,0]=mid+(s['rest'][...,0]-mid)*g_; e_=np.abs(2*c[:,:2].mean(1)-1); c[:,3]*=1-.20*e_**1.4-.10*rng.random(len(c))**2
    elif s['mat']=='hair': c=s['ex']['cards']; c[:,3]=np.clip(c[:,3]+.15,0,1.)
d['extra']['hair']=[.0125,.0108,.0110]; d['extra']['solidHair']=1; pickle.dump(d,open('b/boy_5.pkl','wb')); print('頭髮',len(P_),'點',len(F_),'面')
