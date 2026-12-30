"""把主角袖子上半截（肩到手肘下面）的大凹陷撫平：python3 sleeve.py in.pkl out.pkl"""
import pickle,sys,numpy as np; from scipy.ndimage import gaussian_filter1d as gf; from cc import vn
d=pickle.load(open(sys.argv[1],'rb')); N=d['names']; jp=np.array(d['jp']); ix=N.index
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
for p in d['parts']:
    if p['name'] not in ('robe',): continue
    P=np.asarray(p['P'],float).copy(); W=np.asarray(p['W']); 
    for s in 'LR':
        a,e,h=[jp[ix(k+s)] for k in ('uarm','larm','hand')]; aw=W[:,[ix(k+s) for k in N and [n[:-1] for n in N if n[-1]==s and n[:4] in('uarm','larm')]]].sum(1)
        for (q0,q1,t0) in ((a,e,0),(e,h,1)):
            pass
        # 沿著手臂的參數 t：0 肩、1 肘、2 腕
        def par(X):
            d1=e-a; d2=h-e; t1=np.clip(((X-a)@d1)/(d1@d1),-.2,1); t2=np.clip(((X-e)@d2)/(d2@d2),0,1.2); c1=a+np.outer(t1,d1); c2=e+np.outer(t2,d2); r1=np.linalg.norm(X-c1,axis=1); r2=np.linalg.norm(X-c2,axis=1); use=(r2<r1)&(t2>0); t=np.where(use,1+t2,t1); c=np.where(use[:,None],c2,c1); ax=np.where(use[:,None],d2/np.linalg.norm(d2),d1/np.linalg.norm(d1)); return t,c,ax
        m=np.where(aw>.35)[0]; t,c,ax=par(P[m]); v=P[m]-c; r=np.linalg.norm(v,axis=1); up=np.array([0,0,1.]); ex=up-ax*(ax@up)[:,None]; ex/=np.linalg.norm(ex,axis=1)[:,None]; ey=np.cross(ax,ex); th=np.arctan2((v*ey).sum(1),(v*ex).sum(1))
        nt,na=30,28; G=np.zeros((nt,na)); C=np.zeros((nt,na)); ti=np.clip((t+.2)/2.4*nt,0,nt-1).astype(int); ai=((th+np.pi)/(2*np.pi)*na).astype(int)%na; np.add.at(G,(ti,ai),r); np.add.at(C,(ti,ai),1)
        for _ in range(3): G=gf(gf(G,1.5,axis=0,mode='nearest'),2.2,axis=1,mode='wrap'); C=gf(gf(C,1.5,axis=0,mode='nearest'),2.2,axis=1,mode='wrap')
        R=G/np.maximum(C,1e-6); rs=R[ti,ai]; w=.78*ss(.02,.22,t)*(1-ss(1.15,1.55,t))*ss(.35,.8,aw[m]); nr=r+(np.maximum(rs,r*.9)-r)*w; P[m]=c+v*(nr/np.maximum(r,1e-6))[:,None]; print(s,'最大補',((nr-r)*1000).max().round(1),'mm 最大削',((nr-r)*1000).min().round(1),'mm')
    p['P']=P.astype('f4'); n=vn(P,np.asarray(p['T'])); p['N']=np.asarray(n,'f4')
pickle.dump(d,open(sys.argv[2],'wb'))
