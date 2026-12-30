import json,numpy as np,sys
from PIL import Image
from scipy.spatial import cKDTree
FJ=json.load(open('/home/claude/bb/source/src/faces.json'))
def rd(n,k,t,c): return np.fromfile(f'heads2/{n}/{k}.bin',t).reshape(-1,c)
import re
src=open('wear.py').read()
out={}
for n in sys.argv[1:]:
    import os
    key=n; n=n if os.path.exists(f'heads/{n}') or os.path.exists(f'heads2/{n}') else 'pro_'+n
    D='heads' if os.path.exists(f'heads/{n}') else 'heads2'
    m=json.load(open(f'{D}/{n}/meta.json')); nm=m['name']; f=FJ.get(key); 
    if not f: print(n,nm,'沒有臉資料'); continue
    P=np.fromfile(f'{D}/{n}/pos.bin',np.int16).reshape(-1,4)[:,:3]/14000; uv=np.fromfile(f'{D}/{n}/uv.bin',np.uint16).reshape(-1,2)/65535; I=np.fromfile(f'{D}/{n}/i0.bin',np.uint32).reshape(-1,3); F=f['f']; mx,my,mw,mc=F[16:20]
    im=np.asarray(Image.open(f'{D}/{n}/b.webp').convert('RGB'),float)/255; H,W=im.shape[:2]
    c=P[I].mean(1); sel=(np.abs(c[:,0]-mx)<.035)&(np.abs(c[:,1]-my)<.045)&(c[:,2]>.03); T=I[sel]; S=[];U=[]
    for a in np.linspace(0,1,9):
        for b in np.linspace(0,1-a,max(1,int(round((1-a)*8))+1)): S.append(P[T[:,0]]*a+P[T[:,1]]*b+P[T[:,2]]*(1-a-b)); U.append(uv[T[:,0]]*a+uv[T[:,1]]*b+uv[T[:,2]]*(1-a-b))
    S=np.concatenate(S);U=np.concatenate(U); o=S[:,2].argsort(); kd=cKDTree(S[:,:2]); ys=np.arange(my-.030,my+.030,.0005); row=[]; Z=[]
    for y in ys:
        xs=mx+np.linspace(-.012,.012,25); q=kd.query_ball_point(np.c_[xs,np.full(25,y)],.0012); col=[]; zz=[]
        for L in q:
            if not L: continue
            j=max(L,key=lambda k:S[k,2]); u=U[j]; px=im[int(np.clip(u[1]*H,0,H-1)),int(np.clip(u[0]*W,0,W-1))]; col.append(px); zz.append(S[j,2])
        row.append(np.mean(col,0) if col else [np.nan]*3); Z.append(np.mean(zz) if zz else np.nan)
    row=np.array(row); lum=row@[.3,.59,.11]; red=row[:,0]-row[:,1]*.5-row[:,2]*.5
    from scipy.ndimage import gaussian_filter1d as gf; lum=gf(np.where(np.isnan(lum),1,lum),1.0); k=np.nanargmin(np.where((ys>my+.003)&(ys<my+.0100),lum,9)); Z=np.array(Z)
    # 嘴縫：紅色唇帶中間最暗、最凹的一條
    print(n,'my %.4f 最暗行差 %.1f 公厘（公尺×1000）'%(my,(ys[k]-my)*1000), '｜', ' '.join('%d:%.2f/%.2f'%(round((y-my)*1000),l,r) for y,l,r in list(zip(ys,lum,red))[36:112:4]))
    out[key]=round(float(ys[k]-my),4)
json.dump(out,open('lips.json','w')); print(out)
