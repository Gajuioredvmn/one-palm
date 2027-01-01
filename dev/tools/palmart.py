import numpy as np,cv2,base64,json; from PIL import Image; from scipy import ndimage as nd
S=np.asarray(Image.open('r/pm_shade.png').convert('RGBA'),float)/255; A=S[...,3]; g=S[...,:3].mean(-1)/np.maximum(A,1e-3); al=np.asarray(Image.open('r/pm_alb.png').convert('RGBA'),float)/255; lum=(al[...,:3]@[.3,.6,.1])
H,W=A.shape; G=nd.gaussian_filter; rng=np.random.default_rng(5)
def ins(x,s): return G(x*A,s)/np.maximum(G(A,s),1e-3)      # 只在手裡面模糊
noise=lambda s,seed:(lambda n:(n-n.min())/np.ptp(n))(G(np.random.default_rng(seed).normal(size=(H,W)),s))
inn=nd.distance_transform_edt(A>.5); fz=np.clip((ins(g,9)-ins(g,1.8))*12-.16,0,1); fz=fz*(np.arange(H)[:,None]<620)+0*fz   # 指節的橫紋
def stroke(pts,w,seed):   # 掌紋：一筆帶過，頭尾收尖
    from scipy.interpolate import splprep,splev
    p=np.array(pts,float); p=(p-[20,40])/.4+[0,80]; tck,_=splprep(p.T,s=0,k=min(3,len(p)-1)); u=np.linspace(0,1,900); x,y=splev(u,tck); r=np.random.default_rng(seed); jt=nd.gaussian_filter1d(r.normal(size=900),40)*9; wd=w*np.sin(np.pi*np.clip(u*.93+.05,0,1))**.55*(1+nd.gaussian_filter1d(r.normal(size=900),25)*1.6); im=np.zeros((H,W),'f4')
    for i in range(899): cv2.line(im,(int(x[i]*8),int((y[i]+jt[i])*8)),(int(x[i+1]*8),int((y[i+1]+jt[i+1])*8)),float(.72+.28*np.sin(np.pi*u[i])),max(1,int(round(wd[i]))),cv2.LINE_AA,3)
    return G(im,1.7)*(.62+.38*noise(5,seed+30))
