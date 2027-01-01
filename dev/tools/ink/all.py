import sys,os; sys.path.insert(0,'/home/claude/wx/ink'); from peak import *; from PIL import Image,ImageFont,ImageDraw
O='/home/claude/wx/web/assets/ink/'; os.makedirs(O,exist_ok=True); W=sys.argv[1:]
on=lambda k: not W or k in W
def needles(I,x,y,R,ink,clip=None,up=1.0):
    r=I.r; m=np.zeros((I.h,I.w),np.float32); cv2.ellipse(m,((x,y-R*.25),(R*1.9,R*1.1),0),1,-1); x0,x1=max(0,int(x-R*1.6)),min(I.w,int(x+R*1.6)); y0,y1=max(0,int(y-R*1.6)),min(I.h,int(y+R*1.3)); s=m[y0:y1,x0:x1]; s=cv2.GaussianBlur(s,(0,0),R*.16)*(.16+.20*r.random())*ink*(.6+.8*I.grain[y0:y1,x0:x1]); I.K[y0:y1,x0:x1]=1-(1-I.K[y0:y1,x0:x1])*(1-s); I.A[y0:y1,x0:x1]=np.maximum(I.A[y0:y1,x0:x1],np.clip(s*3.2,0,.9))
    for k in range(r.integers(20,30)):
        a=np.radians(r.uniform(-196,16)); L=R*r.uniform(.65,1.05)*(1.1 if abs(np.cos(a))>.6 else .8); e=(x+np.cos(a)*L*1.15,y+np.sin(a)*L*.72); I.stroke([(x+r.normal(0,R*.05),y+r.normal(0,R*.04)),((x+e[0])/2+r.normal(0,1.5),(y+e[1])/2-R*.03),e],max(2.,R*.045),ink*r.uniform(.6,1),.25,(.1,.55),step=4,hair=3)
def pine(I,x,y,s,lean=.35,ink=1.,seed=1,nb=8):
    r=I.r=np.random.default_rng(seed); K0=I.K.copy(); P=[np.array([x,y],float)]; d=np.array([lean*.3,-1.])
    for i in range(6): d+= [r.normal(lean*.14,.30),0]; P.append(P[-1]+d/np.linalg.norm(d)*s*.145*(1 if i else 1.2))
    T=spl(P,step=4); n=len(T); ww=np.interp(np.linspace(0,1,n),[0,.12,.5,1],[.105,.075,.050,.020])*s; d=np.gradient(T,axis=0); N=np.c_[-d[:,1],d[:,0]]/(np.linalg.norm(d,axis=1,keepdims=True)+1e-6); m=I.poly(np.vstack([T+N*ww[:,None]*.5,(T-N*ww[:,None]*.5)[::-1]])); I.A=np.maximum(I.A,m); I.wash(m,.45*ink,.3,1.5)
    for sg in (-1,1): E=T+N*ww[:,None]*.5*sg; [I.stroke(E[i:i+r.integers(14,34)]+r.normal(0,.8,2),[s*.006,s*.016 if sg>0 else s*.009,s*.004],ink*r.uniform(.7,1),.4,(.1,.3)) for i in range(0,n-16,12)]
    for i in range(0,n-3,2):   # 樹皮的鱗
        if r.random()<.75: o=T[i]+N[i]*ww[i]*r.uniform(-.38,.42); q=ww[i]*r.uniform(.10,.22); I.stroke([o+[-q,-q*.4],o+[0,q*.7],o+[q,-q*.3]],max(1.5,q*.5),ink*r.uniform(.5,.95),.4,(.2,.4),step=2,hair=4)
    for k in range(nb):
        t=.36+.64*k/(nb-1); i=min(n-1,int(t*(n-1))); sg=(-1)**k if r.random()<.85 else 1; L=s*r.uniform(.24,.44)*(1.25-.65*t); b=T[i]; Q=[b]; a=np.radians(r.uniform(-28,8))
        for j in range(4): a+=r.normal(.06,.20); Q.append(Q[-1]+np.array([sg*np.cos(a),np.sin(a)])*L/4)
        I.stroke(Q,[s*.026*(1.3-t),s*.016,s*.007],ink,.3,(.02,.3)); S=spl(Q,step=5)
        for j in range(3+int(L/s*9)): q=S[int((len(S)-1)*r.uniform(.25,1))]+[r.normal(0,s*.016),-s*r.uniform(0,.035)]; needles(I,q[0],q[1],s*r.uniform(.050,.078),ink*r.uniform(.65,1))
        needles(I,S[-1][0],S[-1][1],s*.066,ink)
    for j in range(5): needles(I,T[-1][0]+r.normal(0,s*.05),T[-1][1]+r.normal(0,s*.03),s*r.uniform(.055,.08),ink)
    for k in range(5): a=np.radians(r.uniform(150,390)); q=P[0]+[0,-s*.01]; I.stroke([q,q+np.array([np.cos(a),abs(np.sin(a))*.5])*s*.05,q+np.array([np.cos(a),abs(np.sin(a))*.35])*s*r.uniform(.09,.16)],[s*.03,s*.018,s*.006],ink,.35,(.02,.4))
    I.A=np.maximum(I.A,np.clip((I.K-K0)*1.5,0,1))
