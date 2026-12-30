"""找走跑的完整步週期：左腳著地 → 下一次左腳著地"""
import sys; from mo import *
def strikes(name):
    ix,G,P,fps=fk(name); P=P[1:]; k=1; T0=fk.__globals__; hip=P[:,ix['Hips']] if P.ndim==3 and P.shape[0]!=len(ix) else None
def cycles(name,verbose=1):
    ix,G,P,fps=fk(name); P=P[:,1:]; hip=P[ix['Hips']]; tleg=np.linalg.norm(P[ix['LeftUpLeg']][0]-P[ix['LeftLeg']][0])+np.linalg.norm(P[ix['LeftLeg']][0]-P[ix['LeftFoot']][0]); k=.86/tleg; n=len(hip)
    v=np.gradient(smooth(hip[:,[0,2]],31),axis=0)*fps*k; sp=np.hypot(v[:,0],v[:,1]); hd=np.unwrap(np.arctan2(v[:,0],v[:,1])); d=np.stack([np.sin(hd),np.cos(hd)],1)
    rel=((P[ix['LeftFoot']]-hip)[:,[0,2]]*d).sum(1)*k; rel=smooth(rel,9); S=[i for i in range(2,n-2) if rel[i]>=rel[i-1] and rel[i]>rel[i+1] and rel[i]>.12*min(1,sp[i])]; S=[s for i,s in enumerate(S) if i==0 or s-S[i-1]>.35*fps]
    A=[]
    for a,b in zip(S,S[1:]):
        T=(b-a)/fps
        if not .45<T<1.9: continue
        A.append((a/fps,b/fps,T,sp[a:b].mean(),sp[a:b].std(),abs(hd[b]-hd[a])/D))
    if verbose:
        for x in A: print(name,'起%.2f 迄%.2f 週期%.2f 速%.2f 抖%.2f 轉%.0f'%x)
    return A
if __name__=='__main__':
    for n in sys.argv[1:]: cycles(n)
