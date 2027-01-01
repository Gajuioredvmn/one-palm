"""舊紙：python3 paper.py → web/assets/ui/paper.webp"""
import numpy as np,cv2; from scipy import ndimage as nd; from PIL import Image
W,H=768,1080; R=np.random.default_rng(12); G=nd.gaussian_filter
def N(s,seed,asp=1): n=G(np.random.default_rng(seed).normal(size=(H,W)),(s,s*asp),mode='reflect'); n-=n.mean(); return n/n.std()
def F(s,seed): return (N(s,seed)+.55*N(s/2,seed+1)+.32*N(s/4,seed+2)+.18*N(s/8,seed+3))/1.25
v=.655+.030*F(120,1)+.018*F(26,5)+.012*N(1.0,9)+.010*N(.9,10,7)
# 纖維
fb=np.zeros((H,W),'f4')
for i in range(1500):
    x,y=R.uniform(0,W),R.uniform(0,H); a=R.normal(0,.5)+(0 if R.random()<.7 else 1.5); l=R.uniform(14,90); c=R.normal(0,.012); p=[]
    for k in range(14): p.append((x,y)); x+=np.cos(a)*l/14; y+=np.sin(a)*l/14; a+=c*l/14+R.normal(0,.10)
    cv2.polylines(fb,[np.int32(np.array(p)*8)],False,float(R.normal(0,1)),1,cv2.LINE_AA,3)
v+=G(fb,.5)*.022
yy,xx=np.mgrid[0:H,0:W]; col=np.array([[.83,.70,.47]])*0+0
# 水漬：邊緣不規則、外圈一道深邊
st=np.zeros((H,W)); 
for cx,cy,r,s,k in((90,980,250,31,1.),(690,760,170,37,.8),(640,60,210,41,.7),(330,1060,130,47,.6)):
    d=np.hypot(xx-cx,(yy-cy)*1.05)/r+.17*F(46,s)+.05*F(12,s+7); ins=1-np.clip((d-.93)/.07,0,1); edge=np.exp(-((d-.95)/.030)**2)*(.65+.35*N(9,s+3)); st+=k*(.42*ins+.75*np.clip(edge,0,2))
# 邊緣發黃、磨損
e=np.minimum.reduce([xx,W-1-xx,yy,H-1-yy]).astype(float); br=np.exp(-e/(46+16*F(40,61)))+.55*np.exp(-e/12.)
# 摺痕：一橫一直，兩側明暗不同
def fold(t,w,s): return -.055*np.exp(-np.abs(t)/2.0)+.030*np.exp(-((t-6)/7.)**2)-.022*np.exp(-((t+7)/9.)**2)
fx=(xx-W*.50-5*F(150,71)*.6); fy=(yy-H*.485-5*F(150,75)*.6); v+=fold(fy,1,0)*(.8+.3*N(20,77))+fold(fx,1,0)*.7*(.8+.3*N(20,79))
wr=F(34,83); v+=.020*np.clip(np.gradient(G(wr,2),axis=1)*9,-1,1)
rust=np.clip(F(7,91)-2.35,0,1)*1.3
t=np.clip(v,0,1)[...,None]; base=np.array([1.24,1.045,.715])*t; brown=np.array([.50,.335,.165]); k=np.clip(st*.42+br*.52+rust*.8,0,.88)[...,None]; o=base*(1-k)+brown*(t/.655)*k
Image.fromarray((np.clip(o,0,1)*255).astype('u1')).resize((512,720),Image.LANCZOS).save('web/assets/ui/paper.webp',quality=80,method=6)
