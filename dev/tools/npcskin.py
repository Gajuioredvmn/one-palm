"""村民皮膚：臉、脖子、露出來的手臂改用跟主角一樣的皮膚光照（粗糙度貼圖的 z 標出哪裡是皮膚）。python3 npcskin.py WHO pkl"""
import sys,pickle,shutil,os; import numpy as np; from PIL import Image; from scipy.ndimage import gaussian_filter as gf
WHO,pk=sys.argv[1:3]; d=pickle.load(open(pk,'rb')); IX=d['names'].index; jp=np.array(d['jp'],float); Bs=[q for q in d['parts'] if q['mat']=='wear' and q['name'] not in('hat','pin','cord','dome')]; n0=f'b/{WHO}_wn0.webp'
if not os.path.exists(n0): shutil.copy(f'web/assets/{WHO}_wn.webp',n0)
wn=np.asarray(Image.open(n0).convert('RGB'),float)/255; H,W=wn.shape[:2]; tx=np.asarray(Image.open(f'web/assets/{WHO}_wb.webp').convert('RGB').resize((W,H),Image.LANCZOS),float)/255; mx,mn=tx.max(2),tx.min(2); sat=(mx-mn)/np.maximum(mx,1e-3); hue=np.where(mx==tx[...,0],((tx[...,1]-tx[...,2])/np.maximum(mx-mn,1e-3))%6*60,999); isk=(hue<36)&(sat>.24)&(mx>.34); lips=(hue>340)|(hue<36); isk|=lips&(sat>.24)&(mx>.40)
reg=np.zeros((H,W)); rgA=np.zeros((H,W)); oth=np.zeros((H,W)); nz=lambda v:v/np.linalg.norm(v)
for B in Bs:
    P=np.asarray(B['P'],float); T=np.asarray(B['T']); U=np.asarray(B['uv'],float); w=np.asarray(B['W']); hd=w[:,IX('head')]+w[:,IX('neck')]; ok=hd>.45; hdy=jp[IX('neck')][1]-.09; ok|=(P[:,1]>hdy)&(np.hypot(P[:,0],P[:,2])<.10)
    if WHO=='man': ok|=(np.abs(P[:,0])>.13)&(P[:,1]>.7)|((np.abs(P[:,0])<.09)&(P[:,1]>1.0)&(P[:,2]>.03))
    if WHO=='he':
        for s in 'RL': W_=jp[IX('hand'+s)]; fd=nz(jp[IX('larm'+s)]-W_); u=(P-W_)@fd; r=np.linalg.norm(P-W_-np.outer(u,fd),axis=1); ok|=(u<.13)&(r<.052)&(u>-.05)
    okt=ok[T].sum(1)>=2
    for t,kt in zip(T,okt):
        a=np.c_[U[t,0]%1*W-.5,U[t,1]%1*H-.5]
        if np.ptp(a,0).max()>200: continue
        m0=np.maximum(np.floor(a.min(0)).astype(int)-1,0); m1=np.minimum(np.ceil(a.max(0)).astype(int)+1,[W-1,H-1]); e1,e2=a[1]-a[0],a[2]-a[0]; D=e1[0]*e2[1]-e1[1]*e2[0]
        if abs(D)<1e-9: continue
        gx,gy=np.meshgrid(np.arange(m0[0],m1[0]+1),np.arange(m0[1],m1[1]+1)); qx,qy=gx-a[0,0],gy-a[0,1]; u=(qx*e2[1]-qy*e2[0])/D; v=(e1[0]*qy-e1[1]*qx)/D; k=(u>=-.03)&(v>=-.03)&(u+v<=1.03); (reg if kt else oth)[gy[k],gx[k]]=1; 
        if kt and np.abs(P[t,0]).min()>.17: rgA[gy[k],gx[k]]=1
isk&=(rgA>0)|(sat>.40)|(WHO!='man'); R=(reg>0).astype(float); v=(isk&(reg>0)).astype(float); m=gf(v,1.8)/np.maximum(gf(R,1.8),1e-4); m=np.clip((m-.35)/.3,0,1)*(gf(R,1.8)>.004)*(1-(oth>0)*(reg==0)); m=np.where(reg>0,m,m); o=wn.copy(); o[...,2]=wn[...,2]*.84*(1-m)+m*1.0; print(WHO,'皮膚佔',round(float(m.mean()),4)); Image.fromarray((np.clip(o,0,1)*255+.5).astype('u1')).save(f'web/assets/{WHO}_wn.webp',quality=90,method=6)
d['extra']['skn']=[*d['extra']['wt'],1]; 
if WHO in('he','man') and not d['extra'].get('ka'): d['extra']['skin']=[round(a*b,3) for a,b in zip(d['extra']['skin'],(.88,.94,.89))]; d['extra']['ka']=1
pickle.dump(d,open(pk,'wb'))
