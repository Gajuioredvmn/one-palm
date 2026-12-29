"""頭骨：用距離場疊出來，再縮成小檔。座標＝相對頭部關節（公尺，臉朝 +z）→ web/assets/skull.json"""
import numpy as np,json,base64; from skimage.measure import marching_cubes; from scipy import ndimage as nd
h=.0017; lo=np.array([-.095,-.112,-.125]); hi=np.array([.095,.180,.130]); n=np.ceil((hi-lo)/h).astype(int); g=np.stack(np.meshgrid(*[lo[i]+np.arange(n[i])*h for i in range(3)],indexing='ij'),-1).astype('f4')
def ell(c,r): q=(g-np.array(c,'f4'))/np.array(r,'f4'); k=np.sqrt((q*q).sum(-1)); return (k-1)*min(r)
def cap(a,b,r0,r1=None):
    r1=r0 if r1 is None else r1; a,b=np.array(a,'f4'),np.array(b,'f4'); d=b-a; t=np.clip(((g-a)@d)/(d@d),0,1); return np.sqrt(((g-a-t[...,None]*d)**2).sum(-1))-(r0+(r1-r0)*t)
def sm(a,b,k): e=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-e)+a*e-k*e*(1-e)
def cut(a,b,k): return -sm(-a,b,k)
D=ell((0,.086,-.016),(.071,.074,.094)); D=sm(D,ell((0,.100,.030),(.060,.056,.058)),.02)      # 顱頂、額頭
D=sm(D,ell((0,.030,-.050),(.056,.040,.050)),.02); D=sm(D,ell((0,.004,.064),(.031,.036,.032)),.014)    # 枕骨、上顎
for s in (-1,1):
    D=sm(D,cap((s*.010,.054,.090),(s*.046,.056,.072),.0085,.0075),.010)                       # 眉骨
    D=sm(D,ell((s*.050,.018,.060),(.015,.011,.019)),.010); D=sm(D,cap((s*.056,.020,.052),(s*.070,.026,-.002),.0062,.0050),.006)  # 顴骨
    D=sm(D,cap((s*.050,.056,.066),(s*.053,.024,.064),.0065),.006); D=sm(D,ell((s*.060,-.004,-.030),(.011,.022,.014)),.008)     # 眼眶外側、乳突
D=sm(D,cap((0,.050,.092),(0,.024,.106),.0085,.0060),.007)
for s in (-1,1): D=cut(D,ell((s*.0310,.034,.092),(.0175,.0158,.032)),.005); D=cut(D,ell((s*.083,.045,.040),(.017,.034,.030)),.012); D=cut(D,ell((s*.040,-.012,.030),(.020,.020,.030)),.008)
D=cut(D,np.minimum(ell((-.0048,.004,.106),(.0080,.0155,.026)),ell((.0048,.004,.106),(.0080,.0155,.026))),.003); D=cut(D,ell((0,-.040,.020),(.030,.034,.048)),.008)
for s in (-1,1):   # 鼻骨兩側的上顎額突、眼眶下緣、眼窩後壁
    D=sm(D,cap((s*.0085,.046,.091),(s*.0165,.012,.088),.0052,.0068),.006); D=sm(D,cap((s*.0165,.014,.088),(s*.047,.016,.072),.0058,.0070),.007)
    D=sm(D,cap((s*.050,.056,.067),(s*.052,.020,.064),.0062,.0068),.005); D=np.minimum(D,ell((s*.029,.034,.046),(.024,.022,.012)))
J=None   # 下顎
for s in (-1,1):
    for c in (cap((s*.056,.010,-.004),(s*.050,-.046,.008),.0085,.0100),cap((s*.050,-.046,.008),(s*.022,-.076,.072),.0100,.0105),cap((s*.022,-.076,.072),(0,-.079,.082),.0110,.0120),cap((s*.054,.004,.016),(s*.050,-.040,.024),.0050,.0080)): J=c if J is None else sm(J,c,.010)
