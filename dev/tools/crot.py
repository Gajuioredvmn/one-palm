import json,base64,numpy as np
M=json.load(open('web/assets/boy.json')); b=base64.b64decode(json.load(open('web/assets/boy_mesh.json'))['b64'])
def dq(o): return np.array(o['lo'])+np.frombuffer(b,'<u2',count=o['q'][1],offset=o['q'][0]).reshape(-1,o['k'])*np.array(o['st'])
for nm in ('wear','solid','skin'):
    g=M['geo'].get(nm); 
    if not g: continue
    P=dq(g['pos']); I=np.frombuffer(b,{'u4':'<u4','u2':'<u2'}[g['idx'][2]],count=g['idx'][1],offset=g['idx'][0]).reshape(-1,3)
    # weld
    k=np.round(P/.002).astype(int); _,inv=np.unique(k,axis=0,return_inverse=True); inv=inv.ravel(); W=inv[I]
    from collections import Counter
    c=Counter(); [c.update([tuple(sorted((t[0],t[1]))),tuple(sorted((t[1],t[2]))),tuple(sorted((t[2],t[0])))]) for t in W]
    be=[e for e,n in c.items() if n==1]; pos={}
    for i,w in enumerate(inv): pos[w]=P[i]
    B=np.array([(pos[a]+pos[c_])/2 for a,c_ in be]) if be else np.zeros((0,3))
    s=B[(B[:,1]>.6)&(B[:,1]<1.1)&(abs(B[:,0])<.3)] if len(B) else B
    print(nm,len(P),'boundary',len(B),'in trouser zone',len(s))
    if len(s):
        h=np.histogram(s[:,1],bins=np.arange(.6,1.12,.02)); print([(round(y,2),int(n)) for y,n in zip(h[1],h[0]) if n]); cs=s[(abs(s[:,0])<.12)&(s[:,1]<.95)]; print(np.round(cs[:20],3).tolist())
