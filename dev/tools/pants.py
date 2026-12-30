"""褲子做成一整條：把從 Meshy 剝下來的褲管往上接到腰，取代原本另外套的褲頭；衣擺底下往裡收一點
python3 pants.py boy   （讀 b/boy_2.pkl → 寫 b/boy_3.pkl，再 pack.py）"""
import bpy,sys,pickle,numpy as np; from collections import defaultdict; from scipy.spatial import cKDTree; from mathutils.bvhtree import BVHTree; from mathutils import Vector as V
who=sys.argv[1]; d=pickle.load(open(f'b/{who}_2.pkl','rb')); PT={p['name']:p for p in d['parts']}; L,U=PT['w_legs'],PT['under']; ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
hem=[s for s in d['sheets'] if s['name']=='hemF'][0]['P'].reshape(-1,3); hb=[s for s in d['sheets'] if s['name']=='hemB'][0]['P'].reshape(-1,3); y0,y1=hem[:,1].min(),hem[:,1].max(); zc=(hem[:20,2].max()+hb[:20,2].min())/2
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
def weld(P,r=4e-4): q=cKDTree(P).query_pairs(r,output_type='ndarray'); return connected_components(coo_matrix((np.ones(len(q)),(q[:,0],q[:,1])),shape=(len(P),)*2),directed=False)[1]
P=L['P'].astype(float); T=L['T']; g=weld(P); T=T[(g[T[:,0]]!=g[T[:,1]])&(g[T[:,1]]!=g[T[:,2]])&(g[T[:,0]]!=g[T[:,2]])]; ed=defaultdict(list)
for t,tr in enumerate(T):
    for a,b,c in((0,1,2),(1,2,0),(2,0,1)): ed[tuple(sorted((g[tr[a]],g[tr[b]])))].append((tr[a],tr[b],tr[c]))
be=[v[0] for v in ed.values() if len(v)==1]; be=[e for e in be if P[e[0],1]>y0-.10 and P[e[1],1]>y0-.10]; nxt=defaultdict(list)
for a,b,c in be: nxt[g[a]].append((a,b,c))
loops=[]; used=set()
for s in list(nxt):
    if s in used: continue
    lp=[]; q=s
    while q in nxt and q not in used: used.add(q); e=nxt[q][0]; lp.append(e); q=g[e[1]]
    loops.append(lp)
print(who,'邊',len(be),'圈',[(len(l),round(float(np.mean([P[e[0],0] for e in l])),3),bool(g[l[-1][1]]==g[l[0][0]])) for l in loops],'下襬',y0.round(3),y1.round(3)); main=max(loops,key=len)
# 三角形對 uv 的導數：往上長的布，花紋照著往下鏡射
def grad(a,b,c):
    A=np.c_[P[b]-P[a],P[c]-P[a]]; D=np.c_[L['uv'][b]-L['uv'][a],L['uv'][c]-L['uv'][a]]; return D@np.linalg.pinv(A)
up=np.array([0,1.,0]); bv=BVHTree.FromPolygons([tuple(p) for p in U['P']],[tuple(map(int,t)) for t in U['T']]); ut=cKDTree(U['P']); ytop=min(U['P'][:,1].max()-.012,y1-.080)
def hip(th,y):
    dr=np.array([np.sin(th),0,np.cos(th)]); h=bv.ray_cast(V(np.array([0,y,zc])+dr*.5),V(-dr),.5); return .5-h[3] if h[0] is not None else None
idx={}; J=defaultdict(list)
for lp in [main]:
    for a,b,c in lp:
        G=grad(a,b,c)
        for v in(a,b): J[v].append(G)
VS=list(J); K=9; gp=defaultdict(list)
for v in VS: gp[g[v]].append(v)
col={}   # 每個位置一根柱子
for q in gp:
    p=P[gp[q][0]]; th=np.arctan2(p[0],p[2]-zc); r0=np.hypot(p[0],p[2]-zc); h0=next((h for y in np.arange(max(p[1],U['P'][:,1].min()+.02),ytop,.01) for h in [hip(th,y)] if h),None); h0=r0-.02 if h0 is None else h0; col[q]=[th,r0,r0-h0,p[1]]
qs=[g[e[0]] for e in main]; n=len(qs); H=np.zeros((K,n,3)); Wn=np.zeros((K,n,U['W'].shape[1])); th=np.unwrap([col[q][0] for q in qs]); tot=th[-1]+(th[-1]-th[-2])-th[0]; sg=np.sign(tot)
for j in range(K):
    s=j/(K-1)
    for i,q in enumerate(qs):
        t0,r0,dl,yy=col[q]; y=yy+(ytop-yy)*s; r=hip(t0,y); r=r if r else r0; m=(1-ss(0,.75,s)); rr=r+.004+(dl-.004)*m-.026*ss(.50,.90,s); H[j,i]=[np.sin(t0)*rr,y,zc+np.cos(t0)*rr]
        di,ii=ut.query(H[j,i],8); w=1/(di+.006)**2; w/=w.sum(); W1=(U['W'][ii]*w[:,None]).sum(0); a=gp[q][0]; f=ss(0,.35,s); Wn[j,i]=L['W'][a]*(1-f)+W1*f
