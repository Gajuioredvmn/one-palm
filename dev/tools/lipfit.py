"""嘴縫擬合：沿著嘴巴一欄一欄找最暗最凹的那條線，配成 y=a+b·dx+c·u²；寫 lips.json（給 wear.py 和素材用）"""
import json,numpy as np,sys,os
from PIL import Image,ImageDraw
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter as gf
FJ=json.load(open('/home/claude/bb/source/src/faces.json')); L0=json.load(open('lips0.json')) if os.path.exists('lips0.json') else json.load(open('lips.json'))
if not os.path.exists('lips0.json'): json.dump(L0,open('lips0.json','w'))
out={}; IM=[]
for key in L0:
    n=key if os.path.exists(f'heads/{key}') or os.path.exists(f'heads2/{key}') else 'pro_'+key; D='heads' if os.path.exists(f'heads/{n}') else 'heads2'; F=FJ[key]['f']; mx,my,mw,mc=F[16:20]; b0=F[23]; my+=L0[key]
    P=np.fromfile(f'{D}/{n}/pos.bin',np.int16).reshape(-1,4)[:,:3]/14000; uv=np.fromfile(f'{D}/{n}/uv.bin',np.uint16).reshape(-1,2)/65535; I=np.fromfile(f'{D}/{n}/i0.bin',np.uint32).reshape(-1,3); im=np.asarray(Image.open(f'{D}/{n}/b.webp').convert('RGB'),float)/255; H,W=im.shape[:2]
    c=P[I].mean(1); sel=(np.abs(c[:,0]-mx)<.05)&(np.abs(c[:,1]-my)<.035)&(c[:,2]>.02); T=I[sel]; S=[];U=[]
    for a in np.linspace(0,1,13):
        for b in np.linspace(0,1-a,max(1,int(round((1-a)*12))+1)): S.append(P[T[:,0]]*a+P[T[:,1]]*b+P[T[:,2]]*(1-a-b)); U.append(uv[T[:,0]]*a+uv[T[:,1]]*b+uv[T[:,2]]*(1-a-b))
    S=np.concatenate(S);U=np.concatenate(U); s=.0004; xs=np.arange(mx-.042,mx+.042,s); ys=np.arange(my+.024,my-.024,-s); X,Y=np.meshgrid(xs,ys); f=S[:,2]>np.percentile(S[:,2],5); kd=cKDTree(S[f][:,:2]); Sf=S[f]; Uf=U[f]; d,q=kd.query(np.c_[X.ravel(),Y.ravel()],6); zz=Sf[q][:,:,2]-d*3; j=q[np.arange(len(q)),zz.argmax(1)]; u=Uf[j]; px=im[np.clip((u[:,1]*H).astype(int),0,H-1),np.clip((u[:,0]*W).astype(int),0,W-1)].reshape(X.shape+(3,)); Zz=Sf[j][:,2].reshape(X.shape)
    lum=gf(px@[.3,.59,.11],(1.2,1.5)); dark=gf(lum,(7,3))-lum
    cost=-dark; w=np.abs(xs-mx)/mw; pts=[]
    # 動態規劃：從中間往兩邊走一條連續的暗線
    ok=np.where(w<.92)[0]; yi=lambda y:int(round((my+.024-y)/s)); mid=len(xs)//2; r0=yi(my); lo,hi=r0-9,r0+9; path={}; r=lo+int(np.argmin(cost[lo:hi+1,mid-3:mid+4].mean(1))); path[mid]=r
    for dr in (1,-1):
        rr=path[mid]; k=mid+dr
        while ok.min()<=k<=ok.max(): c_=[(cost[rr+e,k]+abs(e)*.004,rr+e) for e in (-1,0,1)]; rr=min(c_)[1]; path[k]=rr; k+=dr
    ks=np.array(sorted(path)); yy=my+.024-np.array([path[k] for k in ks])*s; dx=xs[ks]-mx; A=np.c_[np.ones(len(dx)),dx,(dx/mw)**2]; W_=np.ones(len(dx))
    for _ in range(6): co=np.linalg.lstsq(A*W_[:,None],yy*W_,rcond=None)[0]; rs=np.abs(A@co-yy); W_=1/(1+(rs/.0006)**2)
    a,b,c2=co; out[key]=[round(float(a-F[17]),5),round(float(c2),5),round(float(b),5)]; print(key,'y+%.1fmm'%((a-F[17])*1000),'彎 %.4f→%.4f'%(mc,c2),'斜 %.4f→%.4f'%(b0,b),'殘差%.2fmm'%(np.median(rs)*1000))
    v=(np.clip(px,0,1)*255).astype('u1'); g=Image.fromarray(v); d_=ImageDraw.Draw(g); pt=lambda y,x:((x-xs[0])/s,(my+.024-y)/s); 
    for t in np.linspace(-1,1,41): x=mx+t*mw; y=a+b*(x-mx)+c2*t*t; X_,Y_=pt(y,x); d_.point((X_,Y_),fill=(0,255,0)); y0=F[17]+L0[key]+b0*(x-mx)+mc*t*t; X_,Y_=pt(y0,x); d_.point((X_,Y_),fill=(255,0,255))
    g=g.resize((g.width*3,g.height*3),0); ImageDraw.Draw(g).text((3,3),key,fill=(255,255,0)); IM.append(g)
json.dump(out,open('lips.json','w')); w=IM[0].width; h=IM[0].height; o=Image.new('RGB',(w*4,h*3)); [o.paste(g.resize((w,h)),((i%4)*w,(i//4)*h)) for i,g in enumerate(IM)]; o.thumbnail((2000,2000)); o.save('r/lip.jpg',quality=95)
