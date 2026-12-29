"""草書「一掌」：字形用 Liu Jian Mao Cao（OFL），中線自己描，算出每個點是第幾筆、寫到哪裡 → web/assets/ttl.png"""
import numpy as np; from PIL import Image,ImageDraw,ImageFont; from scipy.spatial import cKDTree; from scipy import ndimage as nd
from scipy.interpolate import splprep,splev
W,H=820,1240; D='/home/claude/fonts/cao/'; rng=np.random.default_rng(5)
def glyph(f,ch,size): F=ImageFont.truetype(D+f,size*3); im=Image.new('L',(size*4,size*4),0); ImageDraw.Draw(im).text((0,0),ch,font=F,fill=255); return np.asarray(im.resize((size*4//3,size*4//3),Image.LANCZOS),float)/255
K=1.50; S=int(520*K)
yi=glyph('liu-jian-mao-cao_yi.ttf','一',int(S*1.02)); zh=glyph('liu-jian-mao-cao_zhang.ttf','掌',S)
A=np.zeros((H,W)); 
def put(g,x,y):
    ys,xs=np.nonzero(g>.02); g=g[ys.min():ys.max()+1,xs.min():xs.max()+1]; A[y:y+g.shape[0],x:x+g.shape[1]]=np.maximum(A[y:y+g.shape[0],x:x+g.shape[1]],g); return x-xs.min(),y-ys.min(),g.shape
ox1,oy1,s1=put(yi,int((W-390*K*1.02)/2)-10,60); ox2,oy2,s2=put(zh,int((W-310*K)/2)+20,350); print(s1,s2,ox1,oy1,ox2,oy2)
Z=lambda L:np.array(L,float)
# 描在 520 號字的圖上（字的原點：一 (20,0)、掌 (20,500)）
ST=[[Z([(108,268),(150,305),(200,322),(270,290),(350,262),(415,262),(462,290),(478,308)]),46,'yi'],
 [Z([(286,514),(306,522),(312,560),(311,610),(308,655)]),20,'zh'],
 [Z([(190,594),(208,624),(232,632),(268,612),(302,598)]),20,'zh'],
 [Z([(326,576),(362,558),(400,556),(412,570),(396,598),(362,630),(330,648)]),16,'zh'],
 [Z([(138,680),(152,716),(172,724),(226,696),(300,664),(370,652),(424,668),(426,688),(400,704),(374,716)]),20,'zh'],
 [Z([(244,724),(264,746),(300,722),(346,698),(372,704),(392,714),(352,736),(312,764),(284,792),(272,812)]),16,'zh'],
 [Z([(374,848),(344,848),(300,860),(240,888),(196,920),(172,950)]),15,'zh'],
 [Z([(370,862),(340,884),(310,908),(296,926),(308,948),(350,946),(400,938),(416,948),(396,974),(354,1010)]),16,'zh'],
 [Z([(292,798),(314,806),(328,834),(338,880),(340,930),(338,980),(326,1016),(304,1044),(280,1046),(240,1034),(198,1007)]),21,'zh']]
pts=[];ids=[];us=[];nrm=[];wd=[]
for i,(P,w,g) in enumerate(ST):
    P=(P-[20,0])*K*1.02+[ox1,oy1] if g=='yi' else (P-[20,500])*K+[ox2,oy2]
    tck,_=splprep(P.T,s=0,k=min(3,len(P)-1)); t=np.linspace(0,1,1500); q=np.array(splev(t,tck)).T; d=np.gradient(q,axis=0); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; L/=L[-1]; n=np.c_[-d[:,1],d[:,0]]; n/=np.linalg.norm(n,axis=1,keepdims=True); pts.append(q); ids.append(np.full(len(q),i)); us.append(L); nrm.append(n); wd.append(np.full(len(q),w*K))
# 最後那一勾：再往左上甩出去，字形裡沒有，自己補
P=np.concatenate(pts); I=np.concatenate(ids); Uu=np.concatenate(us); N=np.concatenate(nrm); WW=np.concatenate(wd)
end=pts[8][-1]; b0=pts[8][int(1500*.90)]; tl=np.array([b0,(b0+end)/2+[0,2],end+[-4,-3],end+[-52,-36],end+[-112,-88],end+[-172,-160]]); tck,_=splprep(tl.T,s=0,k=3); q=np.array(splev(np.linspace(0,1,600),tck)).T; yy,xx=np.mgrid[0:H,0:W]; TT=cKDTree(q); m=(xx<b0[0]+8)&(yy<b0[1]+40)&(yy>end[1]-220)&(xx>end[0]-230); pp=np.c_[xx[m],yy[m]].astype(float); d,j=TT.query(pp); u=j/599; hw=(7+9*np.clip(u/.3,0,1)*(u<.3)+9*(u>=.3))*(1-np.clip((u-.3)/.7,0,1))**.8+.8; tail=np.zeros((H,W)); tail[m]=np.clip(hw-d+.5,0,1); A2=np.maximum(A,tail)
ys,xs=np.nonzero(A2>.01); X=np.c_[xs,ys].astype(float); best=np.full(len(X),1e9); bi=np.zeros(len(X),int); bu=np.zeros(len(X)); bv=np.zeros(len(X))
for i in range(len(ST)):
    T=cKDTree(pts[i]); d,j=T.query(X); r=d/(ST[i][1]*K); s=np.where(r<1.05,r*.55,r)+i*.02; k=s<best; best[k]=s[k]; bi[k]=i; bu[k]=us[i][j[k]]; bv[k]=((X[k]-pts[i][j[k]])*nrm[i][j[k]]).sum(1)/(ST[i][1]*K)
tj=tail[ys,xs]>.01; dT,jT=TT.query(X[tj]); near=(jT/599>.30)|(A[ys,xs][tj]<.05); a_=np.where(tj)[0][near]; bi[a_]=9; bu[a_]=jT[near]/599; bv[a_]=dT[near]/16
# 飛白：順著筆勢的乾絲，越快越乾
def streak(v,u,seed,fr=15.):
    r=np.random.default_rng(seed); n=r.random((64,256)); n=nd.gaussian_filter(n,(0.,9),mode='wrap'); n=(n-n.min())/(n.max()-n.min()); a=(v*fr/2+32)%64; b=(u*180)%256; return nd.map_coordinates(n,[a,b],order=1,mode='wrap')
dry=np.array([.52,.10,.10,.30,.36,.36,.70,.50,.42,1.0]); al=A2[ys,xs].copy()
for i in range(10):
    k=bi==i; u=bu[k]; s=streak(bv[k],u,40+i); on=dry[i]*(np.clip((u-.35)/.65,0,1)**1.2 if i not in(8,) else np.exp(-((u-.55)/.16)**2)*.9+np.clip((u-.86)/.14,0,1)*1.4); al[k]*=1-np.clip((on-s*.95+.04)*9,0,1)*(on>.02)
g=nd.gaussian_filter(rng.random((H,W)),1.1); g=(g-g.min())/(g.max()-g.min()); al*=.93+.07*g[ys,xs]
O=np.zeros((H,W,3),'u1'); O[ys,xs,0]=np.clip(al*255,0,255); O[ys,xs,1]=bi*24; O[ys,xs,2]=np.clip(bu*255,0,255); Image.fromarray(O).save('web/assets/ttl.png',optimize=True)
v=Image.fromarray(O[...,0]); c=np.zeros((H,W,3),'u1'); pal=[(255,255,255),(255,80,80),(80,255,80),(90,140,255),(255,255,80),(255,90,255),(90,255,255),(255,170,60),(200,160,255),(255,60,160)]
for i in range(10): k=bi==i; c[ys[k],xs[k]]=(np.array(pal[i])*(.35+.65*bu[k])[:,None]).astype('u1')
o=Image.new('RGB',(W*2,H)); o.paste(v.convert('RGB'),(0,0)); o.paste(Image.fromarray(c),(W,0)); o.save('r/ttl.jpg'); import os; print(os.path.getsize('web/assets/ttl.png'))
