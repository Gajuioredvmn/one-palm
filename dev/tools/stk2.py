"""python3 stk2.py out clip:a:b:n ... 側面火柴人"""
import sys; from mo import *; from PIL import Image,ImageDraw
BN=[('Hips','LeftUpLeg'),('LeftUpLeg','LeftLeg'),('LeftLeg','LeftFoot'),('LeftFoot','LeftToeBase'),('Hips','RightUpLeg'),('RightUpLeg','RightLeg'),('RightLeg','RightFoot'),('RightFoot','RightToeBase'),('Hips','Spine1'),('Spine1','Neck'),('Neck','Head'),('Neck','LeftArm'),('LeftArm','LeftForeArm'),('LeftForeArm','LeftHand'),('Neck','RightArm'),('RightArm','RightForeArm'),('RightForeArm','RightHand')]
rows=[]
for s in sys.argv[2:]:
    q=s.split(':'); ix,G,P,fps=fk(q[0]); T=P.shape[1]/fps; a=float(q[1]) if len(q)>1 and q[1] else 0; b=float(q[2]) if len(q)>2 and q[2] else T; n=int(q[3]) if len(q)>3 else 16
    fs=np.clip((np.linspace(a,b,n)*fps).astype(int),1,P.shape[1]-1); H=P[ix['Hips']][fs]; d=H[-1]-H[0]; 
    if len(q)>4: y=float(q[4])*D; u=np.array([np.sin(y),0,np.cos(y)])
    else: u=d*[1,0,1]; u=u/(np.linalg.norm(u)+1e-6) if np.linalg.norm(d*[1,0,1])>5 else np.array([1.,0,0])
    W=1600; sc=95/ (np.linalg.norm(P[ix['Hips']][1]-P[ix['LeftFoot']][1])*1.9+1e-6); y0=min(P[ix['LeftToeBase']][fs][:,1].min(),P[ix['RightToeBase']][fs][:,1].min()); ymx=P[ix['Head']][fs][:,1].max(); h=int((ymx-y0)*sc+60); im=Image.new('RGB',(W,h),(24,24,28)); g=ImageDraw.Draw(im)
    for i,f in enumerate(fs):
        cx=50+i*(W-100)/(n-1)
        for A,B in BN:
            p,r=P[ix[A]][f],P[ix[B]][f]; c=(110,190,255) if 'Left' in B else (255,150,90) if 'Right' in B else (230,230,230); g.line([cx+(p-H[i])@u*sc,h-20-(p[1]-y0)*sc,cx+(r-H[i])@u*sc,h-20-(r[1]-y0)*sc],fill=c,width=2)
        g.text((cx-14,h-14),'%.2f'%(f/fps),fill=(200,200,200)); g.text((cx-14,2),'%d'%((H[i]-H[0])@u*sc),fill=(120,120,120))
    g.text((4,2),q[0]+' %.1fs'%T,fill=(255,255,0)); rows.append(im)
W=Image.new('RGB',(1600,sum(r.height for r in rows))); y=0
for r in rows: W.paste(r,(0,y)); y+=r.height
W.save(sys.argv[1]); print(W.size)
