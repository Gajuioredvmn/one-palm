import sys; sys.path.insert(0,'/home/claude/wx')
import pickle,numpy as np,colorsys; from PIL import Image; from msv import rast
d=pickle.load(open('b/master_3.pkl','rb')); p=d['parts'][0]; P,T,uv=p['P'].astype(float),p['T'],p['uv']; tx=np.asarray(Image.open('web/assets/master_wb.webp').convert('RGB')).astype(float)
H,W=tx.shape[:2]; bs=[(1/3,1/3,1/3),(.6,.2,.2),(.2,.6,.2),(.2,.2,.6)]; C=np.mean([tx[np.clip(((np.tensordot(b,uv[T].transpose(1,0,2),1))[:,1]%1*H).astype(int),0,H-1),np.clip(((np.tensordot(b,uv[T].transpose(1,0,2),1))[:,0]%1*W).astype(int),0,W-1)] for b in bs],0)/255
hsv=np.array([colorsys.rgb_to_hsv(*c) for c in C]); c=P[T].mean(1); r=np.hypot(c[:,0],c[:,2]-.02)
k=np.unique(np.round(P*2e4).astype(int),axis=0,return_inverse=True)[1].ravel(); t=k[T]; nk=k.max()+1
straw=(hsv[:,0]*360>26)&(hsv[:,0]*360<52)&(hsv[:,1]>.27)
hat=(c[:,1]>1.45)&(r>.135)&((c[:,1]>1.50)|(r>.16))&straw|(c[:,1]>1.45)&(r>.17)&(c[:,1]>1.47)
E_={}
from collections import defaultdict
adj=defaultdict(list)
for i,q in enumerate(t):
    for a,b in ((0,1),(1,2),(2,0)): adj[tuple(sorted((q[a],q[b])))].append(i)
nb=[[] for _ in T]
for v in adj.values():
    for i in v:
        for j in v:
            if i!=j: nb[i].append(j)
st=list(np.where(hat)[0]); hat=hat.copy()
while st:
    i=st.pop()
    for j in nb[i]:
        if not hat[j] and straw[j] and c[j,1]>1.50: hat[j]=1; st.append(j)
# 補洞：被斗笠包圍的小片
for _ in range(6):
    n=np.array([sum(hat[j] for j in nb[i])/max(1,len(nb[i])) for i in range(len(T))]); hat|=(n>.6)&(c[:,1]>1.50); hat&=~((n<.34)&(r<.13))
print(hat.sum(),c[hat].min(0),c[hat].max(0)); np.save('/tmp/hat.npy',hat)
sub=~hat&(c[:,1]>1.40); Image.fromarray(np.clip(np.hstack([rast(P,T[sub],uv,tx,v,1.38,1.74,1500,.16,.02)[0] for v in (0,-45,-90,180)]),0,255).astype('u1')).save('r/h1.png')
Image.fromarray(np.clip(np.hstack([rast(P,T[hat],uv,tx,v,1.45,1.76,1000,.26,.0)[0] for v in (0,-90,180)]),0,255).astype('u1')).save('r/h2.png')
