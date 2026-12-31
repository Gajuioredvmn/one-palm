"""前臂的皮膚在貼圖上往自己中間縮一點，邊上才不會沾到旁邊深色的布（手臂上那幾條黑線）"""
import pickle,numpy as np; from PIL import Image
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
f='b/boy_g.pkl'; d=pickle.load(open(f,'rb')); W=d['parts'][1]; P,uv,T=np.asarray(W['P']),np.asarray(W['uv']).copy(),np.asarray(W['T'])
im=np.asarray(Image.open('web/assets/boy_wb.webp').convert('RGB')).astype(float); h,w=im.shape[:2]
c=uv[T].mean(1); col=im[np.clip((c[:,1]*h).astype(int),0,h-1),np.clip((c[:,0]*w).astype(int),0,w-1)]
s=(abs(P[T][:,:,0]).min(1)>.24)&(P[T][:,:,1].min(1)>.94)&(P[T][:,:,1].max(1)<1.3)&(col[:,0]/col[:,1]>1.3)&(col[:,0]>135)
t=T[s]; n=len(P); e=np.vstack([t[:,[0,1]],t[:,[1,2]]]); k,l=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n)),False)
used=np.unique(t); other=np.unique(T[~s]); print('三角',s.sum(),'點',len(used),'共用',len(np.intersect1d(used,other)))
for g in np.unique(l[used]):
    i=used[l[used]==g]
    if len(i)<4: print('小塊',len(i),(uv[i]*w).round(0)[:3].tolist()); 
    m=(uv[i].min(0)+uv[i].max(0))/2; sz=(uv[i].max(0)-uv[i].min(0))*w; print(len(i),sz.round(0)); uv[i]=m+(uv[i]-m)*np.clip(1-14/np.maximum(sz,1),.3,1)
W['uv']=uv; pickle.dump(d,open(f,'wb'))
