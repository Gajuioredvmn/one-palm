"""拳頭收緊：四指再捲進去一點、拇指壓到手指上（算到剛好貼著、不穿進去）。python3 fisttight.py → 改寫 b/fist_*.npz"""
from fistlib import *; from scipy.spatial import cKDTree; from scipy.spatial.transform import Rotation as Ro; from scipy.optimize import minimize
CH={'thumb':['thumb_metacarpal','thumb_proximal','thumb_distal'],**{f:[f+'_proximal',f+'_middle',f+'_distal'] for f in ('index','middle','ring','little')}}
for hand in ('hero','f1','f2','f3','foe'):
    import os,shutil; raw=f'b/fist0_{hand}.npz'
    if not os.path.exists(raw): shutil.copy(f'b/fist_{hand}.npz',raw)
    z=dict(np.load(raw)); G=load(f'b/hand_{hand}.glb'); nm=list(z['names']); O=np.linalg.inv(G['ib']); J={n:O[i][:3,3] for i,n in enumerate(G['nm'])}; w=G['w']/G['w'].sum(1,keepdims=True); W=np.zeros((len(w),21)); [np.add.at(W,(np.arange(len(w)),G['ji'][:,k]),w[:,k]) for k in range(4)]
    D0={n:z['D'][i] for i,n in enumerate(nm)}; B=G['P']+z['delta']; T=G['idx']; uq,fi,iv=np.unique(np.round(G['P']*1e6).astype(int),axis=0,return_index=True,return_inverse=True); iv=iv.ravel(); tt=iv[T]
    def pose_(D):
        X={n:np.eye(4) for n in nm}
        for f,c in CH.items():
            q='hand'
            for n in c: p=X[q][:3,:3]@J[n]+X[q][:3,3]; m=np.eye(4); m[:3,:3]=D[n]; m[:3,3]=p-D[n]@J[n]; X[n]=m; q=n
        XM=np.array([X[n] for n in nm]); Av=np.einsum('nj,jab->nab',W,XM); return np.einsum('nab,nb->na',Av[:,:3,:3],B)+Av[:,:3,3],Av
    wf={f:W[:,[nm.index(k) for k in c]].sum(1) for f,c in CH.items()}; 
    # 四指：繞著自己的關節軸多彎一點
    D=dict(D0); f0=J['middle_proximal']-J['hand']; f0/=np.linalg.norm(f0); nn=np.cross(J['index_proximal']-J['hand'],J['little_proximal']-J['hand']); nn/=np.linalg.norm(nn); nn*=np.sign(nn[2]) or 1; lx=np.cross(f0,nn)
    def curl(ad):
        D=dict(D0)
        for f in ('index','middle','ring','little'):
            c=CH[f]; s=0
            for n,a in zip(c,ad): 
                s+=a; R=D0[n]; ax=D0[c[0]]@lx; ax/=np.linalg.norm(ax); D[n]=Ro.from_rotvec(ax*np.radians(s)).as_matrix()@R
        return D
    pl=(wf['thumb']<.05)&(sum(wf[f] for f in ('index','middle','ring','little'))<.05)&(G['P'][:,1]>.005)
    def pen(Q,a,b):   # b 的點有多少在 a 的表面裡面
        n=vn(Q[fi],tt)[iv]; t=cKDTree(Q[a]); d,i=t.query(Q[b]); s=((Q[b]-Q[a][i])*n[a][i]).sum(1); return s,d
    D1=dict(D0); KK={}
    for f in ('index','middle','ring','little'):
        tp=np.where(W[:,nm.index(f+'_distal')]>.6)[0]; done=None
        for k in np.arange(0,31,2.):
            E=curl((k*.45,k*1.0,k*.35)); D_=dict(D1); [D_.__setitem__(c,E[c]) for c in CH[f]]; Q,_=pose_(D_); s_,d_=pen(Q,np.where(pl|(wf['thumb']>.3)&(W[:,nm.index('thumb_distal')]<.05)&(W[:,nm.index('thumb_proximal')]<.2))[0],tp); q=np.percentile(s_[d_<.02],3) if (d_<.02).sum()>4 else 9
            if q<-.0015: break
            done=(k,D_,q)
        if done: KK[f]=(done[0],round(done[2]*1000,1)); D1=done[1]
    Q,_=pose_(D1); print(hand,'各指多捲、指尖到掌心',KK)
    th=np.where(W[:,[nm.index(c) for c in CH['thumb'][1:]]].sum(1)>.6)[0]; fg=np.where((wf['index']>.6)|(wf['middle']>.6)|(wf['ring']>.6))[0]; pad=np.where(W[:,nm.index('thumb_distal')]>.7)[0]; Nq=vn(Q[fi],tt)[iv]; tf=cKDTree(Q[fg])
    def app(x):
        D=dict(D1); R=Ro.from_rotvec(np.radians(x[:3])).as_matrix(); D['thumb_metacarpal']=R@D1['thumb_metacarpal']; a1=D1['thumb_proximal']@np.array([0,0,1.]); dd=J['thumb_distal']-J['thumb_proximal']; dd/=np.linalg.norm(dd)
        ax=np.cross(D1['thumb_distal']@dd,D1['thumb_proximal']@dd); ax/=max(np.linalg.norm(ax),1e-9); ax=-ax; D['thumb_proximal']=R@Ro.from_rotvec(ax*np.radians(x[3])).as_matrix()@D1['thumb_proximal']; D['thumb_distal']=R@Ro.from_rotvec(ax*np.radians(x[3]+x[4])).as_matrix()@D1['thumb_distal']; return D
    def cost(x):
        Q2,_=pose_(app(x)); d,i=tf.query(Q2[th]); s=((Q2[th]-Q[fg][i])*Nq[fg][i]).sum(1); pn=np.minimum(s,0)*(d<.012); dp,ip=tf.query(Q2[pad]); sp=((Q2[pad]-Q[fg][ip])*Nq[fg][ip]).sum(1); near=np.sort(dp)[:max(8,len(dp)//4)].mean()
        return near*1000*3+(pn**2).mean()*1e6*6+np.sort(d)[:len(d)//3].mean()*1000*1.2+.0022*(np.array(x[:3])**2).sum()+.0012*(x[3]**2+x[4]**2)
    r=min((minimize(cost,x0,method='Nelder-Mead',options=dict(maxiter=420,xatol=.15,fatol=.01,initial_simplex=np.array([x0]+[np.array(x0)+np.eye(5)[j]*9 for j in range(5)]))) for x0 in ([0,0,0,0,0],[10,0,0,0,0],[-10,0,0,8,8])),key=lambda r:r.fun); D2=app(r.x); Q2,Av=pose_(D2); d,i=tf.query(Q2[th]); s=((Q2[th]-Q[fg][i])*Nq[fg][i]).sum(1); print('  拇指',r.x.round(1),'代價',round(cost([0]*5),2),'→',round(r.fun,2),'最深 公釐',round((s*(d<.012)).min()*1000,1))
    z['D']=np.array([D2.get(n,np.eye(3)) for n in nm]); nt=vn(Q2[fi],tt)[iv]; N1=np.einsum('nba,nb->na',Av[:,:3,:3],nt); N1/=np.maximum(np.linalg.norm(N1,axis=1,keepdims=True),1e-9); y=G['P'][:,1]; kk=np.clip((y+.004)/.030,0,1); kk=((kk*kk*(3-2*kk))*(1-W[:,nm.index('forearm')]))[:,None]; N1=N1*kk+G['N']*(1-kk); z['N1']=N1/np.maximum(np.linalg.norm(N1,axis=1,keepdims=True),1e-9); np.savez(f'b/fist_{hand}.npz',**z)
    if hand in ('hero','foe'):
        V=[np.array(v,float) for v in ([0,0,1],[0,0,-1],[1,.1,.2],[-1,.1,.2],[.2,1,.1],[.7,.3,.7])]; S=Image.new('RGB',(1800,300)); c=J['middle_proximal']-np.array([0,.015,0]); [S.paste(render(Q2,T,v,S=300,c=c,sz=.075),(300*i,0)) for i,v in enumerate(V)]; S.save(f'r/fm_{hand}.png')
