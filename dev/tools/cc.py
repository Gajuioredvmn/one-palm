"""做角色共用：沿著一條等值線切三角網格、頭頸接到素體、收集零件"""
import numpy as np,json
from scipy.spatial import cKDTree
import mh
def tri(F): 
    T=[]
    for q in F: T+= [[q[0],q[1],q[2]]]+([[q[0],q[2],q[3]]] if len(q)==4 else [])
    return np.array(T,int)
def vn(P,T,weld=True):
    if weld:
        _,g=np.unique(np.round(P,5),axis=0,return_inverse=True); g=g.ravel()
    else: g=np.arange(len(P))
    n=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]); N=np.zeros((g.max()+1,3)); [np.add.at(N,g[T[:,k]],n) for k in range(3)]; N=N[g]; return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-12)
def cut(A,T,f,lv=0.):
    """A：dict 頂點屬性；沿 f=lv 切開三角形，回傳新的 A,T,f（每個三角形都在同一側）"""
    f=np.asarray(f,float)-lv; f=np.where(np.abs(f)<1e-7,1e-7,f); s=f>0; m=s[T].sum(1); keep=T[(m==0)|(m==3)]; mix=T[(m==1)|(m==2)]; A={k:list(v) for k,v in A.items()}; f=list(f); E={}; out=[]; n0=len(f)
    new={k:[] for k in A}; nf=[]
    def mid(a,b):
        k=(min(a,b),max(a,b))
        if k not in E:
            a,b=k; t=f[a]/(f[a]-f[b]); 
            for q in A: new[q].append(np.asarray(A[q][a])*(1-t)+np.asarray(A[q][b])*t)
            nf.append(0.); E[k]=n0+len(nf)-1
        return E[k]
    for t in mix:
        q=[f[i]>0 for i in t]; o=[i for i in range(3) if q.count(q[i])==1][0]; a,b,c=t[o],t[(o+1)%3],t[(o+2)%3]; x,y=mid(a,b),mid(a,c); out+=[[a,x,y],[x,b,c],[x,c,y]]
    A={k:np.array(v+new[k]) for k,v in A.items()}; f=np.array(f+nf); return A,np.r_[keep,np.array(out,int).reshape(-1,3)],f+lv
def side(T,f,lv=0.): m=f[T].mean(1); return m>lv
def pick(A,T): u,i=np.unique(T,return_inverse=True); return {k:v[u] for k,v in A.items()},i.reshape(-1,3)
def edges(T): 
    e=np.r_[T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]; k=np.sort(e,1); _,i,c=np.unique(k,axis=0,return_index=True,return_counts=True); return e[i[c==1]]
def wall(A,T,N,d0,d1,sel=None):
    """邊界往法線方向長一道側壁（衣服的厚度）；sel(中點)->bool 只長部分邊"""
    e=edges(T); 
    if sel is not None: e=e[sel((A['P'][e[:,0]]+A['P'][e[:,1]])/2)]
    u,i=np.unique(e,return_inverse=True); i=i.reshape(-1,2); n=len(A['P']); B={k:np.r_[v,v[u],v[u]] for k,v in A.items()}; B['P'][n:n+len(u)]=A['P'][u]+N[u]*d0; B['P'][n+len(u):]=A['P'][u]+N[u]*d1; a=n+i; b=n+len(u)+i; return B,np.r_[T,np.c_[a[:,1],a[:,0],b[:,0]],np.c_[a[:,1],b[:,0],b[:,1]]]
def rdhead(n):
    rd=lambda q,t,c:np.fromfile(f'/home/claude/wx/heads/{n}/{q}.bin',t).reshape(-1,c); m=json.load(open(f'/home/claude/wx/heads/{n}/meta.json')); P=rd('pos',np.int16,4)[:,:3]/14000; uv=rd('uv',np.uint16,2)/65535; J=rd('jnt',np.uint8,4); W=rd('wgt',np.uint8,4)/255; I=rd('i0',np.uint32,3); s,c=[v for k,v in m['parts'].items() if k.startswith('Upper body')][0]; T=I[s:s+c].astype(int)
    w=np.zeros((len(P),3)); 
    for i in range(4): w[:,0]+=W[:,i]*(J[:,i]==5); w[:,1]+=W[:,i]*(J[:,i]==4)
    w[:,2]=1-w[:,0]-w[:,1]; f=json.load(open('/home/claude/gajuioredvmn/basketball-5v5/source/src/faces.json'))[n]; return dict(P=P,uv=uv,w=w,T=T,m=m,face=f)
def headto(n,b,scale,top,yn,ycut):
    """n：頭模；b：素體；scale 縮放；top：頭頂高度；yn：對齊脖子前後位置的高度；ycut：頭頸只留到這個高度"""
    h=rdhead(n); P=h['P'].copy(); T=h['T']; ear=.0; c=P[np.unique(T)]; ymax=c[:,1].max(); P=P*scale; P[:,1]+=top-ymax*scale; h['sy']=float(top-ymax*scale); h['k']=scale
    B=b['V'][np.unique(np.concatenate([f for f,g in zip(b['F'],b['G']) if g=='body']))]
    ring=lambda X,y:X[(np.abs(X[:,1]-y)<.012)&(np.abs(X[:,0])<.09)]
    a,bb=ring(P[np.unique(T)],yn),ring(B,yn); dz=(bb[:,2].max()+bb[:,2].min())/2-(a[:,2].max()+a[:,2].min())/2; P[:,2]+=dz; print(n,'頭往前移',round(dz,3),'脖子寬 頭',np.ptp(a[:,0]).round(3),'素體',np.ptp(bb[:,0]).round(3),'深',np.ptp(a[:,2]).round(3),np.ptp(bb[:,2]).round(3))
    k=(P[T][:,:,1].min(1)>ycut)&(np.abs(P[T][:,:,0]).max(1)<.16); A,T=pick(dict(P=P,uv=h['uv'],w=h['w']),T[k]); return A,T,h,dz
class Out:
    def __init__(s): s.parts=[]
    def add(s,name,P,T,W,uv,mat,**ex):
        N=vn(P,T); s.parts.append(dict(name=name,P=np.asarray(P,'f4'),T=np.asarray(T,int),W=np.asarray(W,'f4'),uv=np.asarray(uv,'f4'),N=np.asarray(ex.pop('N',N),'f4'),mat=mat,ex=ex)); print(f'  {name:14s} 點 {len(P):6d} 三角形 {len(T):6d}')
