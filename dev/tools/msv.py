"""python3 msv.py pkl out y0 y1 [cut-exprs]：無光貼圖的正、側、後三視圖（含線框）"""
import pickle,numpy as np,sys; from PIL import Image
def rast(P,T,uv,tx,view,y0,y1,S=2600,half=.16,cz=.03,cull=None):
    a=np.radians(view); R=np.array([[np.cos(a),0,-np.sin(a)],[0,1,0],[np.sin(a),0,np.cos(a)]]); Q=(P-[0,0,cz])@R.T; A=Q[T]; k=(A[...,1].max(1)>y0)&(A[...,1].min(1)<y1); T=T[k]; A=A[k]; U=uv[T]
    H,W=int((y1-y0)*S),int(2*half*S); Z=np.full((H,W),-9.); I=np.zeros((H,W,3))+40; nn=np.cross(A[:,1]-A[:,0],A[:,2]-A[:,0]); nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-12; L=.55+.45*np.clip(nn@np.array([.35,.5,.8]),0,1)
    for t in range(len(T)):
        a_=np.c_[(A[t,:,0]+half)*S,(y1-A[t,:,1])*S]; mn=np.maximum(np.floor(a_.min(0)).astype(int),0); mx=np.minimum(np.ceil(a_.max(0)).astype(int),[W-1,H-1])
        if (mx<mn).any() or nn[t,2]<0 and cull: continue
        gx,gy=np.meshgrid(np.arange(mn[0],mx[0]+1),np.arange(mn[1],mx[1]+1)); e1,e2=a_[1]-a_[0],a_[2]-a_[0]; D=e1[0]*e2[1]-e1[1]*e2[0]
        if abs(D)<1e-9: continue
        qx,qy=gx-a_[0,0],gy-a_[0,1]; u=(qx*e2[1]-qy*e2[0])/D; v=(e1[0]*qy-e1[1]*qx)/D; m=(u>=-1e-6)&(v>=-1e-6)&(u+v<=1+1e-6)
        if not m.any(): continue
        z=A[t,0,2]+u*(A[t,1,2]-A[t,0,2])+v*(A[t,2,2]-A[t,0,2]); X,Y,zz=gx[m],gy[m],z[m]; o=zz>Z[Y,X]; X,Y,zz,uu,vv=X[o],Y[o],zz[o],u[m][o],v[m][o]; Z[Y,X]=zz; q=U[t,0]+uu[:,None]*(U[t,1]-U[t,0])+vv[:,None]*(U[t,2]-U[t,0]); I[Y,X]=tx[np.clip((q[:,1]%1*tx.shape[0]).astype(int),0,tx.shape[0]-1),np.clip((q[:,0]%1*tx.shape[1]).astype(int),0,tx.shape[1]-1)]*L[t]
    return I,Z
if __name__=='__main__':
    d=pickle.load(open(sys.argv[1],'rb')); p=d['parts'][0]; y0,y1=float(sys.argv[3]),float(sys.argv[4]); tx=np.asarray(Image.open(sys.argv[5]).convert('RGB')).astype(float); T=p['T']
    if len(sys.argv)>6: C=p['P'][T].mean(1); x,y,z=C.T; T=T[eval(sys.argv[6])]
    half=float(sys.argv[7]) if len(sys.argv)>7 else .16; S=1800 if half<.2 else 900
    Image.fromarray(np.clip(np.hstack([rast(p['P'],T,p['uv'],tx,v,y0,y1,S,half)[0] for v in (0,-45,-90,180)]),0,255).astype('u1')).save(sys.argv[2])
