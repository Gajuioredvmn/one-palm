"""頭的正面攤平圖：planar(who) → 顏色、深度、座標（傷妝、定位用）"""
import pickle,numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates,gaussian_filter
def planar(pkl,tex,W=1024,H=1024,sx=.20):
    d=pickle.load(open(pkl,'rb')); hd=next(p for p in d['parts'] if p['name']=='head'); F=d['extra']['face']; k,ty,tz=F['k'],F['y'],F['z']; f=np.array(F['f']).reshape(11,4)
    key=[q for q in hd if q in('P','V','pos','p')]; P=hd['P'] if 'P' in hd else hd[key[0]]; Q=(P-np.array([0,ty,tz]))/k; UV=hd.get('UV',hd.get('uv')); T=hd['T']
    cx=f[4][0]; cy=(f[1][1]+f[4][1])/2; px=sx/W; x0=cx-sx/2; y1=cy+sx/2
    Z=np.full((H,W),-9.); U=np.zeros((H,W,2))
    a,b,c=Q[T[:,0]],Q[T[:,1]],Q[T[:,2]]; n=np.cross(b-a,c-a)
    for i in np.where((n[:,2]>0)&(a[:,2]>-.03)&(np.abs(a[:,0]-cx)<sx*.55)&(np.abs(a[:,1]-cy)<sx*.55))[0]:
        t=np.array([[(q[0]-x0)/px,(y1-q[1])/px] for q in (a[i],b[i],c[i])]); lo=np.maximum(np.floor(t.min(0)).astype(int),0); hi=np.minimum(np.ceil(t.max(0)).astype(int)+1,[W,H])
        if (hi<=lo).any(): continue
        X,Y=np.meshgrid(np.arange(lo[0],hi[0])+.5,np.arange(lo[1],hi[1])+.5); D=(t[1]-t[0]); E=(t[2]-t[0]); det=D[0]*E[1]-D[1]*E[0]
        if abs(det)<1e-9: continue
        u=((X-t[0,0])*E[1]-(Y-t[0,1])*E[0])/det; v=((Y-t[0,1])*D[0]-(X-t[0,0])*D[1])/det; m=(u>=-.02)&(v>=-.02)&(u+v<=1.02); z=a[i,2]+u*(b[i,2]-a[i,2])+v*(c[i,2]-a[i,2]); S=Z[lo[1]:hi[1],lo[0]:hi[0]]; m&=z>S
        S[m]=z[m]; q=UV[T[i]]; U[lo[1]:hi[1],lo[0]:hi[0]][m]=(q[0]+u[...,None]*(q[1]-q[0])+v[...,None]*(q[2]-q[0]))[m]
    C=np.asarray(Image.open(tex).convert('RGB')).astype(float)/255; h,w=C.shape[:2]; col=np.stack([map_coordinates(C[...,j],[U[...,1]*h-.5,U[...,0]*w-.5],order=1,mode='wrap') for j in range(3)],-1); col[Z<-8]=0
    return dict(col=col,Z=Z,f=f,x0=x0,y1=y1,px=px,k=k,uv=U,cx=cx,cy=cy)
if __name__=='__main__':
    d=pickle.load(open('b/boy_4.pkl','rb')); hd=next(p for p in d['parts'] if p['name']=='head'); print({q:getattr(v,'shape',v) for q,v in hd.items()})
    r=planar('b/boy_4.pkl','web/assets/boy_b.webp'); np.savez_compressed('/tmp/boyp.npz',**r); Image.fromarray((r['col']*255).astype('u1')).save('r/planar.png'); print(r['f'],r['cx'],r['cy'])
