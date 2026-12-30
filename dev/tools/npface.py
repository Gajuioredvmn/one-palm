"""村民的臉：加密臉部網格、放上五官位置，讓他們也能眨眼、講話、皺眉。python3 npface.py he woman chief man master"""
import pickle,sys,os,numpy as np
# s 大小, z 嘴唇深度, eL/eR(+x/-x): x,y,半寬,斜；lid 上下半高×2；mouth cx,y,半寬,嘴角高；gap 露齒的縫；chin；slope；brow 內外；wing dx,y；lid 顏色
F=dict(
 he=dict(s=1.0,z=.107,eL=(.0330,1.4390,.0145,.03),eR=(-.0315,1.4387,.0150,-.03),h=(.0024,.0022,.0024,.0022),m=(.0018,1.3620,.0288,.0088),gap=.0090,chin=1.322,bL=(.0165,1.4570,.0520,1.4560),bR=(-.0145,1.4575,-.0470,1.4565),w=(.0215,1.4000),lid='c08a6c'),
 woman=dict(s=.98,z=.117,eL=(.0318,1.4700,.0148,.04),eR=(-.0322,1.4703,.0148,-.04),h=(.0046,.0042,.0046,.0042),m=(0,1.4018,.0275,.0004),gap=0,chin=1.361,bL=(.0140,1.4860,.0510,1.4865),bR=(-.0140,1.4865,-.0510,1.4870),w=(.0180,1.4300),lid='b78a6e'),
 chief=dict(s=1.02,z=.125,eL=(.0300,1.4815,.0130,-.05),eR=(-.0320,1.4815,.0140,.05),h=(.0036,.0036,.0036,.0036),m=(.0005,1.4022,.0290,-.0004),gap=0,chin=1.362,bL=(.0200,1.5035,.0520,1.5050),bR=(-.0200,1.5045,-.0540,1.5060),w=(.0215,1.4380),lid='9a7058'),
 man=dict(s=1.0,z=.104,eL=(.0322,1.5058,.0148,.03),eR=(-.0332,1.5058,.0148,-.03),h=(.0042,.0038,.0042,.0038),m=(.0008,1.4320,.0275,.0006),gap=0,chin=1.392,bL=(.0145,1.5225,.0545,1.5225),bR=(-.0165,1.5230,-.0570,1.5225),w=(.0190,1.4615),lid='9c6a50'),
 master=dict(s=1.05,z=.0945,eL=(.0360,1.5842,.0150,-.10),eR=(-.0360,1.5842,.0150,.12),h=(.0030,.0026,.0032,.0028),m=(.0005,1.5060,.0300,.0002),gap=0,chin=1.470,bL=(.0200,1.6085,.0530,1.6050),bR=(-.0245,1.6085,-.0500,1.6045),w=(.0245,1.5400),lid='b27c62'),
 kid=dict(s=.86,z=.0785,eL=(.0302,1.0738,.0132,.02),eR=(-.0268,1.0738,.0135,-.02),h=(.0036,.0032,.0036,.0032),m=(.0016,1.0170,.0225,.0002),gap=0,chin=.984,bL=(.0155,1.0932,.0490,1.0945),bR=(-.0110,1.0925,-.0430,1.0940),w=(.0160,1.0425),lid='b68f7b'))
def refine(p,sel,thr):
    """把 sel(中點) 為真而且太長的邊從中間切開，切到都夠短"""
    P,T,uv,N,W=[np.asarray(p[k],float) for k in('P','T','uv','N','W')]; T=T.astype(int); C=np.asarray(p['ex'].get('col',np.ones((len(P),4))),float)
    for it in range(4):
        E=np.sort(np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),1); U,inv=np.unique(E,axis=0,return_inverse=True); inv=inv.ravel(); mid=(P[U[:,0]]+P[U[:,1]])/2; L=np.linalg.norm(P[U[:,0]]-P[U[:,1]],axis=1); cut=(L>thr(mid))&sel(mid)
        if not cut.any(): break
        # 兩邊接縫位置一樣，切法才會一樣
        idx=np.full(len(U),-1); idx[cut]=len(P)+np.arange(cut.sum()); a,b=U[cut].T; f=lambda X:(X[a]+X[b])/2
        n=f(N); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9; P=np.r_[P,f(P)]; uv=np.r_[uv,f(uv)]; N=np.r_[N,n]; W=np.r_[W,f(W)]; C=np.r_[C,f(C)]
        m=idx[inv].reshape(3,-1).T; k=(m>=0).sum(1); O=[T[k==0]]
        for r in range(3):   # 轉到標準排法
            t=np.roll(T,-r,1); q=np.roll(m,-r,1); A,B,D=t.T; x,y,z=q.T
            s=(k==1)&(x>=0); O+=[np.c_[A,x,D][s],np.c_[x,B,D][s]]
            s=(k==2)&(z<0); O+=[np.c_[x,B,y][s],np.c_[A,x,y][s],np.c_[A,y,D][s]]
            if r==0: s=k==3; O+=[np.c_[A,x,z][s],np.c_[x,B,y][s],np.c_[z,y,D][s],np.c_[x,y,z][s]]
        T=np.concatenate(O)
    q=dict(p); q.update(P=P.astype('f4'),T=T,uv=uv.astype('f4'),N=N.astype('f4'),W=W.astype('f4')); q['ex']=dict(p['ex'],col=C); return q
for w in sys.argv[1:]:
    d=pickle.load(open(f'b/{w}_1.pkl','rb')); f=F[w]; p=d['parts'][0]; mx,my,mw,mc=f['m']; e0,e1=f['eL'],f['eR']; ey=(e0[1]+e1[1])/2; s=f['s']
    sel=lambda c:(c[:,2]>.045)&(np.abs(c[:,0])<.075)&(c[:,1]>f['chin']-.03)&(c[:,1]<ey+.045)
    def thr(c):
        dm=np.maximum(np.abs(c[:,0]-mx)-mw*1.05,0)+np.maximum(np.abs(c[:,1]-my-mc*.5)-.007-f['gap'],0); de=np.minimum(np.hypot(np.maximum(np.abs(c[:,0]-e0[0])-e0[2],0),np.maximum(np.abs(c[:,1]-e0[1])-.004,0)),np.hypot(np.maximum(np.abs(c[:,0]-e1[0])-e1[2],0),np.maximum(np.abs(c[:,1]-e1[1])-.004,0))); return np.minimum(.0021+dm*.45,.0034+de*.35).clip(.0021,.0065)
    q=refine(p,sel,thr); print(w,len(p['P']),'→',len(q['P'])); d['parts'][0]=q; z0=f['z']-.098*s
    a=[f['chin']-.055,s,f['gap'],.098, *e0,*e1, *f['h'], mx,my,mw,mc, .007,.010,f['chin'],0, *f['bL'],*f['bR'], f['w'][0],f['w'][1],f['w'][1]-.004,ey+.004, .041*s,f['w'][1]-.004,.057*s,my-.008, .001,.003,.006,ey+.02]
    d['extra']['face']=dict(k=1,y=0,z=float(z0),f=[float(x) for x in a],lid=f['lid']); pickle.dump(d,open(f'b/{w}_2.pkl','wb')); os.system(f'python3 pack.py b/{w}_2.pkl {w} | tail -1')
