# 原模型靜態近看：restv.py out cx cy cz size ang[,ang..] ；顏色=貼圖，背面塗紅
import sys,pickle,numpy as np
from PIL import Image
out=sys.argv[1]; c=np.array(list(map(float,sys.argv[2:5]))); sz=float(sys.argv[5]); A=list(map(float,sys.argv[6].split(',')))
import os
d=pickle.load(open(os.environ.get('PKL','b/master_5.pkl'),'rb')); w=d['parts'][int(os.environ.get('PT','0'))]; print([(p['name'],len(p['P'])) for p in d['parts']]); P=w['P']-c; T=w['T']; uv=w['uv']; b=np.asarray(Image.open(os.environ.get('TX','web/assets/master_wb.webp')).convert('RGB'),float); H,W=b.shape[:2]; N=460; R=[]
for a in A:
    a=np.radians(a); r=np.array([np.cos(a),0,-np.sin(a)]); f=np.array([np.sin(a),0,np.cos(a)]); X=(P@r/sz*.5+.5)*N; Y=(.5-P[:,1]/sz*.5)*N; Z=P@f
    I=np.zeros((N,N,3)); ZB=np.full((N,N),-9.)
    for t in T:
        x,y=X[t],Y[t]
        if x.max()<0 or x.min()>N or y.max()<0 or y.min()>N: continue
        x0,x1=max(0,int(x.min())),min(N-1,int(x.max())+1); y0,y1=max(0,int(y.min())),min(N-1,int(y.max())+1); gx,gy=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1)); D=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0])
        if abs(D)<1e-9: continue
        u=((gx-x[0])*(y[2]-y[0])-(x[2]-x[0])*(gy-y[0]))/D; v=((x[1]-x[0])*(gy-y[0])-(gx-x[0])*(y[1]-y[0]))/D; k=(u>=-.01)&(v>=-.01)&(u+v<=1.01)
        z=Z[t[0]]*(1-u-v)+Z[t[1]]*u+Z[t[2]]*v; S=ZB[y0:y1+1,x0:x1+1]; k&=z>S
        if not k.any(): continue
        S[k]=z[k]; q=uv[t[0]]*(1-u-v)[...,None]+uv[t[1]]*u[...,None]+uv[t[2]]*v[...,None]; col=b[np.clip((q[...,1]*H).astype(int),0,H-1),np.clip((q[...,0]*W).astype(int),0,W-1)]
        if D>0: col=col*.4+np.array([150,0,0])
        I[y0:y1+1,x0:x1+1][k]=col[k]
    R.append(I)
Image.fromarray(np.clip(np.hstack(R),0,255).astype(np.uint8)).save(out)
