import sys; from fistlib import *; from scipy.spatial.transform import Rotation as Ro
who=sys.argv[1]; M=json.load(open(f'web/assets/{who}.json')); B=open(f'web/assets/{who}.bin','rb').read(); g=M['geo']['hand']; rd=lambda a:np.frombuffer(B,dtype='<'+a[2] if a[2][-1]!='1' else a[2],count=a[1],offset=a[0]); dq=lambda q:rd(q['q']).reshape(-1,q['k'])*np.array(q['st'])+np.array(q['lo'])
P=dq(g['pos']); bi=rd(g['bi']).reshape(-1,4).astype(int); bw=rd(g['bw']).reshape(-1,4)/255.; fd=rd(g['fd']).reshape(-1,4)[:,:3]/32767*M['fist']['st']; T=rd(g['idx']).reshape(-1,3).astype(int); jp=np.array(M['jp']); par=M['par']; nm=M['names']; S=Image.new('RGB',(1800,600))
for r,s in enumerate('RL'):
    X=np.tile(np.eye(4),(len(nm),1,1))
    for a in range(1,6):
        for b in range(1,4):
            i=nm.index(f'f{a}{b}{s}'); p=par[i]; R=Ro.from_quat(M['fist'][s][(a-1)*3+b-1]).as_matrix(); c=X[p][:3,:3]@jp[i]+X[p][:3,3]; X[i][:3,:3]=R; X[i][:3,3]=c-R@jp[i]
    A=(X[bi]*bw[...,None,None]).sum(1); Q=np.einsum('nab,nb->na',A[:,:3,:3],P+fd)+A[:,:3,3]; sel=np.array([nm[k][-1]==s for k in range(len(nm))])[bi[np.arange(len(bi)),bw.argmax(1)]]; t=T[sel[T].all(1)]; i3=nm.index('f31'+s); c=jp[i3]; h=jp[nm.index('hand'+s)]; f=c-h; f/=np.linalg.norm(f); n=np.cross(jp[nm.index('f21'+s)]-h,jp[nm.index('f51'+s)]-h); n/=np.linalg.norm(n); u=np.cross(f,n)
    for k,v in enumerate((n,-n,u,-u,f+.2*n,u*.7+n*.7+f*.3)): S.paste(render(Q,t,v,S=300,c=c-f*.02,sz=.085),(300*k,300*r))
S.save(f'r/fc.png')
