"""臉的正投影＋五官位置疊圖：python3 facemap.py out [lips.json 修正版]"""
import json,numpy as np,sys,os
from PIL import Image,ImageDraw
from scipy.spatial import cKDTree
FJ=json.load(open('/home/claude/bb/source/src/faces.json')); FIX=json.load(open(sys.argv[2])) if len(sys.argv)>2 else {}
def front(key,x0,x1,y0,y1,s=.0005):
    n=key if os.path.exists(f'heads/{key}') or os.path.exists(f'heads2/{key}') else 'pro_'+key; D='heads' if os.path.exists(f'heads/{n}') else 'heads2'
    P=np.fromfile(f'{D}/{n}/pos.bin',np.int16).reshape(-1,4)[:,:3]/14000; uv=np.fromfile(f'{D}/{n}/uv.bin',np.uint16).reshape(-1,2)/65535; I=np.fromfile(f'{D}/{n}/i0.bin',np.uint32).reshape(-1,3); im=np.asarray(Image.open(f'{D}/{n}/b.webp').convert('RGB'),float)/255; H,W=im.shape[:2]
    c=P[I].mean(1); sel=(c[:,0]>x0-.01)&(c[:,0]<x1+.01)&(c[:,1]>y0-.01)&(c[:,1]<y1+.01)&(c[:,2]>.0); T=I[sel]; w=int((x1-x0)/s); h=int((y1-y0)/s); Z=np.full((h,w),-9.); C=np.zeros((h,w,3))
    for t in T:
        a,b,d=P[t]; X=(np.array([a[0],b[0],d[0]])-x0)/s; Y=(y1-np.array([a[1],b[1],d[1]]))/s; xa,xb=int(max(0,np.floor(X.min()))),int(min(w-1,np.ceil(X.max()))); ya,yb=int(max(0,np.floor(Y.min()))),int(min(h-1,np.ceil(Y.max())))
        if xb<xa or yb<ya: continue
        gx,gy=np.meshgrid(np.arange(xa,xb+1),np.arange(ya,yb+1)); den=(Y[1]-Y[2])*(X[0]-X[2])+(X[2]-X[1])*(Y[0]-Y[2])
        if abs(den)<1e-9: continue
        l0=((Y[1]-Y[2])*(gx-X[2])+(X[2]-X[1])*(gy-Y[2]))/den; l1=((Y[2]-Y[0])*(gx-X[2])+(X[0]-X[2])*(gy-Y[2]))/den; l2=1-l0-l1; m=(l0>=-.01)&(l1>=-.01)&(l2>=-.01); z=l0*a[2]+l1*b[2]+l2*d[2]; m&=z>Z[ya:yb+1,xa:xb+1]
        if not m.any(): continue
        u=l0[...,None]*uv[t[0]]+l1[...,None]*uv[t[1]]+l2[...,None]*uv[t[2]]; px=im[np.clip((u[...,1]*H).astype(int),0,H-1),np.clip((u[...,0]*W).astype(int),0,W-1)]; Z[ya:yb+1,xa:xb+1][m]=z[m]; C[ya:yb+1,xa:xb+1][m]=px[m]
    return C,Z
if __name__=='__main__':
    L=[]
    for key in 'j1 y7 y3 n5 n8 h8 h4 j7 j8 h10 j10 j3'.split():
        f=list(FJ[key]['f']); 
        if key in FIX: f=FIX[key]
        ey=(f[5]+f[9])/2; x0,x1,y0,y1=-.075,.075,ey-.115,ey+.05; C,Z=front(key,x0,x1,y0,y1); s=.0005; g=Image.fromarray((np.clip(C,0,1)*255).astype('u1')).resize((600,660)); d=ImageDraw.Draw(g); pt=lambda x,y:((x-x0)/s*2,(y1-y)/s*2)
        for e,hh in ((f[4:8],f[12:14]),(f[8:12],f[14:16])):
            for t in np.linspace(-1,1,25): d.point(pt(e[0]+t*e[2],e[1]+e[3]*t*e[2]),fill=(0,255,0)); d.ellipse([pt(e[0]+t*e[2],e[1]+e[3]*t*e[2])[0]-1,pt(0,e[1]+e[3]*t*e[2])[1]-1,pt(e[0]+t*e[2],0)[0]+1,pt(0,e[1]+e[3]*t*e[2])[1]+1],fill=(0,255,0))
        for t in np.linspace(-1,1,31): x=f[16]+t*f[18]; y=f[17]+f[19]*t*t+f[23]*(x-f[16]); q=pt(x,y); d.ellipse([q[0]-1,q[1]-1,q[0]+1,q[1]+1],fill=(255,0,255))
        for i in (24,28): a,b=pt(f[i],f[i+1]),pt(f[i+2],f[i+3]); d.line([a,b],fill=(0,200,255),width=2)
        d.text((4,4),key,fill=(255,255,0)); L.append(g)
    o=Image.new('RGB',(600*6,660*2)); [o.paste(g,((i%6)*600,(i//6)*660)) for i,g in enumerate(L)]; o.thumbnail((2200,2200)); o.save(sys.argv[1],quality=93)
