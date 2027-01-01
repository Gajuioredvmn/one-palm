"""把真正的握拳形狀搬到遊戲的手：python3 fistmap.py → b/fist_{手}.npz（在手的模型座標：修正量、法線、骨頭轉多少）"""
import sys; from fistlib import *; from scipy.spatial import cKDTree
z=np.load('b/ready.npz'); T=z['T']; P0,P1=z['P'][0],z['P'][1]; nm=list(z['names']); M0,M1=z['M'][0],z['M'][1]
used=np.unique(T); n0=vn(P0,T); n1=vn(P1,T); C=P0[T].mean(1); fn=np.cross(P0[T[:,1]]-P0[T[:,0]],P0[T[:,2]]-P0[T[:,0]]); fn/=np.maximum(np.linalg.norm(fn,axis=1,keepdims=True),1e-15); own=np.array([np.argmin([np.linalg.norm(0) for _ in [0]])])
def rot(M): U,_,V=np.linalg.svd(M[:3,:3]); return U@V
J0={n:M0[i][:3,3] for i,n in enumerate(nm)}; par=json.load(open('b/fistpose.json'))['parents']; iH=nm.index('hand')
# 每一個三角形屬於哪根手指：用張開的時候離哪一段骨頭最近，避免對到隔壁手指
CH={'thumb':['thumb_metacarpal','thumb_proximal','thumb_distal'],**{f:[f+'_proximal',f+'_middle',f+'_distal'] for f in ('index','middle','ring','little')}}
def segd(Q,a,b): d=b-a; t=np.clip(((Q-a)@d)/(d@d),0,1); return np.linalg.norm(Q-a-t[:,None]*d,axis=1)
def owner(Q,J,tip):
    D=[]; 
    for f,c in CH.items(): p=[J[k] for k in c]+[tip[f]]; D.append(np.min([segd(Q,p[i],p[i+1]) for i in range(3)],0))
    return np.array(D)