def rock(I,cx,by,w,h,seed,tone=1.):
    r=I.r=np.random.default_rng(seed); k=r.integers(6,9); P=[(cx-w*.5,by)]; 
    for i in range(k): t=(i+.5)/k; P.append((cx-w*.5+w*t+r.normal(0,w*.03),by-h*(np.sin(np.pi*min(1,max(0,t*.9+.05)))**.6)*r.uniform(.68,1.05)))
    P.append((cx+w*.52,by)); P=jag(np.array(P,float),r,w*.4,.8); m=I.poly(np.vstack([P,[[cx,by+h*.10]]])); yy=(np.arange(I.h)[:,None]-(by-h))/h; xx=(np.arange(I.w)[None]-cx)/w; n=fbm(I.h,I.w,w*.3,4,seed); ft=np.clip((1.14-yy+(n-.5)*.35)/.30,0,1); a=m*ft; I.K*=1-a; I.A=np.maximum(I.A,a); sh=np.clip(.35+xx*1.1+(n-.5)*1.8+yy*.25,0,1); I.wash(sh*m,.55*tone,.2,3,a); I.wash((sh>.62)*m,.50*tone,.3,1.6,a)
    for f in range(4):   # 分面
        t=r.uniform(.15,.85); q=P[int(len(P)*t)]; Q=[q]; 
        for j in range(4): Q.append(Q[-1]+np.array([r.normal(0,w*.05),h*r.uniform(.12,.24)])); 
        I.stroke(Q,[6,4.5,2],.85*tone,.5,(.03,.5),clip=a); S=spl(Q,step=8)
        for o in S:
            if r.random()<.75: L=r.uniform(.10,.26)*h; I.stroke([o+[r.uniform(0,10),0],o+[L*.35+r.normal(0,4),L]],[r.uniform(8,16),4,1.5],r.uniform(.4,.95)*tone,r.uniform(.5,.95),(.05,.5),clip=a)
    i=0
    while i<len(P)-3: j=min(len(P),i+r.integers(5,14)); I.stroke(P[i:j],[3,r.uniform(5,14),2],r.uniform(.6,1)*tone,.4,(.1,.3)); i=j-r.integers(-1,2)
    for _ in range(9): I.dots(cx+r.uniform(-.5,.5)*w,by-h*r.uniform(.0,.2),r.integers(2,6),8,4.5,.85*tone)
    for _ in range(26): x=cx+r.uniform(-.62,.62)*w; L=h*r.uniform(.10,.24); I.stroke([(x,by+r.uniform(-3,6)),(x+r.normal(0,5),by-L*.6),(x+r.normal(0,16),by-L)],2.6,r.uniform(.4,.9)*tone,.25,(.05,.6),step=3,hair=3)
    I.A=np.maximum(I.A,np.clip(I.K*1.4,0,1))
