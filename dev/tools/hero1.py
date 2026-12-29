from garment import *; import time
reset(sp=10,rx=520,ry=640); studio(); b=mh.hero(); jp=b['jp']; J=lambda n:jp[mh.NAMES.index(n)]
# 身體（碰撞用）：緊身衣面稍微縮一點
P,F,W,_=sub(b,'helper-tights',lambda V:V[:,1]>.75); col=mesh('col',P-vnormal(P,F)*.002,F); col.hide_render=True
# 上身：脖子到腰，袖子到上臂一半再多一點
def keep(V):
    ok=(V[:,1]>1.02)&(V[:,1]<1.575)
    for s in 'LR':
        a,e=J('uarm'+s),J('larm'+s); d=e-a; t=((V-a)@d)/(d@d); ok&=~((t>.72)&(np.sign(V[:,0])==np.sign(a[0])))
    return ok
P,F,W,_=sub(b,'helper-tights',keep); N=vnormal(P,F); print('上身粗網格',len(P)); P=smooth(P+N*.014,F,3,.5); o=obj('top',P,F,W); mod(o,'SUBSURF',levels=2,render_levels=2); P,F,W=read(o); print('細分後',len(P))
from collections import Counter
E=Counter(tuple(sorted((q[i],q[(i+1)%len(q)]))) for q in F for i in range(len(q))); bd=np.unique([v for e,c in E.items() if c==1 for v in e]); pin=np.zeros(len(P)); Y=P[:,1]
from scipy.spatial import cKDTree
d,_=cKDTree(P[bd]).query(P); pin=np.clip(1-d/.03,0,1)**1.5
t=time.time(); drape(o,col,pin,frames=36,grow=.10,bend=.03); print('模擬',round(time.time()-t,1)); P,F,W=read(o); np.savez('b/top_raw.npz',P=P,F=np.array(F),W=W)
o.data.materials.append(mat('c',(.22,.30,.33),.8)); views('r/top',[0,140],at=(0,1.32,0),d=2.6,lens=85)
