"""右手腕也纏一圈布：把左手那圈照鏡子搬過去，手和前臂的接縫就藏在布裡面（纏手布本來就是兩隻手都有）"""
import pickle,numpy as np; from PIL import Image
d=pickle.load(open('b/boy_g.pkl','rb')); W=d['parts'][1]; P,T,uv,N,w=[np.asarray(W[k]) for k in('P','T','uv','N','W')]; nm=d['names']; jp=np.asarray(d['jp'])
if d['extra'].get('cuff'): raise SystemExit('已經有了')
wn=np.asarray(Image.open('web/assets/boy_wn.webp').convert('RGB'))/255.; h_,w_=wn.shape[:2]; sk=wn[np.clip((uv[:,1]*h_).astype(int),0,h_-1),np.clip((uv[:,0]*w_).astype(int),0,w_-1),2]
E,H=jp[nm.index('larmL')],jp[nm.index('handL')]; ax=H-E; L=np.linalg.norm(ax); ax/=L; t=(P-E)@ax/L; rad=np.linalg.norm(P-E-np.outer((P-E)@ax,ax),axis=1); sel=(P[:,0]>0)&(t>.70)&(t<1.25)&(rad<.075)&(sk<.80); ts=t[sel]; print(sel.sum(),ts.min(),ts.max())
kt=np.where(sel[T].all(1))[0]; vi=np.unique(T[kt]); mp=-np.ones(len(P),int); mp[vi]=np.arange(len(vi)); Q=P[vi].copy(); Nq=N[vi].copy(); wq=w[vi]; c=E+np.outer((Q-E)@ax,ax); Q=c+(Q-c)*1.05; Q[:,0]*=-1; Nq[:,0]*=-1
# 每個方向都要比右手腕粗一點點，布才會包在外面
Ha=d['parts'][4]; E2,H2=E*[-1,1,1],H*[-1,1,1]; a2=(H2-E2)/L; A=np.vstack([P[P[:,0]<0],np.asarray(Ha['P'])[np.asarray(Ha['P'])[:,0]<0]]); f1=np.cross(a2,[0,0,1.]); f1/=np.linalg.norm(f1); f2=np.cross(a2,f1)
def cyl(X): r=X-E2; t=r@a2; r=r-np.outer(t,a2); return t,np.arctan2(r@f2,r@f1),np.linalg.norm(r,axis=1)
ta,aa,ra=cyl(A); ok=(ta>.1)&(ta<.32)&(ra<.07); ta,aa,ra=ta[ok],aa[ok],ra[ok]; tq,aq,rq=cyl(Q); rn=rq.copy()
for i in range(len(Q)):
    s_=(abs(ta-tq[i])<.012)&(abs((aa-aq[i]+np.pi)%(2*np.pi)-np.pi)<.42)
    if s_.any(): rn[i]=max(rq[i],ra[s_].max()+.0035)
from scipy.spatial import cKDTree
for _ in range(3): kd=cKDTree(Q); nb=kd.query_ball_point(Q,.014); rn=np.maximum(rn,[np.mean(rn[b]) for b in nb])
print('外擴',(rn-rq).max()*1000,'mm'); r=Q-E2; tt=r@a2; r=r-np.outer(tt,a2); Q=E2+np.outer(tt,a2)+r*(rn/rq)[:,None]
wm=np.zeros_like(wq)
for i,n in enumerate(nm):
    m=n[:-1]+'R' if n.endswith('L') else n[:-1]+'L' if n.endswith('R') else n
    wm[:,nm.index(m) if m in nm else i]+=wq[:,i]
T2=mp[T[kt]][:,[0,2,1]]+len(P); W['P']=np.vstack([P,Q]); W['N']=np.vstack([N,Nq]); W['uv']=np.vstack([uv,uv[vi]]); W['W']=np.vstack([w,wm]); W['T']=np.vstack([T,T2]); W['ex']['col']=np.vstack([np.asarray(W['ex']['col']),np.asarray(W['ex']['col'])[vi]]); d['extra']['cuff']=1; print('加',len(vi),'點',len(T2),'面'); pickle.dump(d,open('b/boy_g.pkl','wb'))
