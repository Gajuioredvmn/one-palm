"""角色打包：python3 pack.py b/hero4.pkl hero"""
import pickle,sys,json,numpy as np,io
from PIL import Image
from cc import vn
MATS=['robe','trim','white','brocade','silver','leather','jade','trouser','boot','sole','lacquer','wrap','coat','vest','sash','iron','fur','steel','cord']
d=pickle.load(open(sys.argv[1],'rb')); out=sys.argv[2]; B=bytearray(); M={'names':d['names'],'par':[int(x) for x in d['par']],'jp':np.round(d['jp'],5).tolist(),'geo':{},'sheets':[],'tint':[int(x) for x in d['tint']]}
def put(a,t):
    global B
    a=np.ascontiguousarray(np.asarray(a).astype(t)); 
    while len(B)%4: B+=b'\0'
    o=len(B); B+=a.tobytes(); return [o,int(a.size),np.dtype(t).str[1:]]
def top4(W):
    i=np.argsort(-W,1)[:,:4]; w=np.take_along_axis(W,i,1); w=w/(w.sum(1,keepdims=True)+1e-9); q=np.floor(w*255).astype(int); q[:,0]+=255-q.sum(1); return i,q
def putq(a):   # 16 位元量化
    a=np.asarray(a,float); lo,hi=a.min(0),a.max(0); st=np.maximum(hi-lo,1e-9)/65535; return dict(q=put(np.round((a-lo)/st),'u2'),lo=lo.tolist(),st=st.tolist(),k=a.shape[1])
groups={'solid':[], 'skin':[], 'hair':[], 'hand':[], 'wear':[]}
for p in d['parts']: groups['skin' if p['mat'] in('face','skin') else p['mat'] if p['mat'] in('hair','hand','wear') else 'solid'].append(p)
def weld(P,N,UV,X,T):   # 相同頂點合併
    k=np.c_[np.round(P*2e4),np.round(N*60),np.round(UV*4e3),X].astype(np.int64); _,i,v=np.unique(k,axis=0,return_index=True,return_inverse=True); return i,v.ravel()[T]
for g,L in groups.items():
    if not L: continue
    P,N,UV,W,T,mi,col,tan,o=[],[],[],[],[],[],[],[],0
    for p in L:
        n=len(p['P']); P.append(p['P']); N.append(p['N'] if g!='solid' or p['name'] in('robe',) or p['mat']=='wear' else vn(p['P'].astype(float),p['T'])); UV.append(p['uv']); W.append(p['W']); T.append(p['T']+o); o+=n; mi.append(np.full(n,MATS.index(p['mat']) if p['mat'] in MATS else 0)); col.append(p['ex'].get('col',np.ones((n,4)))); tan.append(p['ex'].get('tan',np.zeros((n,3))))
    P,N,UV,W,T,mi,col,tan=map(np.concatenate,(P,N,UV,W,T,mi,col,tan)); i,T=weld(P,N,UV,np.c_[mi,np.round(col*255)],T); T=T[(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2])]; P,N,UV,W,mi,col,tan=[a[i] for a in (P,N,UV,W,mi,col,tan)]
    bi,bw=top4(W); M['geo'][g]=dict(n=len(P),pos=putq(P),nor=put(np.c_[np.round(N*127),mi],'i1'),uv=putq(UV),bi=put(bi,'u1'),bw=put(bw,'u1'),col=put(np.clip(np.round(col*255),0,255),'u1'),tan=put(np.c_[np.round(tan*127),mi*0],'i1'),idx=put(T,'u2' if len(P)<65536 else 'u4')); print(g,len(P),len(T))
for s in d['sheets']:
    P,W=s['P'],s['W']; nv,nu=P.shape[:2]; bi,bw=top4(W.reshape(-1,W.shape[-1])); e={k:(np.round(np.asarray(v,float),5).tolist() if isinstance(v,(np.ndarray,list)) else v) for k,v in s['ex'].items()}
    M['sheets'].append(dict(name=s['name'],nu=nu,nv=nv,mat=s['mat'],kind=s['kind'],P=put(P,'f4'),rest=put(s['rest'],'f4'),pin=put(s['pin'],'f4'),bi=put(bi,'u1'),bw=put(bw,'u1'),ex=e))
if 'sword' in d: M['sword']={k:np.round(v,5).tolist() for k,v in d['sword'].items()}
if 'extra' in d: M['extra']=d['extra']
_h=[q for q in d['parts'] if q['name']=='hands' and q['mat']=='hand']
if _h:   # 手腕那一圈的手的顏色：手臂往下漸漸變成同一個顏色，接縫才看不出來
    import os; _h=_h[0]; _i=[i for i,n in enumerate(d['names']) if n[:5]=='larmT']; _k=np.asarray(_h['W'])[:,_i].sum(1); _k=_k>np.percentile(_k,96); _im=np.asarray(Image.open(f'web/assets/{out}_hb.webp').convert('RGB'),float)/255 if os.path.exists(f'web/assets/{out}_hb.webp') else None
    if _im is not None and _k.sum()>5: _u=np.asarray(_h['uv'])[_k]; _c=_im[np.clip((_u[:,1]%1*_im.shape[0]).astype(int),0,_im.shape[0]-1),np.clip((_u[:,0]%1*_im.shape[1]).astype(int),0,_im.shape[1]-1)]; M['extra']=dict(M['extra'],arm=[round(float(x),4) for x in (_c**2.2).mean(0)]); print('手腕顏色',M['extra']['arm'],'臉色',(np.array(M['tint'])/255)**2.2)
open(f'web/assets/{out}.bin','wb').write(B); json.dump(M,open(f'web/assets/{out}.json','w'),separators=(',',':')); print(out,len(B)//1024,'KB')
hd=d['hd']; hd='' if hd is None else hd if '/' in hd else 'heads/'+hd; import base64; json.dump({'b64':base64.b64encode(bytes(B)).decode()},open(f'web/assets/{out}_mesh.json','w'))
for k,q in (('b',90),('n',86),('m',80)) if hd else (): 
    im=Image.open(f'{hd}/{k}.webp').convert('RGB'); im.save(f'web/assets/{out}_{k}.webp',quality=q)
