"""老人下巴底下：原模型的長鬍黏在胸前、拆掉以後剩幾根尖角往下拉 → 收回到下顎底面；下巴底面的權重從鎖骨改回頭。接在 masterhair.py 後面跑"""
import pickle,numpy as np
d=pickle.load(open('b/master_5_prejaw.pkl','rb')); w=d['parts'][0]; ix=d['names'].index; P=w['P'].astype(float); W=w['W'].astype(float); N=w['N'].astype(float)
x,y,z=P.T; r=np.hypot(x,z+.010); under=1.475-(z-.040)*.30
sp=(np.abs(x)<.10)&(y>1.408)&(z>.024)&(r>.0555)&(y<under-.006)&(z<.12)
P[sp,1]=under[sp]; N[sp]=np.c_[x[sp]*4,-np.full(sp.sum(),.9),np.full(sp.sum(),.2)]; N[sp]/=np.linalg.norm(N[sp],axis=1,keepdims=True)
c=(np.abs(np.abs(x)-.075)<.004)&(np.abs(y-1.462)<.004)&(np.abs(z-.016)<.006); P[c,1]=1.482; P[c,0]*=.96
y=P[:,1]; b=(np.abs(x)<.10)&(y>1.45)&(y<1.53)&(z>.0)&(r>.0555); k=np.clip((r-.0555)/.014,0,1)*np.clip((y-1.45)/.01,0,1)*b; k=np.where((z<.024)&(y<1.475),0,k)[:,None]
H=np.zeros_like(W); H[:,ix('head')]=1; W=W*(1-k)+H*k
w['P']=P.astype('f4'); w['W']=W.astype('f4'); w['N']=N.astype('f4'); pickle.dump(d,open('b/master_5.pkl','wb')); print('收回',sp.sum(),c.sum(),'改權重',(k>0).sum())