def tips(J): return {f:J[c[2]]+(J[c[2]]-J[c[1]])*(.95 if f!='thumb' else .85) for f,c in CH.items()}
DT=owner(C,J0,tips(J0))
for hand in ('hero','f1','f2','f3','foe'):
    G=load(f'b/hand_{hand}.glb'); O=np.linalg.inv(G['ib']); J={n:O[i][:3,3] for i,n in enumerate(G['nm'])}; w=G['w']/G['w'].sum(1,keepdims=True); W=np.zeros((len(w),21)); [np.add.at(W,(np.arange(len(w)),G['ji'][:,k]),w[:,k]) for k in range(4)]
    # 先把我的手依骨頭對到它張開的手上
    ends={**{c[i]:c[i+1] for c in CH.values() for i in range(2)}}; A=np.zeros((21,4,4)); 
    for i,n in enumerate(nm):
        R0=rot(M0[i]); Rg=rot(O[i]); s=1.
        e=ends.get(n); 
        if e: s=np.linalg.norm(J0[e]-J0[n])/np.linalg.norm(J[e]-J[n])
        a=np.eye(4); a[:3,:3]=R0@Rg.T; a[:3,3]=M0[i][:3,3]-a[:3,:3]@O[i][:3,3]; A[i]=a
    Av=np.einsum('nj,jab->nab',W,A); Q=np.einsum('nab,nb->na',Av[:,:3,:3],G['P'])+Av[:,:3,3]; Ng=vn(G['P'],G['idx']); Nq=np.einsum('nab,nb->na',Av[:,:3,:3],G['N'])
    fw={f:W[:,[nm.index(k) for k in c[1:]]].sum(1) for f,c in CH.items()}; DQ=owner(Q,J0,tips(J0)); isf=np.array([fw[f] for f in CH]); who=np.where(isf.max(0)>.5,isf.argmax(0),-1)
    tr=cKDTree(C); tg=np.full(len(Q),-1); best=np.full(len(Q),9.); tc=DT.argmin(0); dd,ii=tr.query(Q,k=64)
    al=np.einsum('nka,na->nk',fn[ii],Nq); ok=al>.15; same=(who[:,None]<0)|(tc[ii]==who[:,None]); cost=dd+np.where(ok,0,.02)+np.where(same,0,.03)+(1-al)*.0012; k=cost.argmin(1); tg=ii[np.arange(len(Q)),k]; bad=~(ok&same)[np.arange(len(Q)),k]
    t=T[tg]; a,b,c=P0[t[:,0]],P0[t[:,1]],P0[t[:,2]]; nn=fn[tg]; h=((Q-a)*nn).sum(1); pr=Q-nn*h[:,None]; v0,v1,v2=b-a,c-a,pr-a; d00,d01,d11,d20,d21=[(x*y).sum(1) for x,y in ((v0,v0),(v0,v1),(v1,v1),(v2,v0),(v2,v1))]; de=d00*d11-d01*d01+1e-20; bv=(d11*d20-d01*d21)/de; bw=(d00*d21-d01*d20)/de; bc=np.clip(np.c_[1-bv-bw,bv,bw],0,1); bc/=bc.sum(1,keepdims=True)
    F=(P1[t]*bc[...,None]).sum(1); Fn=(n1[t]*bc[...,None]).sum(1); Fn/=np.linalg.norm(Fn,axis=1,keepdims=True); h=np.clip(h,-.0015,.0015); F=F+Fn*h[:,None]
    # 它的手掌座標 → 我的手掌座標（大小照掌骨比例）
    sc=np.linalg.norm(J['middle_proximal']-J['hand'])/np.linalg.norm(J0['middle_proximal']-J0['hand']); wd=np.linalg.norm(J['index_proximal']-J['little_proximal'])/np.linalg.norm(J0['index_proximal']-J0['little_proximal']); H1=M1[iH]; Rh=rot(O[iH])@rot(H1).T; back=lambda X:(X-H1[:3,3])@Rh.T*((sc+wd)/2)+O[iH][:3,3]
    F=back(F); Fn=Fn@Rh.T
    # 骨頭：相對手掌轉多少
    D={}; 
    for i,n in enumerate(nm): Dm=rot(M1[i])@rot(M0[i]).T; D[n]=Rh@Dm@rot(M0[iH])@rot(O[iH]).T if 0 else (rot(O[iH])@(rot(H1).T@rot(M1[i]))@(rot(M0[i]).T@rot(M0[iH]))@rot(O[iH]).T)
    # 我的骨架（掌骨併在手掌）握拳
    par_={'thumb_metacarpal':'hand','thumb_proximal':'thumb_metacarpal','thumb_distal':'thumb_proximal',**{c[i]:(c[i-1] if i else 'hand') for f,c in CH.items() if f!='thumb' for i in range(3)}}; X={'hand':np.eye(4),'forearm':np.eye(4)}
    for f,c in CH.items():
        for n in c: q=par_[n]; m=np.eye(4); m[:3,:3]=D[n]; p=X[q][:3,:3]@J[n]+X[q][:3,3]; m[:3,3]=p-D[n]@J[n]; X[n]=m
    for f in ('index','middle','ring','little'): X[f+'_metacarpal']=np.eye(4)
    XM=np.array([X[n] for n in nm]); Av=np.einsum('nj,jab->nab',W,XM); base=np.einsum('nab,nb->na',Av[:,:3,:3],G['P'])+Av[:,:3,3]
    y=G['P'][:,1]; k=np.clip((y+.004)/.030,0,1); k=(k*k*(3-2*k))*(1-W[:,nm.index('forearm')]); tgt=base+(F-base)*k[:,None]
    # 稍微磨平對應誤差（同一個位置的接縫點一起動）
    uq,iv=np.unique(np.round(G['P']*1e6).astype(int),axis=0,return_inverse=True); iv=iv.ravel(); nu=len(uq); cn=np.bincount(iv); avg=lambda V:np.stack([np.bincount(iv,V[:,j])/cn for j in range(3)],1); tv=avg(tgt); tt=iv[G['idx']]; E=np.concatenate([tt[:,[0,1]],tt[:,[1,2]],tt[:,[2,0]]]); E=np.unique(np.sort(E,1),axis=0)
    dv=tv-avg(base); dg=np.bincount(E.ravel(),minlength=nu)
    for _ in range(2): s_=np.stack([np.bincount(E[:,0],dv[E[:,1],j],nu)+np.bincount(E[:,1],dv[E[:,0],j],nu) for j in range(3)],1)/np.maximum(dg,1)[:,None]; dv=dv*.65+s_*.35
    tgt=base+dv[iv]; inv=np.linalg.inv(Av[:,:3,:3]); delta=np.einsum('nab,nb->na',inv,tgt-Av[:,:3,3])-G['P']
    nt=vn(tgt[np.unique(iv,return_index=True)[1]],tt)[iv]; N1=np.einsum('nba,nb->na',Av[:,:3,:3],nt); N1/=np.maximum(np.linalg.norm(N1,axis=1,keepdims=True),1e-9); kk=k[:,None]; N1=N1*kk+G['N']*(1-kk); N1/=np.maximum(np.linalg.norm(N1,axis=1,keepdims=True),1e-9)
    np.savez(f'b/fist_{hand}.npz',P=G['P'],uv=G['uv'],delta=delta,N1=N1,names=nm,D=np.array([D[n] for n in nm])); print(hand,len(G['P']),'對不好',int(bad.sum()),'修正量 中',np.median(np.linalg.norm(delta,axis=1)).round(4),'最大',np.linalg.norm(delta,axis=1).max().round(4),'比例',round(sc,3),round(wd,3))
    if hand in ('hero','foe'):
        V=[np.array(v,float) for v in ([0,0,1],[0,0,-1],[1,.1,.2],[-1,.1,.2],[.2,1,.1],[.7,.3,.7])]; S=Image.new('RGB',(300*6,300)); c=X['middle_proximal'][:3,:3]@J['middle_proximal']+X['middle_proximal'][:3,3]-np.array([0,.015,0])
        for i,v in enumerate(V): S.paste(render(tgt,G['idx'],v,S=300,c=c,sz=.075),(300*i,0))
        S.save(f'r/fm_{hand}.png')
