"""真人動作檔先看成火柴人：python3 mostick.py out 名稱[:起:迄] … 每段 N 格（斜前方看）"""
import sys,os; import numpy as np; from PIL import Image,ImageDraw; import mo
N=int(os.environ.get('N','26')); W,H=int(os.environ.get('W','84')),int(os.environ.get('H','108'))
BN=[('Hips','LeftUpLeg',0),('LeftUpLeg','LeftLeg',1),('LeftLeg','LeftFoot',1),('LeftFoot','LeftToeBase',1),('Hips','RightUpLeg',0),('RightUpLeg','RightLeg',2),('RightLeg','RightFoot',2),('RightFoot','RightToeBase',2),('Hips','Spine1',0),('Spine1','Neck',0),('Neck','Head',0),('Neck','LeftArm',1),('LeftArm','LeftForeArm',1),('LeftForeArm','LeftHand',1),('Neck','RightArm',2),('RightArm','RightForeArm',2),('RightForeArm','RightHand',2)]
C=[(40,40,40),(30,110,220),(220,60,40)]
rows=[]
for q in sys.argv[2:]:
    nm,*t=q.split(':'); ix,G,P,fps=mo.fk(nm); T=len(P[0])/fps; a=float(t[0]) if t else 0; b=float(t[1]) if len(t)>1 else T; leg=np.linalg.norm(P[ix['LeftUpLeg']][0]-P[ix['LeftLeg']][0])+np.linalg.norm(P[ix['LeftLeg']][0]-P[ix['LeftFoot']][0]); k=.87/leg
    i0=min(int(a*fps)+1,len(P[0])-1); f=G[ix['Hips']][i0][:,2]; yw=np.arctan2(f[0],f[2])-np.radians(float(os.environ.get('ANG','35'))); R=np.array([[np.cos(-yw),0,np.sin(-yw)],[0,1,0],[-np.sin(-yw),0,np.cos(-yw)]])
    im=Image.new('RGB',(W*N,H),(244,240,230)); d=ImageDraw.Draw(im)
    for j in range(N):
        i=min(int((a+(b-a)*j/(N-1))*fps),len(P[0])-1); h=P[ix['Hips']][i]; s=H/2.15; pr=lambda n:(lambda v:(W*j+W/2+v[0]*s,H-6-(P[ix[n]][i][1]*k)*s))(R@((P[ix[n]][i]-h)*k))
        for u,v,c in BN: d.line([pr(u),pr(v)],fill=C[c],width=3 if c else 4)
        x,y=pr('Head'); d.ellipse([x-5,y-8,x+5,y+4],outline=(40,40,40),width=2); d.text((W*j+2,0),f'{a+(b-a)*j/(N-1):.1f}',fill=(150,90,30))
    d.text((40,0),q+f' {T:.1f}s',fill=(190,30,20)); rows.append(im)
S=Image.new('RGB',(W*N,(H+3)*len(rows)),(0,0,0)); [S.paste(r,(0,(H+3)*i)) for i,r in enumerate(rows)]; S.save(sys.argv[1],quality=88); print(S.size)
