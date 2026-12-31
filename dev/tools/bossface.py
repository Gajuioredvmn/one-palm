"""大當家的臉：一道刀疤（左眉到顴骨）、濃眉、絡腮鬍渣、鬢角雪白一撮。直接畫在 web/assets/f3_b.webp（原圖 heads/j10/b.webp）"""
import pickle,json,numpy as np; from PIL import Image; from scipy.ndimage import gaussian_filter as gf
d=pickle.load(open('b/f3.pkl','rb')); hd=next(p for p in d['parts'] if p['name']=='head'); F=json.load(open('web/assets/f3.json'))['extra']['face']; k,ty,tz,f=F['k'],F['y'],F['z'],F['f']; Q=(hd['P']-[0,ty,tz])/k; U=hd['uv']; s=f[1]
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1)); mix=lambda a,b,t:a+(b-a)*t; C=np.asarray(Image.open('b/f3_b0.webp').convert('RGB')).astype(float)/255; H,W=C.shape[:2]; pm=np.full((H,W,3),np.nan)
for t in hd['T']:
    a=np.c_[U[t,0]*W-.5,U[t,1]*H-.5]; mn=np.maximum(np.floor(a.min(0)).astype(int),0); mx=np.minimum(np.ceil(a.max(0)).astype(int),[W-1,H-1]); e1,e2=a[1]-a[0],a[2]-a[0]; D=e1[0]*e2[1]-e1[1]*e2[0]
    if abs(D)<1e-9 or (mx<mn).any(): continue
    gx,gy=np.meshgrid(np.arange(mn[0],mx[0]+1),np.arange(mn[1],mx[1]+1)); qx,qy=gx-a[0,0],gy-a[0,1]; u=(qx*e2[1]-qy*e2[0])/D; v=(e1[0]*qy-e1[1]*qx)/D; m=(u>=-.02)&(v>=-.02)&(u+v<=1.02); pm[gy[m],gx[m]]=(1-u[m]-v[m])[:,None]*Q[t[0]]+u[m][:,None]*Q[t[1]]+v[m][:,None]*Q[t[2]]
ok=~np.isnan(pm[...,0]); X,Y,Z=[np.where(ok,pm[...,i],9) for i in range(3)]; fr=ok&(Z>0); rng=np.random.default_rng(3); ns=lambda sx,sy,n=0:gf(np.random.default_rng(n).normal(size=(H,W)),(sy,sx))
# 濃眉
for i in (24,28):
    x0,y0,x1,y1=f[i:i+4]; t=(X-x0)/(x1-x0); yb=mix(y0,y1,np.clip(t,0,1))+.0035*s*np.sin(np.pi*np.clip(t,0,1)); w=np.exp(-((Y-yb)/(.0052*s*(1-.45*np.clip(t,0,1))))**2)*ss(-.12,.06,t)*(1-ss(.92,1.12,t))*fr; st=ns(.6,2.2,5); st=np.clip(.75+st/st.std()*.22,0,1); C=C*(1-(w*st*.80)[...,None])+np.array([.075,.052,.042])*(w*st*.80)[...,None]
# 絡腮鬍渣
mx_,my=f[16],f[17]; ax=np.abs(X-mx_)/s; yy=(Y-my)/s; jaw=ss(.004,-.020,yy)*ss(.004,.020,ax)+ss(-.010,-.022,yy); side=ss(.040,.052,ax)*ss(.060,.020,yy)*ss(-.02,.0,yy+.02)*(Z<.095); mus=np.exp(-((yy-.0155+ax*.18)/.0052)**2)*ss(.034,.026,ax)*ss(.001,.004,ax); bm=np.clip(jaw+side*.75+mus*.95,0,1)*fr*ss(-.075,-.055,yy)*np.clip(1-np.exp(-((ax/.026)**2+((yy)/.0085)**2)**3)*0,0,1)*(1-np.exp(-(((ax/.027)**2+(yy/.0098)**2)**2))); g1=ns(.38,.70,8); g1/=g1.std(); hr=ss(-.1,1.3,g1); al=np.clip(gf(bm,2),0,1); C=C*(1-(al*.36)[...,None]*np.array([.92,1,1])); C=C*(1-(al*hr*.50)[...,None])+np.array([.06,.045,.04])*(al*hr*.50)[...,None]
# 刀疤：從眉毛上面斜斜劃過眼角，到顴骨下面
ex,ey=f[4],f[5]; A=np.array([ex-.004*s,ey+.038*s]); B=np.array([ex+.021*s,ey-.050*s]); L=np.linalg.norm(B-A); dr=(B-A)/L; nn=np.array([-dr[1],dr[0]]); u=((X-A[0])*dr[0]+(Y-A[1])*dr[1])/L; v=(X-A[0])*nn[0]+(Y-A[1])*nn[1]+.0016*s*np.sin(u*7+.6); wd=.00125*s*(.55+.45*np.sin(np.pi*np.clip(u,0,1)))*(1+.25*np.sin(u*37)); en=ss(-.02,.06,u)*(1-ss(.93,1.02,u)); eye=np.sqrt(((X-ex)/(f[6]*1.02))**2+((Y-ey)/(.0066*s))**2); out=ss(.95,1.15,eye); core=np.exp(-(v/wd)**2)*en*fr*out; edge=np.exp(-((np.abs(v)-wd*1.75)/(wd*.8))**2)*en*fr*out
sk=np.array([.80,.56,.50]); C=C*(1-(edge*.30)[...,None]*np.array([.7,1,1])); C=C*(1-core[...,None]*.80)+sk*core[...,None]*.80
for q in (.16,.44,.70,.86): w=np.exp(-((u-q)*L/(.0007*s))**2)*np.exp(-(v/(.0042*s))**4)*fr*out; C=C*(1-w[...,None]*.16*np.array([.8,1,1]))
import os; os.makedirs('heads/j10x',exist_ok=True); Image.fromarray((np.clip(C,0,1)*255+.5).astype('u1')).save('web/assets/f3_b.webp',quality=90,method=6)
from msv import rast
Image.fromarray(np.clip(np.hstack([rast(Q,hd['T'],U,C*255,a,f[22]-.03,f[25]+.06,2400,.105,.05)[0] for a in (0,-40)])*1.2,0,255).astype('u1')).save('r/bf.png'); print('好',os.path.getsize('web/assets/f3_b.webp')//1024)
