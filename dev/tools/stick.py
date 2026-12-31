"""真人動作的火柴人總表：python3 stick.py out name,name… 每列幾張"""
import sys; import mofbx, mo; from mo import *; from PIL import Image,ImageDraw
def row_(n,N,w=130,h=200,ang=20):
    ix,G,P,fps=mo.fk(n); T0=P[:,0]; P=P[:,1:]; F=P.shape[1]; H=abs(T0[ix['Head']][1]-T0[ix['LeftToeBase']][1])*1.15; im=Image.new('RGB',(w*N,h),(24,24,28)); d=ImageDraw.Draw(im); fz=G[ix['Hips']][1:][:,:,2]
    E=[('Hips','LowerBack'),('LowerBack','Spine1'),('Spine1','Neck'),('Neck','Head')]+[(a,b) for S in('Left','Right') for a,b in((S+'Arm',S+'ForeArm'),(S+'ForeArm',S+'Hand'),(S+'UpLeg',S+'Leg'),(S+'Leg',S+'Foot'),(S+'Foot',S+'ToeBase'),('Neck',S+'Arm'),('Hips',S+'UpLeg'))]
    yaw=np.arctan2(fz[:,0].mean(),fz[:,2].mean()) if 1 else 0
    for k in range(N):
        i=int((k+.5)*F/N); a=-yaw-ang*D; c,s=np.cos(a),np.sin(a); o=P[ix['Hips']][i]*[1,0,1]; g=min(P[ix['LeftToeBase']][i][1],P[ix['RightToeBase']][i][1])
        pr=lambda j:(lambda q:(k*w+w/2+(q[0]*c+q[2]*s)/H*h*.80, h-14-(P[ix[j]][i][1]-g)/H*h*.80))(P[ix[j]][i]-o)
        for a_,b_ in E: d.line([pr(a_),pr(b_)],fill=(90,170,255) if 'Left' in b_ else (255,140,80) if 'Right' in b_ else (230,230,230),width=3)
        x,y=pr('Head'); d.ellipse([x-7,y-14,x+7,y+2],outline=(230,230,230)); d.text((k*w+3,2),'%.1f'%(i/fps),fill=(200,200,90))
    d.text((3,h-12),n,fill=(255,255,0)); return im
L=[row_(n,int(sys.argv[3])) for n in sys.argv[2].split(',')]; W=max(i.width for i in L); Z=Image.new('RGB',(W,sum(i.height for i in L))); y=0
for i in L: Z.paste(i,(0,y)); y+=i.height
Z.save(f'r/{sys.argv[1]}.jpg',quality=88); print(Z.size)
