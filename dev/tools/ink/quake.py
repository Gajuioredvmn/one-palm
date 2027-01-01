"""最後一掌：掌印（真的手的形狀）＋四周翹起來的地塊。輸出 print.webp、quake.json"""
import sys,json,numpy as np,cv2; sys.path.insert(0,'/home/claude/wx/ink'); from brush import *; from PIL import Image; from shapely.geometry import Polygon,Point,MultiPolygon; from shapely.ops import unary_union; from scipy.spatial import Voronoi
src=open('/home/claude/wx/palmart.py').read().split('# ---- 秘笈')[0]; g={}; exec(src.replace("'r/","'/home/claude/wx/r/"),g); A,cre,shd,noise=g['A'],g['cre'],g['shd'],g['noise']; H,W=A.shape; nd_=g['nd']
xa=np.where(A[1000]>.5)[0]; xm,xw=(xa.min()+xa.max())/2,(xa.max()-xa.min())/2; m=((A>.5)&(np.arange(H)[:,None]<1010+62*np.sqrt(np.clip(1-((np.arange(W)[None]-xm)/xw)**2,0,1)))).astype('u1')
cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(cs,key=len)[:,0].astype(float); c=nd_.uniform_filter1d(c,15,axis=0,mode='wrap'); c=cv2.approxPolyDP(c.astype('f4')[:,None],2.4,True)[:,0].astype(float)
y0,y1=c[:,1].min(),c[:,1].max(); MH=13.2; s=MH/(y1-y0); CX=xm-18; CY=y0+(y1-y0)*.69      # 掌心＝原點
P=np.c_[(c[:,0]-CX)*s,-(c[:,1]-CY)*s]; hand=Polygon(P).buffer(.16).buffer(-.08); DC=(.9,2.4); print('手',len(P),P.min(0),P.max(0))
r=np.random.default_rng(7); pts=[]
def far(p,d): return all((p[0]-q[0])**2+(p[1]-q[1])**2>d*d for q in pts)
for _ in range(26000):
    a=r.uniform(0,6.283); q=12.6*np.sqrt(r.random()); p=(DC[0]+np.cos(a)*q,DC[1]+np.sin(a)*q); dh=hand.distance(Point(p)); 
    if dh<.18: continue
    
    if far(p,(.62+.17*min(dh,5))*r.uniform(.62,1.5)): pts.append(p)
ring=[(DC[0]+np.cos(a)*15,DC[1]+np.sin(a)*15) for a in np.linspace(0,6.283,40)[:-1]]; V=Voronoi(np.array(pts+[(0,0),(1,2),(-1,2),(0,4),(2,0),(-2,0),(0,-2),(3,1),(-2.5,5),(-.6,7),(1.2,7),(3,6),(5,2.5)]+ring)); disc=Point(*DC).buffer(12.0,48)
N=fbm(600,600,90,3,5)-.5,fbm(600,600,90,3,6)-.5
def warp(p): x,z=np.clip((p[0]+15)*19,0,598),np.clip((p[1]+13)*19,0,598); k=min(1,max(0,hand.distance(Point(p))*1.6))*min(1,max(0,(12-np.hypot(p[0]-DC[0],p[1]-DC[1]))*.8)); return p[0]+N[0][int(z),int(x)]*1.1*k,p[1]+N[1][int(z),int(x)]*1.1*k
cells=[]
for i in range(len(pts)):
    R=V.regions[V.point_region[i]]
    if -1 in R or not R: continue
    q=Polygon(V.vertices[R]).intersection(disc).difference(hand)
    for G_ in (q.geoms if isinstance(q,MultiPolygon) else [q]):
        if G_.is_empty or G_.area<.05 or G_.geom_type!='Polygon': continue
        G_=Polygon(G_.exterior).segmentize(.34); K=Polygon([warp(p) for p in list(G_.exterior.coords)[:-1]]).buffer(0)
        if K.geom_type!='Polygon' or K.is_empty: continue
        K=K.buffer(-.022,join_style=2).simplify(.012)
        if K.geom_type!='Polygon' or K.area<.05: continue
        k=K.centroid; d=hand.distance(k); xy=np.array(K.exterior.coords)[:-1]; xy=xy if Polygon(xy).exterior.is_ccw else xy[::-1]
        # 往外的方向：離手最近的那一點指向地塊
        n=hand.exterior.interpolate(hand.exterior.project(k)); o=np.array([k.x-n.x,k.y-n.y]); o=o/(np.linalg.norm(o)+1e-6)
        cells.append(dict(c=[round(k.x,2),round(k.y,2)],d=round(d,2),o=[round(float(o[0]),2),round(float(o[1]),2)],p=[int(round(v*100)) for v in xy.ravel()]))
