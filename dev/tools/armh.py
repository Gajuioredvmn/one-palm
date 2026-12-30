import sys,pickle,numpy as np; from PIL import Image
who=sys.argv[1]; f=sys.argv[2] if len(sys.argv)>2 else f'b/{who}_2.pkl'; d=pickle.load(open(f,'rb')); tx=np.asarray(Image.open(f'web/assets/{who}_wb.webp').convert('RGB'))/255.; H,W=tx.shape[:2]
ims=[]
for sx in (-1,1):
    S=600; img=np.zeros((S,S,3)); zb=np.full((S,S),-9.)
    for p in d['parts']:
        if p['mat'] not in('wear','skin'): continue
        P=p['P']; 
        for t in p['T']:
            q=P[t]; 
            if q[:,1].max()<1.05: continue
            u=(q[:,2]*(-sx)*-1); X=(q[:,2]*sx*-1+.3)/.6*S; Y=(1.62-q[:,1])/.6*S; Z=q[:,0]*sx
            x0,x1,y0,y1=int(max(X.min(),0)),int(min(X.max()+1,S-1)),int(max(Y.min(),0)),int(min(Y.max()+1,S-1))
            if x1<=x0 or y1<=y0: continue
            gx,gy=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1)); den=(Y[1]-Y[2])*(X[0]-X[2])+(X[2]-X[1])*(Y[0]-Y[2])
            if abs(den)<1e-9: continue
            a=((Y[1]-Y[2])*(gx-X[2])+(X[2]-X[1])*(gy-Y[2]))/den; b=((Y[2]-Y[0])*(gx-X[2])+(X[0]-X[2])*(gy-Y[2]))/den; c=1-a-b; m=(a>=0)&(b>=0)&(c>=0); z=a*Z[0]+b*Z[1]+c*Z[2]; m&=z>zb[gy,gx]
            if not m.any(): continue
            if p['mat']=='wear': uv=p['uv'][t]; uu=a*uv[0,0]+b*uv[1,0]+c*uv[2,0]; vv=a*uv[0,1]+b*uv[1,1]+c*uv[2,1]; col=tx[np.clip((vv%1*H).astype(int),0,H-1),np.clip((uu%1*W).astype(int),0,W-1)]
            else: col=np.broadcast_to(np.array([.2,.9,.3]),gx.shape+(3,))
            zb[gy[m],gx[m]]=z[m]; img[gy[m],gx[m]]=col[m]
    ims.append(img)
Image.fromarray((np.hstack(ims)*255).astype('u1')).save(f'r/armh_{who}.png')
