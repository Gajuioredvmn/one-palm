"""毛筆引擎：每一筆由幾十根筆毛畫出來，會飛白、會暈開。K＝墨的濃度 0..1，A＝蓋住後面的程度，C＝顏色（赭石、花青）"""
import numpy as np, cv2
from scipy import ndimage as nd
def fbm(h,w,s,o=5,seed=0,p=.5):
    r=np.random.default_rng(seed); z=np.zeros((h,w),np.float32); a=1.;t=0
    for i in range(o):
        gh,gw=max(2,int(h/s*2**i)+3),max(2,int(w/s*2**i)+3); g=r.random((gh,gw)).astype(np.float32); z+=a*cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC); t+=a; a*=p
    return z/t
def spl(P,n=None,step=6):
    P=np.asarray(P,float)
    if len(P)<3: 
        L=np.linalg.norm(P[-1]-P[0]); n=n or max(3,int(L/step)); t=np.linspace(0,1,n)[:,None]; return P[0]*(1-t)+P[-1]*t
    Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); out=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]; m=max(2,int(np.linalg.norm(c-b)/step)); t=np.linspace(0,1,m,endpoint=False)[:,None]; out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t**2+(-a+3*b-3*c+d)*t**3))
    return np.vstack(out+[Q[-2:-1]])
class Ink:
    def __init__(s,w,h,seed=1): s.w,s.h=w,h; s.K=np.zeros((h,w),np.float32); s.A=np.zeros((h,w),np.float32); s.C=np.ones((h,w,3),np.float32); s.r=np.random.default_rng(seed); s.seed=seed; s.grain=fbm(h,w,7,2,seed+9)*.6+fbm(h,w,2.2,1,seed+5)*.4
    def stroke(s,P,w,ink=.8,dry=.3,taper=(.15,.35),step=5,clip=None,hair=None):
        """P 路徑、w 筆寬、ink 墨色、dry 飛白 0..1、taper 起筆收筆"""
        P=spl(P,step=step); n=len(P)
        if n<2: return
        t=np.linspace(0,1,n); ww=np.full(n,float(w)) if np.isscalar(w) else np.interp(t,np.linspace(0,1,len(w)),w); tp=np.minimum(np.clip(t/max(taper[0],1e-3),0,1)**.7,np.clip((1-t)/max(taper[1],1e-3),0,1)**.8); ww=ww*(.12+.88*tp); d=np.gradient(P,axis=0); l=np.linalg.norm(d,axis=1,keepdims=True)+1e-6; N=np.c_[-d[:,1],d[:,0]]/l
        m=ww.max()+4; x0,y0=np.floor(P.min(0)-m).astype(int); x1,y1=np.ceil(P.max(0)+m).astype(int); x0,y0=max(0,x0),max(0,y0); x1,y1=min(s.w,x1),min(s.h,y1)
        if x1-x0<2 or y1-y0<2: return
        B=np.zeros((y1-y0,x1-x0),np.uint8); nb=hair or int(np.clip(w if np.isscalar(w) else max(w),3,46)); off=np.linspace(-.5,.5,nb)+s.r.normal(0,.25/nb,nb); load=np.clip(s.r.normal(1,.25*dry+.05,nb),.2,1.3); ph=s.r.random(nb)*100; th=max(1,int(round(ww.max()/nb*1.5)))
        for i in range(nb):
            Q=P+N*(off[i]*ww)[:,None]; v=load[i]*(1-dry*.55*t); nz=np.sin(t*n*.21+ph[i])*.5+np.sin(t*n*.083+ph[i]*1.7)*.5; v=v-np.clip(dry*1.5*(t*.8+.25)+nz*.55*dry-.45,0,1); v=np.clip(v*ink,0,1)
            q=((Q-[x0,y0])*16).astype(np.int32)
            for k in range(0,n-1):
                c=(v[k]+v[k+1])*.5
                if c>.03: cv2.line(B,tuple(q[k]),tuple(q[k+1]),int(c*255),th,cv2.LINE_AA,4)
        b=B.astype(np.float32)/255; b=cv2.GaussianBlur(b,(0,0),.7); g=s.grain[y0:y1,x0:x1]; b=b*np.clip(1.25-dry*1.6*np.clip(g-.35,0,1)*2,.25,1.1)
        if clip is not None: b=b*clip[y0:y1,x0:x1]
        k=s.K[y0:y1,x0:x1]; s.K[y0:y1,x0:x1]=1-(1-k)*(1-np.clip(b,0,1)*.97)
    def wash(s,mask,ink,edge=.25,blur=6,clip=None):
        """淡墨暈染：邊緣會積一點水痕"""
        m=cv2.GaussianBlur(mask.astype(np.float32),(0,0),blur); e=np.clip(m-cv2.GaussianBlur(m,(0,0),blur*1.8),0,1)*edge*3; v=np.clip(m*ink*(.75+.5*s.grain)+e*ink,0,1)
        if clip is not None: v=v*clip
        s.K=1-(1-s.K)*(1-v)
    def poly(s,P): m=np.zeros((s.h,s.w),np.uint8); cv2.fillPoly(m,[(np.asarray(P)*16).astype(np.int32)],255,cv2.LINE_AA,4); return m.astype(np.float32)/255
    def dots(s,x,y,n,sp,r,ink=.9):
        for _ in range(n):
            a=s.r.normal(0,1,2)*sp; q=(x+a[0],y+a[1]); rr=r*s.r.uniform(.6,1.4); s.stroke([q,(q[0]+rr*.9,q[1]+rr*s.r.uniform(-.2,.5))],rr*1.5,ink*s.r.uniform(.6,1),.15,(.3,.4),step=2,hair=5)
    def out(s,path,sz=None,q=82,bg=None):
        rgb=(1-s.K)[...,None]*s.C; rgb=np.clip(rgb,0,1); a=np.clip(s.A,0,1); im=np.dstack([rgb,a]); im=cv2.resize(im,sz,interpolation=cv2.INTER_AREA) if sz else im; from PIL import Image; I=Image.fromarray((im*255+.5).astype('u1'),'RGBA'); I.save(path,quality=q,method=6,alpha_quality=80); return I
