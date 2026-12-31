"""貼圖每一塊的外面，用最近的顏色往外塗：接縫才不會透出黑線"""
import pickle,numpy as np; from PIL import Image,ImageDraw; from scipy import ndimage as nd
d=pickle.load(open('b/boy_g.pkl','rb')); W=d['parts'][1]; uv,T=np.asarray(W['uv']),np.asarray(W['T'])
for f,q in (('web/assets/boy_wb.webp',90),('web/assets/boy_wn.webp',92)):
    im=np.asarray(Image.open(f).convert('RGB')); h,w=im.shape[:2]; m=Image.new('L',(w,h),0); g=ImageDraw.Draw(m)
    for t in T: g.polygon([(uv[i,0]*w-.5,uv[i,1]*h-.5) for i in t],fill=255)
    c=nd.binary_erosion(np.asarray(m)>0,iterations=1); idx=nd.distance_transform_edt(~c,return_distances=False,return_indices=True); o=im[idx[0],idx[1]]; print(f,w,h,round(c.mean(),3)); Image.fromarray(o).save(f,quality=q,method=6)
