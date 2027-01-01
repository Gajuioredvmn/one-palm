"""村子的材質（可無縫接）：python3 vmat.py → web/assets/v_straw|v_mud|v_wood|v_sack.webp   RGB＝顏色、A＝高低"""
import numpy as np,cv2; from scipy import ndimage as nd; from PIL import Image
S=1024; G=lambda a,s:nd.gaussian_filter(a,s,mode='wrap')
def N(s,seed): n=G(np.random.default_rng(seed).normal(size=(S,S)),s); return (n-n.mean())/n.std()
def F(s,seed): return (N(s,seed)+.55*N((np.array(s)/2),seed+1)+.32*N(np.array(s)/4,seed+2)+.18*N(np.array(s)/8,seed+3))/1.25
def save(n,c,h,q=70): h=(h-np.percentile(h,.5))/(np.percentile(h,99.5)-np.percentile(h,.5)); Image.fromarray((np.clip(np.dstack([c,.42+.58*np.clip(h,0,1)]),0,1)*255+.5).astype('u1')).save(f'web/assets/{n}.webp',quality=q,method=6,alpha_quality=40)
srgb=lambda a:np.clip(a,0,1)**(1/2.2)
def straw():
    R=np.random.default_rng(3); C=np.zeros((S,S,3),'f4')+[.030,.022,.010]; Hh=np.zeros((S,S),'f4'); pal=np.array([[.36,.265,.115],[.46,.35,.16],[.29,.215,.10],[.235,.185,.105],[.52,.41,.21],[.20,.155,.085],[.33,.275,.15]])
    n=5200
    for i in range(n):
        d=i/n; x,y=R.uniform(0,S),R.uniform(0,S); L=R.uniform(170,520); w=R.uniform(3.2,7.2)*(1-.15*d); a=R.normal(0,.055+.05*(R.random()<.12)); b=R.normal(0,.00025); c=pal[R.integers(len(pal))]*R.uniform(.72,1.22)*(.42+.66*d); m=18; t=np.linspace(0,1,m); px=x+np.sin(a)*L*t+b*(L*t)**2; py=y+L*t; h0=.25+.75*d
        lv=[(1.0,.42,-.16),(.66,.86,.02),(.30,1.22,.10)]
        for ox in(-S,0,S):
            for oy in(-S,0):
                if px.max()+ox<-9 or px.min()+ox>S+9 or py.max()+oy<0 or py.min()+oy>S: continue
                pts=np.int32(np.c_[px+ox,py+oy]*8)
                for k,(q,br,dh) in enumerate(lv): off=np.array([-w*.10*k*8,0]).astype(int); cv2.polylines(C,[pts+off],False,(c*br).tolist(),max(1,int(round(w*q))),cv2.LINE_AA,3); cv2.polylines(Hh,[pts+off],False,float(h0+dh),max(1,int(round(w*q))),cv2.LINE_AA,3)
                if R.random()<.45: j=R.integers(3,m-3); cv2.line(C,tuple(pts[j]-[int(w*4),0]),tuple(pts[j]+[int(w*4),0]),(c*.45).tolist(),2,cv2.LINE_AA,3)   # 節
    ao=np.clip(1+(Hh-G(Hh,9))*1.1,.45,1.25); C=C*ao[...,None]; C*=(1+.13*F(90,5))[...,None]; gy=C.mean(-1,keepdims=True); k=np.clip(.30+.22*F(70,15),0,.6)[...,None]; C=C*(1-k)+gy*np.array([1.02,.98,.90])*k; save('v_straw',srgb(C),Hh+.05*N(1.2,8))
def mud():
    R=np.random.default_rng(7); h=.42*F(60,20)+.30*F(16,30)+.13*N(2.2,40)+.06*N(.9,41); sm=np.zeros((S,S)); base=np.array([.375,.300,.205]); C=base*(1+.10*F(110,50)+.05*F(22,55)+.035*N(1.1,58))[...,None]; warm=np.clip(.5+.32*F(80,60),0,1)[...,None]; C=C*(1-.22*warm)+C*np.array([1.10,.96,.78])*(.22*warm)
    # 抹泥的痕跡（橫向長弧）
    tr=np.zeros((S,S),'f4')
    for i in range(170):
        x,y=R.uniform(0,S,2); L=R.uniform(120,380); a=R.normal(0,.35); cr=R.normal(0,.0016); t=np.linspace(0,1,24); px=x+np.cos(a)*L*t; py=y+np.sin(a)*L*t+cr*(L*t)**2
        for ox in(-S,0,S):
            for oy in(-S,0,S): cv2.polylines(tr,[np.int32(np.c_[px+ox,py+oy]*8)],False,float(R.normal()),int(R.uniform(4,18)),cv2.LINE_AA,3)
    h+=G(tr,1.6)*.35; C*=(1+.045*G(tr,1.2))[...,None]
    # 拌在泥裡的碎稻草
    for i in range(1500):
        x,y=R.uniform(0,S,2); L=R.uniform(7,40)*(1 if i%4 else 1.5); a=R.uniform(0,np.pi); w=R.choice([1,1,1,2]); c=np.array([.47,.375,.235])*R.uniform(.72,1.15); e=np.array([np.cos(a),np.sin(a)])*L
        for ox in(-S,0,S):
            for oy in(-S,0,S):
                p,q=np.array([x+ox,y+oy]),np.array([x+ox,y+oy])+e
                if q.max()<0 or p.min()>S: continue
                cv2.line(C,tuple(np.int32((p+1.6)*8)),tuple(np.int32((q+1.6)*8)),(base*.52).tolist(),int(w),cv2.LINE_AA,3); cv2.line(C,tuple(np.int32(p*8)),tuple(np.int32(q*8)),c.tolist(),int(w),cv2.LINE_AA,3); cv2.line(h,tuple(np.int32(p*8)),tuple(np.int32(q*8)),float(.55),int(w),cv2.LINE_AA,3)
    # 乾裂
    pts=R.uniform(0,S,(46,2)); al=np.concatenate([pts+[ox,oy] for ox in(-S,0,S) for oy in(-S,0,S)]); from scipy.spatial import cKDTree; yy,xx=np.mgrid[0:S,0:S]; qx=xx+15*N(20,70)+5*N(5,71); qy=yy+15*N(20,72)+5*N(5,73); d,_=cKDTree(al).query(np.c_[qx.ravel(),qy.ravel()],2); cr=(d[:,1]-d[:,0]).reshape(S,S); ga=np.clip(.55+.75*F(100,80),0,1); ck=np.exp(-(cr/(1.7+1.6*ga))**2)*np.clip(ga*1.5-.62,0,1); h-=ck*2.2; C*=(1-.72*ck)[...,None]
    pit=np.clip(N(2.6,90)-2.0,0,1); h-=pit*1.6; C*=(1-.45*pit)[...,None]; save('v_mud',srgb(C*1.02),h)