def save(I,n,sz=None,q=80): im=I.out(O+n+'.webp',sz,q); print(n,im.size,os.path.getsize(O+n+'.webp')//1024,'KB'); return im
PAP=np.array([237,228,203])/255.
def prev(im,n,w=900): a=np.asarray(im,float)/255; c=np.ones(a.shape[:2]+(3,))*PAP*(1-a[...,3:])+a[...,:3]*PAP*a[...,3:]; J=Image.fromarray((c*255).astype('u1')); J.resize((w,int(w*J.height/J.width)),Image.LANCZOS).save(f'/home/claude/wx/r/ink_{n}.jpg',quality=86)
if on('far'):
    I=Ink(4096,760,2); r=np.random.default_rng(4)
    for lay,(ink,base,amp) in enumerate([(.14,430,190),(.21,520,200),(.30,620,190)]):
        n=fbm(1,4096+600,420-90*lay,6,20+lay,.55)[0]; n=n[:4096]*(1-np.clip((np.arange(4096)-3496)/600,0,1))+np.roll(n,0)[:4096][::-1][::-1]*0+np.clip((np.arange(4096)-3496)/600,0,1)*n[np.clip(np.arange(4096)-3496,0,599)]; n=(n-n.min())/(n.max()-n.min()); y=base-amp*n**1.5*1.9+80; yy=np.arange(760)[:,None]; d=(yy-y[None]); a=np.clip(d/2.5,0,1)*np.clip(1-d/300,0,1)**1.1; I.K=I.K*(1-a*.8)+a*ink*(.75+.5*fbm(760,4096,160,4,30+lay)); I.A=np.maximum(I.A,a); I.K=1-(1-I.K)*(1-np.clip(1-np.abs(d)/3,0,1)*ink*.9); I.C=I.C*(1-a[...,None]*np.array([.16,.06,0])*.5)
    prev(save(I,'far',(2048,380),78),'far',1600)
PK=[('m1',1500,1700,[(750,120,330,1500,5,1.,7,6,.45,0)]),('m2',1400,1500,[(700,140,360,1300,23,.90,6,5,.35,.1)]),('m3',1500,1300,[(760,150,420,1100,41,.80,6,5,.3,.15)]),('m4',1100,1600,[(540,110,240,1450,58,.95,5,6,.4,0)]),('m5',1800,1200,[(640,240,360,920,71,.55,5,3,.15,.35),(1230,330,330,840,77,.60,5,3,.15,.35)])]
for n,w,h,L in PK:
    if on(n):
        I=Ink(w,h,7)
        for (cx,top,pw,ph,sd,tone,k,tr,wm,cl) in L: massif(I,cx,top,pw,ph,sd,tone,1.05,k,tr,wm,cl,sharp={'m2':.72,'m3':.62}.get(n,1.1),cun=1.1)
        prev(save(I,n,(w//2,h//2),78),n,500)
if on('cliff'):
    I=Ink(1500,1700,5); peak(I,360,560,420,1300,1.15,7,.55,-.1,(.62,1.02),1.35,5,1.3,91,.5,0,1.5); peak(I,700,820,300,1000,1.1,6,.6,.1,(.6,1.02),1.3,4,1.2,95,.5,0,1.4); pine(I,560,800,760,.55,1.,12,9); prev(save(I,'cliff',(1000,1133),80),'cliff',700)
if on('pine'): I=Ink(1200,1200,6); pine(I,520,1120,1120,.28,1.,33,10); prev(save(I,'pine',(800,800),80),'pine',600)
if on('rock'):
    I=Ink(1800,620,6); rock(I,320,540,500,360,3); rock(I,900,540,420,250,8,.9); rock(I,1470,545,460,440,15,1.05); prev(save(I,'rock',(1200,413),80),'rock',1000)
if on('splat'):
    S=512; I=Ink(S*2,S*2,9); r=np.random.default_rng(12)
    for k in range(4):
        cx,cy=(k%2+.5)*S,(k//2+.5)*S; n=fbm(S*2,S*2,90,5,50+k,.6); yy,xx=np.mgrid[:S*2,:S*2]; rr=np.hypot(xx-cx,yy-cy); th=np.arctan2(yy-cy,xx-cx); sp=sum(r.uniform(.3,1)*np.exp(-((np.angle(np.exp(1j*(th-a))))/r.uniform(.05,.16))**2) for a in r.uniform(-np.pi,np.pi,14)); R0=70+120*(n-.35)+sp*r.uniform(30,70); I.K=np.maximum(I.K,np.clip((R0-rr)/5,0,1)*(.86+.3*(n-.5)))
        for _ in range(90):
            a=r.uniform(0,6.283); d=80+150*r.random()**1.3; q=r.uniform(1.5,11)*(1.3-d/240); p=(cx+np.cos(a)*d,cy+np.sin(a)*d); I.stroke([p,(p[0]+np.cos(a)*q*r.uniform(.6,3.4),p[1]+np.sin(a)*q*r.uniform(.6,3.4))],max(2,q*1.5),.95,.05,(.35,.6),step=2,hair=8)
    I.A=np.clip(I.K*1.25,0,1); I.K=np.where(I.A>0,np.clip(I.K/np.maximum(I.A,1e-3),0,1)*.94,0); prev(save(I,'splat',None,76),'splat',600)
if on('sweep'):
    I=Ink(2048,1024,10); r=np.random.default_rng(3)
    for k,(w,dry,cv) in enumerate([(190,.55,-30),(150,.95,26),(210,.80,10)]): y=170+340*k; I.stroke([(40,y+cv),(520,y-cv*.4),(1100,y-cv),(1600,y),(2010,y+cv*1.3)],[w*.75,w,w*.9,w*.7,w*.45],.98,dry,(.02,.10),step=7,hair=int(w*.62))
    I.A=np.clip(I.K*1.3,0,1); I.K=np.where(I.A>0,np.clip(I.K/np.maximum(I.A,1e-3),0,1)*.95,0); prev(save(I,'sweep',(1024,512),78),'sweep',900)
FT=lambda s: ImageFont.truetype('/home/claude/wx/src/YujiBoku-Regular.ttf',s)
def glyph(t,s): im=Image.new('L',(s*len(t[0])+20,int(s*1.02)*len(t)+20),0); d=ImageDraw.Draw(im); [d.text((10,10+int(s*1.02)*i-int(s*.12)),c,font=FT(s),fill=255) for i,c in enumerate(t)]; return np.asarray(im,np.float32)/255
def put(I,g,x,y,ink=.95,red=0): h,w=g.shape; y0,x0=int(y-h/2),int(x-w/2); k=I.K[y0:y0+h,x0:x0+w]; gg=g*(.8+.4*I.grain[y0:y0+h,x0:x0+w]); I.K[y0:y0+h,x0:x0+w]=1-(1-k)*(1-np.clip(gg,0,1)*ink)
def log(I,a,b,w,ink=.9): 
    a,b=np.array(a,float),np.array(b,float); d=(b-a)/np.linalg.norm(b-a); n=np.array([-d[1],d[0]]); m=I.poly([a+n*w/2,b+n*w/2,b-n*w/2,a-n*w/2]); I.K*=1-m; I.A=np.maximum(I.A,m); I.wash(I.poly([a+n*w*.05,b+n*w*.05,b-n*w/2,a-n*w/2])*m,.55*ink,.2,1.6); [I.stroke([a+n*w*.5*s+I.r.normal(0,1,2),(a+b)/2+n*w*.5*s+I.r.normal(0,1.5,2),b+n*w*.5*s+I.r.normal(0,1,2)],[2.5,4.5 if s<0 else 3,2],ink*I.r.uniform(.75,1),.35,(.04,.1)) for s in (-1,1)]; [I.stroke([a+(b-a)*t+n*w*o,a+(b-a)*(t+.16)+n*w*o],2,.5*ink,.6) for t,o in zip(I.r.uniform(.05,.8,4),I.r.uniform(-.3,.3,4))]
def cloth_(I,x,y,w,h,t=None,red=.9,seed=0,wind=1):
    r=np.random.default_rng(seed); n=26; u=np.linspace(0,1,n); wy=np.sin(u*5.2+seed)*h*.035*wind*u; top=np.c_[x+u*w*wind,y+wy]; bot=np.c_[x+u*w*wind*(1+r.normal(0,.02,n)),y+h+np.sin(u*5.2+seed+.5)*h*.05*u+r.normal(0,h*.015,n)]; m=I.poly(np.vstack([top,bot[::-1]])); I.K*=1-m; I.A=np.maximum(I.A,m); sh=np.clip(.5+.5*np.sin((np.arange(I.w)[None]-x)/max(1,w)*16+seed),0,1); I.C=I.C*(1-m[...,None])+m[...,None]*(np.array([1,1,1])*(1-red)+np.array([.66,.16,.10])*red)*(1-.28*sh[...,None]*np.ones((I.h,1,1))); 
    I.stroke(top,[3,5,3],.85,.3); I.stroke(bot,[2,4,2],.7,.6); I.stroke([top[-1],(top[-1]+bot[-1])/2+[3,0],bot[-1]],3,.7,.5)
    if t: put(I,glyph(t,int(min(h/len(t)*.88,w*.8))),x+w*wind*.5,y+h*.5+np.sin(2.6+seed)*h*.02)
if on('fort'):
    I=Ink(2400,1300,21); r=I.r; by=1120
    for x in np.arange(30,2380,46):   # 木柵欄
        if 930<x<1470: continue
        h=r.uniform(300,350)*(1+.10*np.sin(x*.004)); log(I,(x,by+8),(x+r.normal(0,6),by-h),40,.8); I.stroke([(x-19,by-h+4),(x+1,by-h-44),(x+20,by-h+4)],[4,6,4],.9,.3)
    for y in (by-90,by-230): log(I,(20,y),(925,y-8),22,.9); log(I,(1475,y-6),(2385,y),22,.9)
    for sx in (-1,1):   # 兩座望樓
        X=1200+sx*330
        for dx in (-85,85): log(I,(X+dx*1.12,by+10),(X+dx,by-700),34,1.)
        log(I,(X-90,by-60),(X+88,by-380),16,.9); log(I,(X+90,by-60),(X-88,by-380),16,.9); log(I,(X-88,by-380),(X+86,by-620),14,.8)
        log(I,(X-130,by-640),(X+130,by-640),30,1.); [log(I,(X+dx,by-640),(X+dx,by-730),12,.9) for dx in (-120,-60,0,60,120)]; log(I,(X-130,by-730),(X+130,by-730),14,.9); [log(I,(X+dx,by-700),(X+dx,by-880),18,1.) for dx in (-96,96)]
        P=[(X-190,by-850),(X-60,by-985),(X,by-1040),(X+60,by-985),(X+190,by-850)]; m=I.poly(P); I.K*=1-m; I.A=np.maximum(I.A,m); I.wash(m,.5,.3,3)
        for _ in range(120): t=r.random(); x=X+r.uniform(-165,165); y=by-850-max(0,(1-abs(x-X)/190))*r.uniform(0,170); I.stroke([(x,y),(x+(x-X)*.12,y+r.uniform(26,60))],r.uniform(4,10),r.uniform(.5,1),r.uniform(.4,.9),(.05,.5))
        I.stroke([(X-196,by-846),(X-60,by-985),(X,by-1046),(X+60,by-985),(X+196,by-846)],[7,11,13,11,7],1.,.3,(.05,.05)); I.stroke([(X-196,by-846),(X,by-838),(X+196,by-846)],[6,8,6],.95,.5)
    for dx in (-225,225): log(I,(1200+dx,by+10),(1200+dx*.98,by-520),46,1.05)
    log(I,(920,by-500),(1480,by-506),44,1.05); log(I,(945,by-400),(1455,by-404),30,1.); [log(I,(x,by-500),(x,by-404),14,.9) for x in np.arange(980,1440,58)]
    m=I.poly([(1010,by-610),(1390,by-616),(1392,by-512),(1008,by-508)]); I.K*=1-m; I.A=np.maximum(I.A,m); I.wash(m,.78,.3,2); g=glyph(['黑風寨'],92); gy,gx=g.shape; y0,x0=by-562-gy//2,1200-gx//2; I.K[y0:y0+gy,x0:x0+gx]*=1-g*.96; [log(I,a,b,13,1.) for a,b in (((1000,by-614),(1400,by-620)),((1000,by-506),(1400,by-510)),((1004,by-618),(1004,by-500)),((1396,by-622),(1396,by-502)))]
    for (x,t,sd) in ((640,['黑','風'],1),(1735,['黑','風'],2),(300,None,3),(2090,None,4)): log(I,(x,by),(x+4,by-820),13,1.); cloth_(I,x+6,by-815,170 if t else 120,300 if t else 380,t,.92,sd)
    I.A=np.maximum(I.A,np.clip(I.K*1.4,0,1)); yy=np.arange(1300)[:,None]; n=fbm(1300,2400,260,4,3); I.A*=np.clip((by+40-yy+(n-.5)*120)/150,0,1); prev(save(I,'fort',(1600,867),80),'fort',1400)
if on('crowd'):
    I=Ink(3072,640,31); r=I.r
    for row,(by,s,ink) in enumerate([(470,250,.55),(540,300,.95)]):
        for i in range(18):
            x=90+i*168+r.normal(0,22)+row*80; h=s*r.uniform(.88,1.1); hd=h*.085; y0=by-h; lean=r.normal(0,.06); top=np.array([x+lean*h,y0+hd]); wd=h*r.uniform(.15,.21); m=I.poly([(top[0]-wd*.55,y0+hd*2.3),(top[0]+wd*.55,y0+hd*2.3),(x+wd*1.1,by-h*.38),(x+wd*.9,by+20),(x-wd*.9,by+20),(x-wd*1.1,by-h*.38)]); m=cv2.GaussianBlur(m,(0,0),2.5); I.K*=1-m*.9; I.A=np.maximum(I.A,m); I.wash(m*(.55+.9*fbm(640,3072,26,3,i+row*40)),1.05*ink,.3,2)
            cv=np.zeros((640,3072),np.uint8); cv2.ellipse(cv,(int(top[0]),int(y0+hd)),(int(hd*.78),int(hd)),0,0,360,255,-1,cv2.LINE_AA); q=cv.astype(np.float32)/255; I.K=np.maximum(I.K*(1-q),q*.85*ink); I.A=np.maximum(I.A,q)
            k=r.integers(0,4)
            if k==0: I.stroke([(top[0]-hd*2.1,y0+hd*.9),(top[0],y0-hd*.9),(top[0]+hd*2.1,y0+hd*.9)],[hd*.35,hd*.9,hd*.35],ink,.3,(.1,.1))
            elif k==1: [I.stroke([(top[0]+j,y0+2),(top[0]+j+r.normal(0,hd),y0-hd*r.uniform(.4,1.1))],4,ink,.3) for j in np.linspace(-hd*.6,hd*.6,7)]
            else: I.stroke([(top[0]-hd*.8,y0+hd*.55),(top[0]+hd*.8,y0+hd*.5),(top[0]+hd*2.0,y0+hd*1.4)],[hd*.5,hd*.45,hd*.15],ink,.3)
            sg=1 if r.random()<.6 else -1; sh=np.array([top[0]+sg*wd*.5,y0+hd*2.7]); a=np.radians(r.uniform(-75,-10) if row else r.uniform(-85,-40)); el=sh+np.array([sg*np.cos(a),np.sin(a)])*h*.15; ha=el+np.array([sg*np.cos(a-.5*1),np.sin(a-.5)])*h*.14; I.stroke([sh,el,ha],[h*.062,h*.05,h*.034],ink,.25,(.02,.1)); b=np.radians(r.uniform(-105,-45)); u=np.array([sg*np.cos(b),np.sin(b)])
            if r.random()<.72: L=h*.40; n=np.array([-u[1],u[0]])*sg; B=[ha-u*h*.05,ha+u*L*.5+n*L*.05,ha+u*L-n*L*.03]; bm=I.poly([ha+n*3,ha+u*L*.55+n*L*.09,ha+u*L-n*L*.03,ha+u*L*.5-n*3]); I.K*=1-bm; I.A=np.maximum(I.A,bm); I.stroke(B,[5,4,2],ink,.2); I.stroke([ha+n*3,ha+u*L*.55+n*L*.09,ha+u*L-n*L*.03],[3,4,2],ink,.3)
            else: I.stroke([ha-u*h*.35,ha+u*h*.55],5.5,ink,.2,(.02,.02)); I.stroke([ha+u*h*.53,ha+u*h*.60,ha+u*h*.69],[3,h*.030,2],ink,.1,(.1,.4))
            [I.stroke([(x+r.uniform(-1,1)*wd,by-h*r.uniform(.2,.5)),(x+r.uniform(-1,1)*wd,by+10)],r.uniform(5,13),ink*.9,.8) for _ in range(5)]
    yy=np.arange(640)[:,None]; n=fbm(640,3072,150,4,3); I.A=np.maximum(I.A,np.clip(I.K*1.5,0,1)); I.A*=np.clip((560-yy+(n-.5)*90)/130,0,1); prev(save(I,'crowd',(2048,427),78),'crowd',1700)
def ground_(S):
    I=Ink(S,S,41); r=I.r; c=S/2; yy,xx=np.mgrid[:S,:S]; rr=np.hypot(xx-c,yy-c)/(S/2); n=fbm(S,S,420,5,8); n2=fbm(S,S,90,4,9); I.wash(np.clip((n-.50)*3.4,0,1)*np.clip(.25+rr*1.3,0,1),.34,.5,7); I.wash((n2>.60)*np.clip((n-.42)*4,0,1)*np.clip(.2+rr,0,1),.28,.7,3)
    for _ in range(1500):
        a=r.uniform(0,6.283); q=r.random()**.62; x,y=c+np.cos(a)*q*c*1.35,c+np.sin(a)*q*c*1.35
        if not(0<x<S and 0<y<S) or n[int(y),int(x)]<r.uniform(.28,.62): continue
        L=r.uniform(26,150)*(.55+q); t=a+np.pi/2+r.normal(0,.35); d=np.array([np.cos(t),np.sin(t)]); I.stroke([(x,y),(x+d[0]*L*.5+r.normal(0,5),y+d[1]*L*.5+r.normal(0,5)),(x+d[0]*L,y+d[1]*L)],r.uniform(3,17),r.uniform(.18,.75),r.uniform(.6,1),(.1,.5),step=8)
    for _ in range(260):
        a=r.uniform(0,6.283); q=r.uniform(.08,1)**.7; x,y=c+np.cos(a)*q*c*1.3,c+np.sin(a)*q*c*1.3; s=r.uniform(5,17); I.stroke([(x-s,y),(x-s*.3,y-s*.6),(x+s*.6,y-s*.35),(x+s,y+s*.3),(x,y+s*.55),(x-s,y)],2.6,r.uniform(.4,.85),.3,(.1,.2),step=3,hair=4); I.dots(x+s*.4,y+s*.35,3,s*.3,3.,.7)
    return I
if on('ground'):
    I=ground_(2048); I.A[:]=1; im=Image.fromarray(((1-I.K)*255).astype('u1')); im.resize((1536,1536),Image.LANCZOS).save(O+'ground.webp',quality=70,method=6); print('ground',os.path.getsize(O+'ground.webp')//1024,'KB'); im.resize((800,800)).save('/home/claude/wx/r/ink_ground.jpg')
if on('print'):   # 一個掌印大的坑：掌印裡是濃墨，邊上往外裂
    S=1536; I=Ink(S,S,51); r=I.r; p=Image.open('/home/claude/wx/web/assets/ui/palm_ink.webp').convert('RGBA'); a=np.asarray(p,np.float32)/255; m=a[...,3] if a[...,3].min()<.5 else 1-a[...,:3].mean(-1); ys,xs=np.where(m>.5); q=Image.fromarray((m[ys.min():ys.max(),xs.min():xs.max()]*255).astype('u1')); h=int(S*.50); q=q.resize((int(h*q.width/q.height),h),Image.LANCZOS); M=np.zeros((S,S),np.float32); g=np.asarray(q,np.float32)/255; y0,x0=(S-h)//2,(S-q.width)//2; M[y0:y0+h,x0:x0+q.width]=g; LN=np.clip(M,0,1); B_=nd.binary_closing(M>.22,iterations=9); B_=nd.binary_fill_holes(np.pad(B_,1))[1:-1,1:-1]; B_=nd.binary_opening(B_,iterations=4); M=np.clip((cv2.GaussianBlur(B_.astype(np.float32),(0,0),3)-.5)*3+.5,0,1); d=nd.distance_transform_edt(M>.5); do=nd.distance_transform_edt(M<=.5); n=fbm(S,S,130,5,5)
    I.K=M*np.clip(1.0-d/190*.42+(n-.5)*.75,.34,1)*(1-.62*np.clip(cv2.GaussianBlur(LN,(0,0),1.2)*1.3,0,1)*(d>9)); I.K=np.maximum(I.K,np.clip(1-do/26,0,1)*np.clip(n*1.5-.25,0,1)*.7)
    ct=np.argwhere(nd.binary_dilation(M>.5,iterations=2)&~(M>.5)); cc=np.array([S/2,S/2])
    def crack(p,a,w,L,dep=0):
        P=[p.copy()]; l=0
        while l<L: s=r.uniform(14,46); a+=r.normal(0,.34); p=p+np.array([np.cos(a),np.sin(a)])*s; l+=s; P.append(p.copy()); 
        P=np.array(P); k=len(P); ww=np.linspace(w,1.2,k)*r.uniform(.7,1.3,k); nrm=np.gradient(P,axis=0); nrm=np.c_[-nrm[:,1],nrm[:,0]]/(np.linalg.norm(nrm,axis=1,keepdims=True)+1e-6); I.K=np.maximum(I.K,I.poly(np.vstack([P+nrm*ww[:,None]*.5,(P-nrm*ww[:,None]*.5)[::-1]]))*.96); I.stroke(P+nrm*ww[:,None]*.9,[w*.9,w*.5,2],.4,.85)
        if dep<2:
            for j in range(2,k-1):
                if r.random()<.30: b=np.arctan2(*(P[j+1]-P[j-1])[::-1]); crack(P[j].copy(),b+r.choice([-1,1])*r.uniform(.4,1.1),ww[j]*.6,L*(1-j/k)*r.uniform(.3,.65),dep+1)
    for k in range(20): a_=k/20*6.283+r.normal(0,.08); u=np.array([np.cos(a_),np.sin(a_)]); v=(ct[:,::-1]-cc); q_=ct[np.argmax((v@u)-np.abs(v@np.array([-u[1],u[0]]))*2)][::-1].astype(float); crack(q_,a_,r.uniform(13,26),r.uniform(260,520))
    yy,xx=np.mgrid[:S,:S]; rr=np.hypot(xx-S/2,yy-S/2)/(S/2); I.A=np.clip(I.K*1.3,0,1)*np.clip((1.02-rr)/.12,0,1); I.K=np.where(I.A>0,np.clip(I.K/np.maximum(np.clip(I.K*1.3,0,1),1e-3),0,1)*.95,0); prev(save(I,'print',(1024,1024),80),'print',800)
