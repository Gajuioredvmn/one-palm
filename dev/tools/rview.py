import sys,json,base64; sys.path.insert(0,'/home/claude/wx'); from fistlib import *
r=json.load(open('b/ready.json')); d=lambda s,t:np.frombuffer(base64.b64decode(s),t)
T=np.concatenate([d(m['idx'],np.uint32).reshape(-1,3) for m in r['meshes']]).astype(int); P=[d(o['P'][0],np.float32).reshape(-1,3).astype(float) for o in r['out']]
np.savez('b/ready.npz',T=T,P=np.array(P),names=[b[0] for b in r['out'][0]['bones']],M=np.array([[np.array(b[1]).reshape(4,4).T for b in o['bones']] for o in r['out']]),skin=len(d(r['meshes'][0]['idx'],np.uint32))//3)
print(T.shape,[p.min(0).round(3) for p in P],[p.max(0).round(3) for p in P],[b[0] for b in r['out'][0]['bones']])
