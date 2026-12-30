import json,base64,numpy as np; from PIL import Image
M=json.load(open('web/assets/boy.json')); buf=open('web/assets/boy.bin','rb').read() if 0 else None
j=json.load(open('web/assets/boy_mesh.json')); b=base64.b64decode(j['b64']); print(len(b), M['geo']['wear'].keys())
def dq(o): 
    q=np.frombuffer(b,'<u2',count=o['q'][1],offset=o['q'][0]).reshape(-1,o['k']); return np.array(o['lo'])+q*np.array(o['st'])
import gzip,zlib
g=M['geo']['wear']
try: P=dq(g['pos']); uv=dq(g['uv'])
except Exception as e: print(e); raise
tx=np.asarray(Image.open('web/assets/boy_wb.webp').convert('RGB'))/255.; H,W=tx.shape[:2]
print(P.min(0),P.max(0),uv.min(0),uv.max(0))
c=tx[np.clip((uv[:,1]%1*H).astype(int),0,H-1),np.clip((uv[:,0]%1*W).astype(int),0,W-1)]
for y0 in np.arange(.30,1.10,.05):
    k=(P[:,1]>y0)&(P[:,1]<y0+.05)&(abs(P[:,0])<.32); 
    if k.any(): print(round(y0,2),k.sum(),c[k].mean(0).round(3),c[k].max(0).round(2))
