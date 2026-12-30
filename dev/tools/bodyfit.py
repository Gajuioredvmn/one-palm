"""主角素體：從標準成年男性出發，調到目標比例。寫 bodyfit.json（MakeHuman 目標與份量）"""
import numpy as np,mh,json; from scipy.optimize import minimize; from scipy.spatial import ConvexHull
PM='macrodetails/'; UM=PM+'universal-male-young-'; M='measure/measure-'
MUS=.62; BASE=[(PM+'asian-male-young',1),(UM+'averagemuscle-averageweight',1-MUS),(UM+'maxmuscle-averageweight',MUS),(PM+'proportions/male-young-averagemuscle-averageweight-idealproportions',.35*(1-MUS)),(PM+'proportions/male-young-maxmuscle-averageweight-idealproportions',.35*MUS),('torso/torso-vshape-incr',.22)]
P2=['upperleg-height','lowerleg-height','waisttohip-dist','napetowaist-dist','neck-height','neck-circ','shoulder-dist','bust-circ','waist-circ','hips-circ','thigh-circ','knee-circ','calf-circ','ankle-circ','upperarm-length','lowerarm-length']
o=mh.obj(); V0=o[0].copy(); BD=np.unique(np.concatenate([f for f,g in zip(o[1],o[2]) if g=='body'])); S=json.load(open(mh.D+'rigs/default.mhskel')); SRC={r[0]:r[2] for r in mh.RIG}; W=json.load(open(mh.D+'rigs/default_weights.mhw'))['weights']; bones=S['bones']
aw=np.zeros(len(V0)); 
for b,l in W.items():
    if any(k in b for k in('upperarm','lowerarm','wrist','finger','metacarpal')): a=np.array(l); aw[a[:,0].astype(int)]+=a[:,1]
def T(n): Z=np.zeros_like(V0); I,X=mh.target(n); Z[I]=X; return Z
B=V0+sum(T(n)*w for n,w in BASE); DU=[T(M+p+'-incr') for p in P2]; DD=[T(M+p+'-decr') for p in P2]
hull=lambda q:ConvexHull(q).area if len(q)>5 else 0
def meas(V):
    X=V[BD]; y0=X[:,1].min(); H=X[:,1].max()-y0; X=(X-[0,y0,0])/H; a=aw[BD]; J=lambda k:(V[S['joints'][SRC[k]+'____head']].mean(0)-[0,y0,0])/H; T_=X[a<.3]; o={}
    hip,kn,an,sh,nk=J('thighL'),J('shinL'),J('footL'),J('uarmL'),J('head')
    leg=lambda y:hull(X[(np.abs(X[:,1]-y)<.0065)&(X[:,0]>.003)&(a<.3)][:,[0,2]]); wid=lambda y:np.ptp(T_[np.abs(T_[:,1]-y)<.0065][:,0]); cir=lambda y:hull(T_[np.abs(T_[:,1]-y)<.0065][:,[0,2]])
    cr=X[(np.abs(X[:,0])<.0065)&(X[:,1]>.36)&(X[:,1]<.58)][:,1].min(); o['crotch']=cr; o['knee']=kn[1]; o['sh']=sh[1]; o['head']=nk[1]; o['delt']=np.ptp(X[np.abs(X[:,1]-sh[1]+.017)<.012][:,0]); o['chestw']=max(wid(y) for y in np.arange(sh[1]-.085,sh[1]-.045,.01)); o['chest']=max(cir(y) for y in np.arange(sh[1]-.085,sh[1]-.045,.01)); o['waist']=min(cir(y) for y in np.arange(hip[1]+.06,sh[1]-.11,.01)); o['hipw']=max(wid(y) for y in np.arange(cr+.005,hip[1]+.03,.01)); o['thigh']=leg(cr-.018); o['kneeC']=leg(kn[1]); o['calf']=max(leg(y) for y in np.arange(an[1]+.45*(kn[1]-an[1]),an[1]+.85*(kn[1]-an[1]),.01)); o['ankle']=min([q for q in[leg(y) for y in np.arange(an[1]+.02,an[1]+.30*(kn[1]-an[1]),.008)] if q>0] or[0]); o['shj']=2*sh[0]; o['uarm']=np.linalg.norm(J('larmL')-sh); o['farm']=np.linalg.norm(J('handL')-J('larmL')); o['neckC']=min(hull(X[(np.abs(X[:,1]-y)<.0065)&(np.abs(X[:,0])<.06)][:,[0,2]]) for y in np.arange(nk[1]-.045,nk[1]-.01,.008)); return o
TG=dict(crotch=(.470,30),knee=(.281,30),sh=(.806,8),delt=(.268,0),chestw=(.188,8),chest=(.555,4),waist=(.428,8),hipw=(.208,6),thigh=(.330,6),kneeC=(.210,6),calf=(.222,8),ankle=(.128,8),shj=(.218,18),uarm=(.146,16),farm=(.141,12),neckC=(.235,4),head=(.905,0))
def mk(x): return B+sum((DU[i] if v>0 else DD[i])*abs(v) for i,v in enumerate(x) if abs(v)>1e-4)
BND={'neck-height':(-.05,.15),'neck-circ':(-.75,0),'hips-circ':(-.15,.25),'waisttohip-dist':(-.5,.35),'waist-circ':(-1.,0.),'shoulder-dist':(-.45,.2),'bust-circ':(0,.5),'ankle-circ':(0,.6),'thigh-circ':(0,.6)}
if __name__=='__main__':
    def cost(x): m=meas(mk(x)); return sum((w*(m[k]-t)*10)**2 for k,(t,w) in TG.items())+.02*float((x**2).sum())
    x=np.zeros(len(P2)); print('start',{k:round(v,3) for k,v in meas(B).items()}); r=minimize(cost,x,method='Powell',bounds=[BND.get(p,(-1.,1.)) for p in P2],options=dict(maxiter=6,xtol=1e-2,ftol=1e-3)); x=r.x; m=meas(mk(x)); print({k:(round(v,3),TG[k][0]) for k,v in m.items()}); mix=BASE+[(M+p+('-incr' if v>0 else '-decr'),round(abs(float(v)),3)) for p,v in zip(P2,x) if abs(v)>.01]; json.dump(mix,open('bodyfit.json','w'),indent=0); print([(p,round(float(v),2)) for p,v in zip(P2,x)])