for _ in range(6):   # 摺痕往上漸漸化開
    for j in range(1,K): f=.5*ss(0,.5,j/(K-1)); H[j]=H[j]*(1-f)+(np.roll(H[j],1,0)+np.roll(H[j],-1,0))*.5*f; Wn[j]=Wn[j]*(1-f)+(np.roll(Wn[j],1,0)+np.roll(Wn[j],-1,0))*.5*f
pos=dict(zip(qs,range(n))); base=len(P); NP,NW,NU,NT=[],[],[],[]; at={}
def vid(v,j):
    if j==0: return v
    if (v,j) not in at:
        i=pos[g[v]]; at[(v,j)]=base+len(NP); NP.append(H[j,i]); NW.append(Wn[j,i]); dy=H[j,i,1]-P[v,1]; Gm=np.mean(J[v],0); NU.append(L['uv'][v]+Gm@np.array([0,-dy*.45,0]))
    return at[(v,j)]
for a,b,c in main:
    for j in range(K-1): q0,q1,q2,q3=vid(b,j),vid(a,j),vid(a,j+1),vid(b,j+1); NT+=[[q0,q1,q2],[q0,q2,q3]]
for lp in loops:   # 布摺切出來的小洞補起來
    if lp is main or g[lp[-1][1]]!=g[lp[0][0]]: continue
    c=np.mean([P[e[0]] for e in lp],0); vs=[e[0] for e in lp]; k_=len(NP)
    NP.append(c-np.array([0,.012,0])); NW.append(np.mean([L['W'][v] for v in vs],0)); NU.append(L['uv'][vs[0]]); NT+=[[e[1],e[0],base+k_] for e in lp]
P2=np.r_[P,NP]; T2=np.r_[T,NT]; W2=np.r_[L['W'],NW]; U2=np.r_[L['uv'],NU]
def norm(P,T):
    g=weld(P); fn=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]); N=np.zeros((g.max()+1,3)); [np.add.at(N,g[T[:,q]],fn) for q in range(3)]; N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12; return N[g]
N=norm(P2,T2); print('朝外比例',float((np.einsum('ij,ij->i',N[base:],np.c_[P2[base:,0],0*P2[base:,0],P2[base:,2]-zc])>0).mean()))
# 收腰腿：衣擺蓋住的地方往裡收，大腿內側不動
x=P2[:,0]; f=ss(y0-.22,y0-.04,P2[:,1])*d['extra'].get('tuck',.024)*np.clip((np.abs(x)-.012)/.05,0,1)*(1-np.maximum(0,-np.sign(x)*N[:,0])); P2=P2-N*f[:,None]; N=norm(P2,T2)
# 衣擺底下原本黏著的小布團、繩頭（會頂穿衣擺）：整片磨平
g2=weld(P2); ng=g2.max()+1; cn=np.bincount(g2,minlength=ng).astype(float); Q=np.stack([np.bincount(g2,P2[:,q],ng)/cn for q in range(3)],1); E_=np.r_[g2[T2[:,[0,1]]],g2[T2[:,[1,2]]],g2[T2[:,[2,0]]]]; E_=E_[E_[:,0]!=E_[:,1]]; E_=np.unique(np.r_[E_,E_[:,::-1]],axis=0); A_=coo_matrix((np.ones(len(E_)),(E_[:,0],E_[:,1])),shape=(ng,ng)).tocsr(); dg=np.asarray(A_.sum(1)).ravel()
f=ss(y0-.17,y0-.085,Q[:,1])*(1-ss(ytop-.05,ytop-.005,Q[:,1])); nz=dg>0; ctr=np.array([0,0,zc])
for it in range(90): M_=A_@Q/np.maximum(dg,1)[:,None]; Q[nz]+=((M_-Q)*f[:,None]*.6)[nz]
P2=Q[g2]; N=norm(P2,T2); print('網格 y',P2[base:,1].min().round(3),P2[base:,1].max().round(3),'uv',U2[base:].min(0).round(3),U2[base:].max(0).round(3)); L.update(P=P2,T=T2,W=W2,uv=U2,N=N); L['ex']=dict(L['ex'],col=np.ones((len(P2),4))); d['parts']=[p for p in d['parts'] if p['name']!='under']; d['extra']['hipY']=[float(y0),float(y1),float(ytop)]
pickle.dump(d,open(f'b/{who}_3.pkl','wb'))
