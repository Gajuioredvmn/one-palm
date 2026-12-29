"""自己擺的動作：站著的樣子（重心在一腳、手自然垂下、呼吸）"""
import numpy as np, moset
from moset import *
def stand(name,T=5.2,seed=1,lean=2.0,chest=4.0,headp=2.0,yaw=7,w=1,fL=(.112,.055,16),fR=(-.108,-.050,-22),hip=-.024,arm=.262,slouch=0.,hz=.075):
    n=int(T*FPS); t=np.arange(n)/n*2*np.pi; r=np.random.RandomState(seed); s=lambda k,p:np.sin(k*t+p); A=np.zeros((n,54)); br=s(2,0)   # 一圈兩次呼吸，全部整數倍才接得起來
    A[:,0]=hip+.0065*s(1,.4)+.002*s(3,1.); A[:,1]=.966-slouch*.02+.0016*br+.0015*s(1,2); A[:,2]=.004*s(1,1.7)
    A[:,3]=yaw*.35+.9*s(1,.9); A[:,4]=lean+.35*s(1,2.2); A[:,5]=-1.8+.5*s(1,.4)
    A[:,6]=-yaw*.25+.7*s(1,2.); A[:,7]=chest+slouch*8+.9*br; A[:,8]=1.6+.35*s(1,.2)
    A[:,9]=1.8*s(1,2.6)+.9*s(2,1.1); A[:,10]=headp-slouch*2+.6*s(1,.7)-.35*br; A[:,11]=.9*s(1,1.5)-.6
    A[:,12]=-3+1.1*br; A[:,13]=1.5; A[:,14]=-3+1.1*br; A[:,15]=2.
    for o,sg,ph in((16,1,0.),(28,-1,.8)):
        A[:,o]=sg*(arm+.003*s(1,ph)); A[:,o+1]=-.452-.0022*br; A[:,o+2]=hz+(.012 if sg>0 else -.004)+.006*s(1,ph+1.2)
        f=np.array([sg*.02,-.965,.26]); nn=np.array([-sg*.90,-.10,-.42]); f/=np.linalg.norm(f); nn-=nn@f*f; nn/=np.linalg.norm(nn); A[:,o+3:o+6]=f; A[:,o+6:o+9]=nn; A[:,o+9:o+12]=[sg*.42,-.05,-.90]
    for o,(x,z,y) in((40,fL),(47,fR)): A[:,o]=x; A[:,o+2]=z; A[:,o+3]=y; A[:,o+6]=0
    pack(name,A,fps=FPS,loop=1); print('擺',name,n)
def all_():
    stand('b_idle'); stand('b_idle2',seed=2,chest=6,headp=5,yaw=-6,hip=.022,fL=(.115,-.045,20),fR=(-.106,.055,-15),slouch=.3)