pl=np.maximum.reduce([stroke([(126,301),(160,307),(205,301),(245,284),(268,262)],6,1),stroke([(304,287),(272,308),(236,331),(200,349),(166,364)],5,2),stroke([(303,293),(264,322),(243,350),(238,384),(247,414),(262,440)],6,3),stroke([(232,262),(226,300),(218,350),(214,396)],3,4)*.22,stroke([(300,310),(284,330),(274,352)],3,5)*.35])
cre=np.clip(np.maximum(fz*1.15,pl*.92),0,1)*np.clip((inn-4)/7,0,1)
shd=np.clip((.93-ins(g,3))/.55,0,1); rim=np.exp(-(inn/26.)**1.2)*(A>.5)
yw=1060; fade=1-np.clip((np.arange(H)[:,None]-yw-70*(noise(16,2)-.5)-34*(noise(4,3)-.5))/60,0,1)
# ---- 秘笈：墨線勾邊（粗細有變化）、皴出骨肉、掌紋 ----
wth=3.4+5.4*noise(38,7); line=np.clip(1-np.abs(inn-wth*.6)/(wth*.62),0,1)*(A>.3); line*=.72+.45*noise(7,9); line=np.maximum(line,0)
dry=np.clip((noise(1.3,11)*.55+noise(5,12)*.45-.36)*3.2,0,1)
wash=(shd*.80+rim*.42)*(.55+.45*dry); D=1-(1-np.clip(line,0,1)*.96)*(1-np.clip(cre*1.25,0,1)*.92)*(1-np.clip(wash,0,1)*.70)*(1-.05*A); D*=fade*(A>.02)
ink=np.zeros((H,W,4)); ink[...,:3]=np.array([26,18,12])/255; ink[...,3]=np.clip(D,0,1)
ys=slice(80,1180); Image.fromarray((ink[ys]*255).astype('u1')).resize((480,int(480*1100/W)),Image.LANCZOS).save('web/assets/ui/palm_ink.webp',quality=82,method=6,alpha_quality=88)
# ---- 按鈕、載入：輪廓一條路徑＋一張只有暗部的圖 ----
xa=np.where(A[1000]>.5)[0]; xm,xw=(xa.min()+xa.max())/2,(xa.max()-xa.min())/2; m=((A>.5)&(np.arange(H)[:,None]<965+62*np.sqrt(np.clip(1-((np.arange(W)[None]-xm)/xw)**2,0,1))+10*(noise(24,4)-.5))).astype('u1'); cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(cs,key=len)[:,0].astype(float); k=11; c=nd.uniform_filter1d(c,k,axis=0,mode='wrap'); c=cv2.approxPolyDP(c.astype('f4')[:,None],1.6,True)[:,0]
# 放進 200×200 的框：手高約 142
x0,y0,x1,y1=c[:,0].min(),c[:,1].min(),c[:,0].max(),c[:,1].max(); sc=142/(y1-y0); cx=(x0+x1)/2; ox,oy=100-cx*sc,28-y0*sc; pts=c*sc+[ox,oy]; print('點',len(pts),pts.min(0),pts.max(0))
n=len(pts); d='M%.1f %.1f'%tuple((pts[0]+pts[-1])/2)
for i in range(n): p,q=pts[i],(pts[i]+pts[(i+1)%n])/2; d+='Q%.1f %.1f %.1f %.1f'%(*p,*q)
d+='z'
E_=1-(1-np.clip(cre*1.35,0,1)*.90)*(1-np.clip(shd*.95,0,1)*.62)*(1-np.clip(rim,0,1)*.50); E_=np.clip(E_*m,0,1); ov=np.zeros((H,W,4)); ov[...,:3]=np.array([20,10,4])/255; ov[...,3]=E_
X0,Y0,X1,Y1=int(x0)-6,int(y0)-6,int(x1)+6,int(y1)+6; im=Image.fromarray((ov[Y0:Y1,X0:X1]*255).astype('u1')); w_=300; im=im.resize((w_,int(w_*(Y1-Y0)/(X1-X0))),Image.LANCZOS); im.save('web/assets/ui/palm_sh.webp',quality=70,method=6,alpha_quality=80)
b64=base64.b64encode(open('web/assets/ui/palm_sh.webp','rb').read()).decode(); box=[X0*sc+ox,Y0*sc+oy,(X1-X0)*sc,(Y1-Y0)*sc]; json.dump(dict(d=d,box=[round(float(v),2) for v in box],img=b64),open('r/palm.json','w')); print('路徑',len(d),'圖',len(b64)//1024,'KB',box)
# 預覽
o=Image.new('RGB',(1100,560),(201,178,132)); i=Image.open('web/assets/ui/palm_ink.webp'); o.paste(i,(20,40),i)
b=Image.new('RGB',(520,560),(14,11,8)); mk=Image.new('L',(200*4,200*4),0); from PIL import ImageDraw; q=[tuple(p*4) for p in pts]; ImageDraw.Draw(mk).polygon(q,fill=255); f=Image.new('RGB',mk.size,(241,234,216)); bb=Image.new('RGB',mk.size,(14,11,8)); bb.paste(f,(0,0),mk); s_=im.resize((int(box[2]*4),int(box[3]*4)),Image.LANCZOS); bb.paste(s_,(int(box[0]*4),int(box[1]*4)),s_); b.paste(bb.resize((420,420),Image.LANCZOS),(10,20)); b.paste(bb.resize((110,110),Image.LANCZOS),(400,430)); o.paste(b,(570,0)); o.save('r/palm_pv.jpg',quality=92)
