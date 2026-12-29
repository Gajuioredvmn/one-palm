"""村民的臉正面圖＋格線，用來點五官位置"""
import pickle,numpy as np,sys; from PIL import Image,ImageDraw
def front(who,y0,y1,x0=-.085,x1=.085,S=5200):
    d=pickle.load(open(f'b/{who}_1.pkl','rb')); p=d['parts'][0]; P,T,uv=p['P'],p['T'],p['uv']; h=d['names'].index('head'); w=p['W'][:,h]; A=P[T]; k=(w[T].min(1)>.3)&(A[...,1].max(1)>y0)&(A[...,1].min(1)<y1)&(A[...,2].max(1)>0); T=T[k]; A=P[T]; U=uv[T]; tx=np.asarray(Image.open(f'web/assets/{who}_wb.webp').convert('RGB')); H,W=int((y1-y0)*S),int((x1-x0)*S); Z=np.full((H,W),-9.); I=np.zeros((H,W,3),'u1')+40
    for t in range(len(T)):
        a=np.c_[(A[t,:,0]-x0)*S,(y1-A[t,:,1])*S]; mn=np.floor(a.min(0)).astype(int); mx=np.ceil(a.max(0)).astype(int); mn=np.maximum(mn,0); mx=np.minimum(mx,[W-1,H-1]); 
        if (mx<mn).any(): continue
        gx,gy=np.meshgrid(np.arange(mn[0],mx[0]+1),np.arange(mn[1],mx[1]+1)); e1,e2=a[1]-a[0],a[2]-a[0]; D=e1[0]*e2[1]-e1[1]*e2[0]
        if abs(D)<1e-9: continue
        qx,qy=gx-a[0,0],gy-a[0,1]; u=(qx*e2[1]-qy*e2[0])/D; v=(e1[0]*qy-e1[1]*qx)/D; m=(u>=-1e-6)&(v>=-1e-6)&(u+v<=1+1e-6)
        if not m.any(): continue
        z=A[t,0,2]+u*(A[t,1,2]-A[t,0,2])+v*(A[t,2,2]-A[t,0,2]); X,Y=gx[m],gy[m]; zz=z[m]; o=zz>Z[Y,X]; X,Y,zz,uu,vv=X[o],Y[o],zz[o],u[m][o],v[m][o]; Z[Y,X]=zz; q=U[t,0]+uu[:,None]*(U[t,1]-U[t,0])+vv[:,None]*(U[t,2]-U[t,0]); I[Y,X]=tx[np.clip((q[:,1]%1*tx.shape[0]).astype(int),0,tx.shape[0]-1),np.clip((q[:,0]%1*tx.shape[1]).astype(int),0,tx.shape[1]-1)]
    return I,Z
if __name__=='__main__':
    R=dict(he=(1.335,1.48),woman=(1.335,1.48),chief=(1.35,1.52),man=(1.39,1.56),master=(1.47,1.63),kid=(1.00,1.12)); out=[]
    for w in sys.argv[1:]:
        y0,y1=R[w]; S=4600; I,Z=front(w,y0,y1,S=S); im=Image.fromarray(I); dr=ImageDraw.Draw(im); 
        for i in range(-8,9): x=(i*.01+.085)*S; dr.line([x,0,x,im.height],fill=(255,255,0) if i==0 else (0,255,255) if i%5==0 else (90,140,140)); dr.text((x+2,2),str(i),fill=(255,255,255))
        for j in range(int(round(y0*100)),int(round(y1*100))+1): y=(y1-j/100)*S; dr.line([0,y,im.width,y],fill=(255,0,255) if j%5==0 else (140,90,140)); dr.text((2,y+1),str(j),fill=(255,255,255))
        im.save(f'r/npf_{w}.png'); print(w,im.size,Z.max(), 'z鼻尖')
