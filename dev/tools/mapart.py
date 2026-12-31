"""說書人的江湖圖：舊紙、水墨山水、六門的硃砂印 → web/assets/ui/map.webp"""
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.ndimage import gaussian_filter as G, zoom
W,H=1080,1920; R=np.random.RandomState(12); Y,X=np.mgrid[0:H,0:W].astype(float)
def noise(s,seed,o=5):
    r=np.random.RandomState(seed); a=np.zeros((H,W)); w=1; t=0
    for _ in range(o): n=(int(H/s)+3,int(W/s)+3); q=zoom(r.rand(*n),s,order=3)[:H,:W]; a+=w*q; t+=w; w*=.55; s=max(2,s/2)
    return a/t
pp=np.asarray(Image.open('web/assets/ui/paper.webp').convert('RGB').resize((W,H),Image.LANCZOS)).astype(float)/255; fib=noise(260,3); base=pp*.55+np.array([.80,.71,.53])*.45; base*=(.86+.24*fib)[...,None]; ink=np.zeros((H,W)); n1=noise(90,5); n2=noise(26,7,4); n3=noise(9,9,3)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def mountain(cx,by,w,h,seed,k=1.,sharp=1.25,peaks=3):   # 一座山：山脊濃、往下淡進霧裡，皴法一筆一筆
    global ink
    r=np.random.RandomState(seed); x=np.arange(W); f=np.zeros(W)
    for i in range(peaks): c=cx+w*(r.uniform(-.34,.34) if i else 0); ww=w*r.uniform(.16,.30)*(1.25 if i==0 else 1); f=np.maximum(f,(1 if i==0 else r.uniform(.45,.80))*np.exp(-(np.abs(x-c)/ww)**sharp))
    e=np.clip(1-(np.abs(x-cx)/(w*.62))**4,0,1); q=zoom(r.rand(40),W/40,order=3)[:W]; q2=zoom(r.rand(160),W/160,order=3)[:W]; top=by-h*(f*(.84+.32*q)+.030*q2)*e-4; T=np.broadcast_to(top,(H,W)); d=Y-T; ins=(d>0)&(e>0)
    rng_=np.exp(-d/(h*.030))*.80; wash=np.exp(-d/(h*.34))*.42*(.55+.9*n1); g=np.gradient(top); sh=ss(-.2,1.2,g)[None,:]*np.exp(-d/(h*.40))*.40; ct=(np.sin(X*.23+Y*.10*np.sign(g)[None,:]*1.6+n2*22)>.62)*np.exp(-d/(h*.26))*.36*ss(.35,.7,n2); a=np.clip(rng_*(.6+.7*n3)+wash+sh+ct,0,1)*k*ins; a*=np.broadcast_to(ss(0,.75,e),(H,W))*(1-ss(by-h*.10,by+h*.16,Y)); fade=1-ss(.45,1.0,d/(h+1)); a*=fade; veil=ins*np.exp(-d/(h*.55))*.55*np.broadcast_to(ss(0,.5,e),(H,W)); ink=np.maximum(ink*(1-veil),a)