def wood():
    R=np.random.default_rng(11); yy,xx=np.mgrid[0:S,0:S].astype(float); kn=[(R.uniform(0,S),R.uniform(0,S),R.uniform(11,24)) for _ in range(7)]; dx=np.zeros((S,S)); km=np.zeros((S,S)); ring=np.zeros((S,S))
    for x,y,r in kn:
        ux=(xx-x+S/2)%S-S/2; uy=(yy-y+S/2)%S-S/2; g=np.exp(-(ux/(r*2.4))**2-(uy/(r*4.6))**2); dx+=g*np.sign(ux)*r*1.7*(1-np.exp(-np.abs(ux)/r)); e=np.hypot(ux,uy*.62)/r; km=np.maximum(km,np.exp(-(e/.85)**4)); ring+=np.exp(-(e/1.5)**2)*np.cos(e*9)
    wv=26*G(np.random.default_rng(5).normal(size=(S,S)),(150,46))/G(np.random.default_rng(5).normal(size=(S,S)),(150,46)).std(); u=xx-dx+wv*.55
    def st(p,seed,ln):   # 沿著木紋的條紋：先做一張直的，再照 u 扭
        n=G(np.random.default_rng(seed).normal(size=(S,S)),(ln,p)); n=(n-n.mean())/n.std(); return nd.map_coordinates(n,[yy,u%S],order=1,mode='wrap')
    g1,g2,g3=st(20,1,260),st(5,2,150),st(1.3,3,60); late=np.clip(np.sin(g1*3.4+g2*.8),-1,1); v=.50+.17*late+.11*g2+.12*g3+.05*st(.8,21,22); c0,c1=np.array([.085,.058,.037]),np.array([.330,.245,.165]); k=np.clip(v,0,1)[...,None]; C=c0*(1-k)+c1*k; gr=np.clip(.34+.26*F(120,33),0,.8)[...,None]; C=C*(1-gr)+C.mean(-1,keepdims=True)*np.array([1.08,1.02,.95])*gr   # 日曬後發灰
    h=.35*late+.28*g2+.34*g3; ck=np.clip(st(1.0,9,120)-2.15,0,1)*1.6*np.clip(.5+.6*F(90,44),0,1); h-=ck*3.2; C*=(1-.86*np.clip(ck,0,1))[...,None]; C=C*(1-km[...,None]*.72)+np.array([.055,.033,.020])*km[...,None]*.72; C*=(1+.18*ring)[...,None]; h+=ring*.5-km*.4; save('v_wood',srgb(C),h)
def sack():
    yy,xx=np.mgrid[0:S,0:S].astype(float); T=64; jx=.9*N((40,3),3); jy=.9*N((3,40),4); a=(xx+jx*1.6)/S*T*2*np.pi; b=(yy+jy*1.6)/S*T*2*np.pi; ix=np.floor((xx+jx*1.6)/S*T*2).astype(int); iy=np.floor((yy+jy*1.6)/S*T*2).astype(int); ov=((ix+iy)%2==0); wp=np.abs(np.sin(a)); wf=np.abs(np.sin(b)); h=np.where(ov,wp**.6*(.70+.30*wf),wf**.6*(.70+.30*wp)); r1=np.random.default_rng(8).normal(size=(2*T+9,)); r2=np.random.default_rng(9).normal(size=(2*T+9,)); yv=np.where(ov,r1[ix%(2*T)],r2[iy%(2*T)]); c=np.array([.335,.255,.145]); C=c*(.34+.78*h)[...,None]*(1+.085*yv+.09*F(70,12)+.05*N(1.2,14))[...,None]; st=np.clip(F(60,40)-.95,0,1.2)[...,None]; C*=1-.34*st; save('v_sack',srgb(C),h+.10*yv+.06*N(1,15))
import sys; [globals()[n]() for n in(sys.argv[1:] or ['straw','mud','wood','sack'])]
o=Image.new('RGB',(2048,1024)); 
for i,n in enumerate(('straw','mud','wood','sack')):
    im=Image.open(f'web/assets/v_{n}.webp').convert('RGBA'); a=im.convert('RGB').crop((0,0,512,512)); h=im.split()[3].convert('RGB').crop((0,0,512,512)); o.paste(a,(i*512,0)); o.paste(h,(i*512,512))
o.save('r/vmat.jpg',quality=90)