for s in (-1,1): J=sm(J,cap((s*.040,-.058,.034),(s*.016,-.062,.078),.0070),.008)
J=sm(J,cap((-.016,-.062,.078),(.016,-.062,.078),.0070),.008)
T=np.full(D.shape,9.,'f4')
for i in range(-6,7):
    a=i*.205; x=.0335*np.sin(a); z=.047+.0425*np.cos(a); w=.0040 if abs(i)<2 else .0044
    T=np.minimum(T,cap((x,-.022,z),(x*1.0,-.0365,z+.001),w*1.02,w*.80)); x2,z2=x*.95,z-.0035; T=np.minimum(T,cap((x2,-.0565,z2),(x2,-.0420,z2),w*.95,w*.78))
F=np.minimum(sm(D,T,.0025),sm(J,T,.0025)); F=nd.gaussian_filter(F,.6)
V,I,N,_=marching_cubes(F,0,spacing=(h,)*3); V+=lo; print(len(V),len(I))
import bpy
m=bpy.data.meshes.new('s'); m.from_pydata(V.tolist(),[],I.tolist()); m.update(); o=bpy.data.objects.new('s',m); bpy.context.collection.objects.link(o); bpy.context.view_layer.objects.active=o
d=o.modifiers.new('d','DECIMATE'); d.ratio=13000/len(I); e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); P=np.array([v.co for v in e.vertices]); NN=np.array([v.normal for v in e.vertices]); e.calc_loop_triangles(); T3=np.array([t.vertices for t in e.loop_triangles]); print('簡化',len(P),len(T3))
c=P.mean(0); print('法線朝外',(NN*(P-c)).sum(1).mean()); q=np.round((P-lo)/(hi-lo)*65535).astype('<u2'); nn=np.round(NN*127).astype('i1')
# 顳部開口、眼窩裡面暗一點
json.dump(dict(n=len(P),t=len(T3),lo=lo.tolist(),hi=hi.tolist(),p=base64.b64encode(q.tobytes()).decode(),q=base64.b64encode(nn.tobytes()).decode(),i=base64.b64encode(T3.astype('<u2').tobytes()).decode()),open('web/assets/skull.json','w'))
# 預覽
from PIL import Image
def view(a,b,S=420):
    ca,sa,cb,sb=np.cos(a),np.sin(a),np.cos(b),np.sin(b); R=np.array([[1,0,0],[0,cb,-sb],[0,sb,cb]])@np.array([[ca,0,sa],[0,1,0],[-sa,0,ca]]); X=(P-np.array([0,.03,0]))@R.T; M=NN@R.T; im=np.zeros((S,S)); zb=np.full((S,S),-9.); s=S*3.2
    for t in T3:
        p=X[t]; x=p[:,0]*s+S/2; y=S/2-p[:,1]*s; x0,x1,y0,y1=int(max(0,x.min())),int(min(S-1,x.max()+1)),int(max(0,y.min())),int(min(S-1,y.max()+1)); 
        if x1<x0 or y1<y0: continue
        yy,xx=np.mgrid[y0:y1+1,x0:x1+1]; de=(y[1]-y[2])*(x[0]-x[2])+(x[2]-x[1])*(y[0]-y[2])
        if abs(de)<1e-9: continue
        l0=((y[1]-y[2])*(xx-x[2])+(x[2]-x[1])*(yy-y[2]))/de; l1=((y[2]-y[0])*(xx-x[2])+(x[0]-x[2])*(yy-y[2]))/de; l2=1-l0-l1; k=(l0>=-.01)&(l1>=-.01)&(l2>=-.01); z=l0*p[0,2]+l1*p[1,2]+l2*p[2,2]; u=k&(z>zb[yy,xx]); nr=(M[t[0]]*1+M[t[1]]+M[t[2]])/3; sh=np.clip(nr@np.array([.35,.55,.75]),0,1)*.85+.15; zb[yy[u],xx[u]]=z[u]; im[yy[u],xx[u]]=sh
    return im
Image.fromarray((np.hstack([view(0,.1),view(-.8,.1),view(-1.57,0),view(-2.6,.2)])*255).astype('u1')).save('r/a.png')
