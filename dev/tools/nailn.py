import numpy as np,glb; from PIL import Image
J,acc,img=glb.load('b/hand_hero.glb'); p=J['meshes'][0]['primitives'][0]; a=p['attributes']; sk=J['skins'][0]; nm=np.array([J['nodes'][j]['name'] for j in sk['joints']]); IB=acc(sk['inverseBindMatrices']).reshape(-1,4,4); jo={n:np.linalg.inv(IB[k].T)[:3,3] for k,n in enumerate(nm)}
P=acc(a['POSITION']).astype(float);N=acc(a['NORMAL']).astype(float);uv=acc(a['TEXCOORD_0']).astype(float);ji=acc(a['JOINTS_0']).astype(int);w=acc(a['WEIGHTS_0']).astype(float)
hn=np.asarray(Image.open('web/assets/boy_hn.webp').convert('RGB'),float)/255; z=hn[np.clip((uv[:,1]%1*1024).astype(int),0,1023),np.clip((uv[:,0]%1*1024).astype(int),0,1023),2]
nz=lambda v:v/np.linalg.norm(v); W=jo['hand']; f=nz(jo['middle_proximal']-W); n=np.cross(jo['index_proximal']-W,jo['little_proximal']-W); 
n=nz(n-f*(n@f)); print('n0',n)
for sgn in (1,):
    n_=n if n[2]>0 else -n; t=np.cross(f,n_)
    for fn in ('thumb','index','middle'):
        m=((w*(nm[ji]==fn+'_distal')).sum(1)>.8)&(z<.40); v=nz(N[m].mean(0)); print(fn,'指甲朝',[round(float(v@q),2) for q in (f,n_,t)],m.sum())
    print('拇指在虎口側?', (jo['thumb_distal']-W)@t, (jo['index_proximal']-W)@t)
