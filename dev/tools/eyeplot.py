import json,sys,numpy as np; from PIL import Image,ImageDraw
k,tex,flip=sys.argv[1],sys.argv[2],int(sys.argv[3]); d=json.load(open(f'/tmp/eye_{k}.json')); T=np.asarray(Image.open(tex).convert('RGB')); H,W=T.shape[:2]; e=d['f'][1]; S=26000; w=1200; h=1000
im=np.zeros((h,w,3),np.uint8); zb=np.full((h,w),-9.); wi=Image.new('RGB',(w,h)); 
L=d['g']['skin']; L=[q for q in L if abs(sum(p[0] for p in q)/3-e[0])<e[2]*1.6]
P=lambda p:((p[0]-e[0])*S+w/2,h/2-(p[1]-e[1])*S)
for q in L:
    a=[P(p) for p in q]; x0=max(0,int(min(p[0] for p in a)));x1=min(w-1,int(max(p[0] for p in a))+1);y0=max(0,int(min(p[1] for p in a)));y1=min(h-1,int(max(p[1] for p in a))+1)
    if x1<=x0 or y1<=y0: continue
    X,Y=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1)); (ax,ay),(bx,by),(cx,cy)=a; D=(by-cy)*(ax-cx)+(cx-bx)*(ay-cy)
    if abs(D)<1e-6: continue
    l0=((by-cy)*(X-cx)+(cx-bx)*(Y-cy))/D; l1=((cy-ay)*(X-cx)+(ax-cx)*(Y-cy))/D; l2=1-l0-l1; m=(l0>=-1e-3)&(l1>=-1e-3)&(l2>=-1e-3); z=l0*q[0][2]+l1*q[1][2]+l2*q[2][2]; m&=z>zb[y0:y1+1,x0:x1+1]
    u=l0*q[0][6]+l1*q[1][6]+l2*q[2][6]; v=l0*q[0][7]+l1*q[1][7]+l2*q[2][7]; v=1-v if flip else v; c=T[np.clip((v*H).astype(int),0,H-1),np.clip((u*W).astype(int),0,W-1)]; im[y0:y1+1,x0:x1+1][m]=c[m]; zb[y0:y1+1,x0:x1+1][m]=z[m]
im=Image.fromarray(im); dr=ImageDraw.Draw(im); im2=im.copy(); dr=ImageDraw.Draw(im2)
for q in L: dr.polygon([P(p) for p in q],outline=(0,255,0))
o=Image.new('RGB',(w*2,h)); o.paste(im,(0,0)); o.paste(im2,(w,0)); o.save(f'r/eye_{k}.jpg'); print(len(L))
