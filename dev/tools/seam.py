"""脖子接頭的那一圈：兩塊皮的法線抹順，光打下去才不會有一條線。python3 seam.py [check|fix] who…"""
import json,base64,numpy as np,sys
from scipy.spatial import cKDTree
def load(k):
    j=json.load(open(f'web/assets/{k}.json')); m=json.load(open(f'web/assets/{k}_mesh.json')); return j,m,bytearray(base64.b64decode(m['b64']))
def run(k,fix):
    j,m,buf=load(k); q=j['geo']['skin']; p=q['pos']; a=np.frombuffer(buf,'<u2',p['q'][1],p['q'][0]).astype(float); P=np.array(p['lo'])+a.reshape(-1,p['k'])*np.array(p['st']); P=P[:,:3]
    N=np.frombuffer(buf,'i1',q['nor'][1],q['nor'][0]).reshape(-1,4).copy(); I=np.frombuffer(buf,'<u2' if q['idx'][2]=='u2' else '<u4',q['idx'][1],q['idx'][0]).reshape(-1,3); col=np.frombuffer(buf,'u1',q['col'][1],q['col'][0]).reshape(-1,4)
    _,g=np.unique(np.round(P,4),axis=0,return_inverse=True); g=g.ravel(); T=g[I]; E=np.sort(np.r_[T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]],1); u,c=np.unique(E,axis=0,return_counts=True); b=np.unique(u[c==1]); Pg=np.zeros((g.max()+1,3)); Pg[g]=P; B=Pg[b]; hy=j['jp'][j['names'].index('head')][1]; ny=j['jp'][j['names'].index('neck')][1]
    s=(np.abs(B[:,0])<.12)&(B[:,1]>ny-.14)&(B[:,1]<hy+.02); B=B[s]; h,e=np.histogram(B[:,1],bins=24); print(k,'neck',round(ny,3),'head',round(hy,3),'開口',len(B),[(round(e[i],3),int(h[i])) for i in range(24) if h[i]>3])
    if not fix: return
    lo=ny-.055; hi=ny-.005; R=B[(B[:,1]>lo)&(B[:,1]<hi)]; tr=cKDTree(R); d,_=tr.query(P); w=np.clip(1-(d-.004)/.028,0,1); w=w*w*(3-2*w); sel=np.where(w>0)[0]; tP=cKDTree(P); C=col.astype(float); N0=N[:,:3].astype(float); N0/=np.linalg.norm(N0,axis=1,keepdims=True)+1e-9; N1=N0.copy(); C1=C.copy(); G=.010
    for i in sel:
        k_=np.array(tP.query_ball_point(P[i],.024)); k_=k_[(N0[k_]@N0[i])>.2]; ww=np.exp(-((P[k_]-P[i])**2).sum(1)/(2*G*G)); n=(N0[k_]*ww[:,None]).sum(0); n/=np.linalg.norm(n)+1e-9; m_=N0[i]*(1-w[i])+n*w[i]; N1[i]=m_/np.linalg.norm(m_); C1[i]=C[i]*(1-w[i])+(C[k_]*ww[:,None]).sum(0)/ww.sum()*w[i]
    ang=np.degrees(np.arccos(np.clip((N0[sel]*N1[sel]).sum(1),-1,1))); print('  動到',len(sel),'點，法線最多轉',ang.max().round(1),'平均',ang.mean().round(1),'顏色差',np.abs(C1-C)[sel].max(0).round(0))
    N[:,:3]=np.round(N1*127).clip(-127,127).astype('i1'); buf[q['nor'][0]:q['nor'][0]+N.size]=N.tobytes(); cc=np.round(C1).clip(0,255).astype('u1'); buf[q['col'][0]:q['col'][0]+cc.size]=cc.tobytes(); m['b64']=base64.b64encode(bytes(buf)).decode(); json.dump(m,open(f'web/assets/{k}_mesh.json','w'))
if __name__=='__main__':
    for k in sys.argv[2:]: run(k,sys.argv[1]=='fix')