for a in [(250,470,520,250,1,.42),(860,430,560,230,2,.38),(560,640,700,210,3,.30),(130,900,420,220,4,.36),(980,930,420,250,5,.36),(520,1180,760,210,6,.28),(200,1420,520,250,7,.36),(900,1480,520,260,8,.36),(560,1700,820,190,9,.30)]: mountain(*a,peaks=4)
MT=dict(少林=(330,520,470,330,21),武當=(740,1010,430,400,22),峨嵋=(250,1180,430,360,23),崑崙=(170,760,420,440,24),崆峒=(790,560,430,320,25),丐幫=(850,1420,400,240,26))
for n,(cx,by,w,h,sd) in sorted(MT.items(),key=lambda q:q[1][1]): mountain(cx,by,w,h,sd,1.,1.35,3)
# 兩條江：留白，兩岸淡墨
for (x0,y0,x1,y1,wd,sd) in [(1060,700,40,900,20,1),(40,1300,1060,1240,28,2)]:
    t=np.clip((X-min(x0,x1))/abs(x1-x0),0,1); t=t if x1>x0 else 1-t; yc=y0+(y1-y0)*t+60*np.sin(t*7+sd)+26*np.sin(t*17+sd*3); d=np.abs(Y-yc); w=wd*(.6+.7*n1); riv=ss(w*1.25,w*.8,d); bank=np.exp(-((d-w*1.15)/4)**2)*.42*(.4+n2); ink=ink*(1-riv*.92)+bank*(1-riv)*.8; ln=(np.sin((Y-yc)*.55+n1*8)>.86)*riv*.16*ss(.4,.7,n2); ink=np.maximum(ink,ln)
fog=ss(.46,.72,noise(210,31))*ss(260,420,Y); ink*=1-.55*fog; ink=G(ink,.7)*.95; ink=np.clip(ink*(.82+.36*n3),0,1)
C=base*(1-ink[...,None])+np.array([.085,.075,.070])*ink[...,None]; v=((X/W-.5)**2*1.5+(Y/H-.5)**2*1.3); C*=(1-v*.95)[...,None]; edge=np.minimum.reduce([X,W-X,Y,H-Y])+n1*70-35; C*=(.55+.45*ss(0,46,edge))[...,None]
im=Image.fromarray((np.clip(C,0,1)*255).astype('u1')); from fontTools.ttLib import TTFont; CM=TTFont('/home/claude/wx/src/YujiBoku-Regular.ttf').getBestCmap(); F=lambda s,ch='六':ImageFont.truetype('/home/claude/wx/src/YujiBoku-Regular.ttf' if ord(ch) in CM else '/home/claude/fonts/wk.ttf',s)
def vtext(t,x,y,s,col,a=235,gap=1.02):
    global im
    L=Image.new('L',im.size,0); d=ImageDraw.Draw(L)
    for i,ch in enumerate(t): d.text((x,y+i*s*gap),ch,font=F(s,ch),fill=a,anchor='mm')
    m=np.asarray(L).astype(float)/255*(.72+.45*n3); m=np.clip(G(m,.5),0,1)[...,None]; A=np.asarray(im).astype(float)/255; im=Image.fromarray((np.clip(A*(1-m)+np.array(col)*m,0,1)*255).astype('u1'))
def seal(t,x,y,s):
    global im
    pad=int(s*.24); w=s+pad*2; h=int(len(t)*s*1.04)+pad*2; L=Image.new('L',im.size,0); d=ImageDraw.Draw(L); d.rounded_rectangle([x-w//2,y,x+w//2,y+h],6,fill=235)
    for i,ch in enumerate(t): d.text((x,y+pad+s*.5+i*s*1.04),ch,font=F(s,ch),fill=0,anchor='mm')
    m=np.asarray(L).astype(float)/255*ss(.18,.40,n3*.6+n2*.4); m=G(m,.6)[...,None]*.92; A=np.asarray(im).astype(float)/255; im=Image.fromarray((np.clip(A*(1-m)+np.array([.60,.10,.06])*A.mean(2,keepdims=True)**.12*m,0,1)*255).astype('u1'))
seal('少林',470,196,46); seal('武當',902,640,46); seal('峨嵋',96,900,46); seal('崑崙',318,372,46) if 0 else seal('崑崙',52+30,470,46); seal('崆峒',980,250,46); seal('丐幫',1000,1190,46)
vtext('天下六門',934,1590,74,(.09,.08,.075)); 
im.save('web/assets/ui/map.webp',quality=84,method=6); import os; print(os.path.getsize('web/assets/ui/map.webp')//1024,'KB'); im.resize((540,960)).save('r/map.jpg',quality=88)