json.dump(dict(r=12,cx=DC[0],cz=DC[1],cells=cells,hand=[int(round(v*100)) for v in np.array(hand.simplify(.03).exterior.coords)[:-1].ravel()]),open('/home/claude/wx/web/assets/ink/quake.json','w'),separators=(',',':')); import os; print('地塊',len(cells),'點',sum(len(c['p'])//2 for c in cells),os.path.getsize('/home/claude/wx/web/assets/ink/quake.json')//1024,'KB')
# ---- 掌印：20 公尺見方，中心 (0, 2.4)；x 右＝世界 +x，y 上＝世界 +z ----
S=1536; E=20.; ZC=2.4; yy,xx=np.mgrid[:S,:S].astype(np.float32); wx=(xx/S-.5)*E; wz=(.5-yy/S)*E+ZC; mx=(wx/s+CX).astype(np.float32); my=(CY-wz/s).astype(np.float32); rm=lambda a:cv2.remap(a.astype(np.float32),mx,my,cv2.INTER_LINEAR,borderValue=0)
hp=np.array(hand.exterior.coords); M=np.zeros((S,S),'u1'); cv2.fillPoly(M,[np.c_[(hp[:,0]/E+.5)*S,(.5-(hp[:,1]-ZC)/E)*S].astype(np.int32)],1); d=nd.distance_transform_edt(M)/S*E; I=Ink(S,S,61); n=fbm(S,S,260,5,8); n2=fbm(S,S,34,4,9)
sh=np.exp(-(d/.42)**1.1)*.95+np.exp(-(d/1.3)**1.3)*.42; K=sh+rm(cre)*1.05*(d>.12)+np.clip((n-.48)*2.2,0,1)*.22+rm(shd)*.30*(.6+.8*n2); K*=.82+.36*I.grain; I.K=np.clip(K,0,.97)*M
for _ in range(0):   # 掌印裡面的碎裂、乾筆
    a,q=r.uniform(0,6.283),r.random()**.5*.45*S; x,y=S/2+np.cos(a)*q,S/2+np.sin(a)*q; t=r.uniform(0,6.28); L=r.uniform(20,90); I.stroke([(x,y),(x+np.cos(t)*L*.5+r.normal(0,5),y+np.sin(t)*L*.5+r.normal(0,5)),(x+np.cos(t)*L,y+np.sin(t)*L)],r.uniform(2,8),r.uniform(.2,.6),.9,(.1,.5),clip=M.astype(np.float32))
im=Image.fromarray(((1-I.K*M)*255).astype('u1')).resize((1024,1024),Image.LANCZOS); im.save('/home/claude/wx/web/assets/ink/print.webp',quality=78,method=6); print('print',os.path.getsize('/home/claude/wx/web/assets/ink/print.webp')//1024,'KB')
pv=np.asarray(im.convert('RGB').resize((1000,1000)))/255.*np.array([237,227,203]); pv=pv.astype('u1').copy()
for q in cells: p=np.array(q['p'],float).reshape(-1,2)/100; cv2.polylines(pv,[np.c_[(p[:,0]/E+.5)*1000,(.5-(p[:,1]-ZC)/E)*1000].astype(np.int32)],True,(60,50,45),2,cv2.LINE_AA)
Image.fromarray(pv).save('/home/claude/wx/r/quake.jpg')
