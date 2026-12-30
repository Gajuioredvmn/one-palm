"""把借來的臉的五官位置（眼、眉、嘴、鼻翼、下巴）對回真正的臉：寫 facefix.json（整組 44 個數字）"""
import json,numpy as np
from scipy.ndimage import gaussian_filter as gf
from facemap import front,FJ
XI=[4,8,16,24,26,28,30]; EY=[5,9,25,27,29,31,35,43]; MY=[17,22,0,39]; NY=[33,34,37]; out={}
for key in 'j1 y7 y3 n5 n8 h8 h4 j7 j8 h10 j10 j3'.split():
    f=list(FJ[key]['f']); s=.0004; dx=-((f[4]+f[8])/2*.5+f[16]*.5)
    # 嘴：照原本的彎度，上下移動找嘴縫最暗的位置
    x0,x1,y0,y1=-.03,.03,f[17]-.012,f[17]+.024; C,Z=front(key,x0,x1,y0,y1,s); l=gf(C@[.3,.59,.11],(.8,1.0)); dk=gf(l,(6,2))-l; t=np.linspace(-.75,.75,41); xs=t*f[18]; best=[]
    for d in np.arange(.002,.0125,.00025): yy=f[17]+f[19]*t*t+f[23]*xs+d; r=((y1-yy)/s).round().astype(int); c=((xs-x0)/s).round().astype(int); best.append((dk[np.clip(r,0,dk.shape[0]-1),c].mean(),d))
    dm=max(best)[1]
    # 眼：虹膜（最暗的一團）的中心
    de=[]
    for e in (f[4:8],f[8:12]):
        ex=e[0]+dx; C,Z=front(key,ex-.011,ex+.011,e[1]-.004,e[1]+.017,s); l=gf(C@[.3,.59,.11],1.); h=l.shape[0]; win=l[:, 3:-3]; th=np.percentile(win,9); m=win<th; r,c=np.where(m)
        md=np.median(r); k=np.abs(r-md)<.0045/s; de.append((e[1]+.017)-r[k].mean()*s-e[1])
    de=float(np.mean(de))-.0015; g=list(f)
    for i in XI: g[i]+=dx
    for i in EY: g[i]+=de
    for i in MY: g[i]+=dm
    for i in NY: g[i]+=(de+dm)/2
    out[key]=[round(float(v),5) for v in g]; print(key,'左右 %+.1f 眼上 %+.1f 嘴上 %+.1f 公厘'%(dx*1000,de*1000,dm*1000))
json.dump(out,open('facefix.json','w'))
