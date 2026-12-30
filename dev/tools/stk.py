"""火柴人連圖，快速看一批動作：python3 stk.py out 名稱..."""
import sys; import mofbx; from mo import *; from PIL import Image,ImageDraw
L_=[('Hips','LowerBack'),('LowerBack','Spine'),('Spine','Spine1'),('Spine1','Neck'),('Neck','Head')]; 
for s,c in(('Left',1),('Right',2)): L_+=[('Hips',s+'UpLeg',c),(s+'UpLeg',s+'Leg',c),(s+'Leg',s+'Foot',c),(s+'Foot',s+'ToeBase',c),('Spine1',s+'Arm',c),(s+'Arm',s+'ForeArm',c),(s+'ForeArm',s+'Hand',c)]
COL={0:(40,40,40),1:(30,90,200),2:(210,50,40)}
def strip(n,N=14,w=108,h=150):
    ix,G,P,f=mofbx.fk_fbx(n) if not n[0].isdigit() else fk(n); P=P[:,1:]; T=P.shape[1]; k=1.0/ (np.linalg.norm(P[ix['LeftUpLeg'],0]-P[ix['LeftLeg'],0])+np.linalg.norm(P[ix['LeftLeg'],0]-P[ix['LeftFoot'],0]))*.86; P=P*k
    fw=G[ix['Hips'],1][:,2]; y=np.arctan2(fw[0],fw[2]); c,s=np.cos(-y),np.sin(-y); X=P[...,0]*c+P[...,2]*s; Z=-P[...,0]*s+P[...,2]*c; Y=P[...,1]-np.percentile(P[ix['LeftToeBase'],:,1],2); 
    im=Image.new('RGB',(w*N,h+12),(236,234,228)); d=ImageDraw.Draw(im); S=h/2.35
    for q in range(N):
        t=int((T-1)*q/(N-1)); cx=w*q+w*.5; z0=Z[ix['Hips'],0]; dz=(Z[ix['Hips'],t]-z0)
        d.line([(w*q,h*.93),(w*(q+1),h*.93)],fill=(190,186,176))
        for l in L_:
            a,b=ix[l[0]],ix[l[1]]; c_=COL[l[2] if len(l)>2 else 0]; pa,pb=[(cx+(Z[i,t]-Z[ix['Hips'],t])*S+X[i,t]*S*.22-X[ix['Hips'],t]*S*.22, h*.93-Y[i,t]*S) for i in(a,b)]; d.line([pa,pb],fill=c_,width=3)
        hd=ix['Head']; hx=cx+(Z[hd,t]-Z[ix['Hips'],t])*S+(X[hd,t]-X[ix['Hips'],t])*S*.22; hy=h*.93-Y[hd,t]*S; d.ellipse([hx-6,hy-10,hx+6,hy+3],outline=(40,40,40),width=2); d.text((w*q+3,h-2),'%.1fs z%.1f'%(t/f,dz),fill=(120,110,100))
    d.text((3,2),n,fill=(170,20,20)); return im
if __name__=='__main__':
    R=[strip(n) for n in sys.argv[2:]]; W=max(r.width for r in R); s=Image.new('RGB',(W,sum(r.height for r in R))); o=0
    for r in R: s.paste(r,(0,o)); o+=r.height
    s.save(sys.argv[1])
