"""真人動作片段的火柴人連圖：python3 stk3.py out 名稱:起:迄 …"""
import sys; import numpy as np, mo; from mo import *; from PIL import Image,ImageDraw
def strip(sp,N=14,w=150,h=210):
    n,a,b=sp.split(':'); a,b=float(a),float(b); ix,G,P,fps=mo.fk(n); i0,i1=int(a*fps)+1,int(b*fps)+1; H=np.median(P[ix['Head']][:,1])-np.median(np.minimum(P[ix['LeftToeBase']][:,1],P[ix['RightToeBase']][:,1])); S=h*.74/H; f=G[ix['Hips']][i0:i1][:,:,2].mean(0); yaw=np.arctan2(f[0],f[2]); g=np.minimum(P[ix['LeftToeBase']][:,1],P[ix['RightToeBase']][:,1])[i0:i1].min()
    im=Image.new('RGB',(w*N,h),(24,24,28)); d=ImageDraw.Draw(im); E=[('Hips','Spine1'),('Spine1','Neck'),('Neck','Head')]+[(x+p,x+q) for x in('Left','Right') for p,q in(('Arm','ForeArm'),('ForeArm','Hand'),('UpLeg','Leg'),('Leg','Foot'),('Foot','ToeBase'))]+[('LeftArm','RightArm'),('LeftUpLeg','RightUpLeg')]
    o=P[ix['Hips']][i0:i1].mean(0)
    for k in range(N):
        i=i0+int((i1-i0-1)*k/(N-1)); an=yaw+np.pi/2+.45; c,s=np.cos(an),np.sin(an)
        def pr(j): q=P[ix[j]][i]-[P[ix['Hips']][i][0],0,P[ix['Hips']][i][2]]; return (w*k+w/2+(q[0]*c-q[2]*s)*S, h-12-(q[1]-g)*S)
        for x,y in E: d.line([pr(x),pr(y)],fill=(120,190,255) if x.startswith('Left') else (255,150,110) if x.startswith('Right') else (230,230,230),width=5)
        x,y=pr('Head'); d.ellipse([x-11,y-14,x+11,y+10],fill=(230,230,230)); d.text((w*k+4,3),f'{n} {(i-1)/fps:.2f}',fill=(255,240,90))
    return im
L=[strip(s) for s in sys.argv[2:]]; S=Image.new('RGB',(L[0].width,sum(l.height for l in L))); y=0
for l in L: S.paste(l,(0,y)); y+=l.height
S.save(sys.argv[1],quality=88)
