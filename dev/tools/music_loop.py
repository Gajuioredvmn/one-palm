# 找循環點：在整數小節的間隔裡，挑前後最像的地方，接縫用淡接燒進檔案
import numpy as np,subprocess,json,sys
from scipy.signal import stft
SR=44100
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2)
def feat(x,h=512):
    m=x.mean(1); f,t,Z=stft(m,SR,nperseg=4096,noverlap=4096-h); M=np.abs(Z); e=np.geomspace(60,9000,49); B=np.stack([M[(f>=a)&(f<max(b,a+12))].sum(0) for a,b in zip(e[:-1],e[1:])]); return np.log1p(B*300).T,h/SR
OUT={}
for n,lo,hi,mn in [('main',0,999,30),('vil',3,95,45),('mount',3,96,45),('fight',2,90,45),('boss',2,999,45),('old',.5,51,30)]:
    x=rd(n); D=len(x)/SR; hi=min(hi,D-1.5); F,dt=feat(x); F=F-F.mean(0); F/=np.linalg.norm(F,axis=1,keepdims=True)+1e-6; W=int(3.0/dt); best=[]
    # 對每個間隔 L，看哪個起點 a 的前後三秒最像
    e=np.sqrt((x.mean(1)**2)); 
    for L in range(int(mn/dt),int((hi-lo)/dt),1):
        s=(F[:-L]*F[L:]).sum(1); c=np.convolve(s,np.ones(W)/W,'same'); a0=int(max(lo,1.6)/dt); a1=int(hi/dt)-L; 
        if a1-a0<4: continue
        k=a0+int(np.argmax(c[a0:a1])); best.append((c[k]+.0006*L*dt,c[k],k*dt,(k+L)*dt))
    best.sort(reverse=True); sc,c,a,b=best[0]; print(n,'長%.1f'%D,'像%.3f'%c,'a%.2f b%.2f 段長%.1f'%(a,b,b-a),flush=True)
    # 微調：波形相關
    A=int(a*SR); Bq=int(b*SR); w=int(.35*SR); m=x.mean(1); ref=m[A-w:A+w]; R=int(.03*SR); cc=[np.dot(ref,m[Bq+d-w:Bq+d+w]) for d in range(-R,R,4)]; Bq+=range(-R,R,4)[int(np.argmax(cc))]
    xf=int((1.6 if n=='old' else .30)*SR); xf=min(xf,A-10); u=np.linspace(0,1,xf)[:,None]; y=x[:Bq].copy(); y[-xf:]=y[-xf:]*np.cos(u*np.pi/2)+x[A-xf:A]*np.sin(u*np.pi/2)
    # 檔尾多留一點，避免編碼的尾巴被吃掉
    y=np.r_[y,x[A:A+SR//2]]; pk=np.abs(y).max(); r=np.sqrt((y**2).mean()); y=y*min(.97/pk,.11/r); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-c:a','libmp3lame','-b:a','112k',f'/home/claude/wx/web/assets/m_{n}.mp3'],input=y.astype(np.float32).tobytes()); OUT[n]=dict(a=round(A/SR,4),b=round(Bq/SR,4))
json.dump(OUT,open('/home/claude/wx/web/assets/music.json','w')); print(OUT)
