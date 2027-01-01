"""從真人拳擊動作裡找每一拳：時間、哪隻手、打多遠多高、直的還是擺的"""
import sys; import numpy as np, mo; from mo import *
for n in sys.argv[1:]:
    ix,G,P,fps=mo.fk(n); G=G[:,1:]; P=P[:,1:]; F=P.shape[1]; H=np.median(P[ix['Head']][:,1]-np.minimum(P[ix['LeftToeBase']][:,1],P[ix['RightToeBase']][:,1])); sc=1.62/H; P=P*sc
    fwd=G[ix['Hips']][:,:,2]; yaw=np.arctan2(fwd[:,0],fwd[:,2]); print(n,'秒',round(F/fps,1),'fps',round(fps))
    ev=[]
    for s in('Left','Right'):
        w=P[ix[s+'Hand']]; sh=P[ix[s+'Arm']]; r=w-sh; ext=np.linalg.norm(r,axis=1); L=np.percentile(ext,99.5); v=np.linalg.norm(np.gradient(w,axis=0),axis=1)*fps; k=int(.16*fps)
        for i in range(k,F-k):
            if ext[i]>.80*L and ext[i]==ext[i-k:i+k+1].max() and v[max(0,i-k):i+1].max()>4.2 and ext[max(0,i-int(.3*fps)):i].min()<.72*L:
                f=np.array([np.sin(yaw[i]),0,np.cos(yaw[i])]); lat=np.array([np.cos(yaw[i]),0,-np.sin(yaw[i])]); vv=np.gradient(w,axis=0)[i-int(.05*fps)]*fps; d=vv/np.linalg.norm(vv)
                ev.append((i/fps,s[0],round(float(ext[i]/L),2),round(float(w[i][1]-min(P[ix['LeftToeBase']][i][1],P[ix['RightToeBase']][i][1])),2),round(float(v[max(0,i-k):i+1].max()),1),round(float(d@f),2),round(float(d@lat),2),round(float(d[1]),2)))
    for e in sorted(ev)[:70]: print('  %.2f %s 伸%.2f 高%.2f 速%.1f 前%.2f 橫%.2f 上%.2f'%e)
