"""WORLD：把嗓子壓低變粗（音高 × k、共振 × fr），語調照舊。python wlow.py"""
import json,os,sys,numpy as np,soundfile as sf,pyworld as pw
from scipy.signal import resample_poly
def low(src,dst,k,fr,rng=1.0,rough=0.0,br=1.0):
    x,sr=sf.read(src); x=x if x.ndim==1 else x.mean(1); x=x.astype('f8'); f0,t=pw.harvest(x,sr,f0_floor=70,f0_ceil=620,frame_period=4); f0=pw.stonemask(x,f0,t,sr); sp=pw.cheaptrick(x,f0,t,sr); ap=pw.d4c(x,f0,t,sr)
    v=f0>0; md=np.exp(np.median(np.log(f0[v]))) if v.any() else 1; g=np.where(v,np.exp((np.log(np.maximum(f0,1))-np.log(md))*rng)*md*k,0)
    if rough: r=np.random.default_rng(3); g=np.where(v,g*(1+rough*np.convolve(r.normal(size=len(g)),np.ones(3)/3,'same')),0)
    n=sp.shape[1]; q=np.clip(np.arange(n)/fr,0,n-1); i=q.astype(int); u=q-i; j=np.minimum(i+1,n-1); W=lambda A:A[:,i]*(1-u)+A[:,j]*u; s2=np.exp(W(np.log(sp+1e-16))); a2=np.clip(W(ap)*br,0,1); y=pw.synthesize(np.ascontiguousarray(g),np.ascontiguousarray(s2),np.ascontiguousarray(a2),sr,4); m=min(len(x),len(y)); y=y[:m]; y*=np.sqrt(np.mean(x[:m]**2)/(np.mean(y**2)+1e-12)); sf.write(dst,y.astype('f4'),sr); return md,md*k
if __name__=='__main__':
    P={'說書的':(.56,.86,.95),'壯漢':(.56,.84,.9),'阿土':(.72,.92,1),'村長':(.72,.92,1)}; O=json.load(open('script.json')); os.makedirs('wav_old',exist_ok=True)
    for w,(k,fr,rg) in P.items():
        if w in('說書的','壯漢'): src='ref/%s_1.wav'%w; print('ref',w,[round(v) for v in low(src,'ref/%s_v.wav'%w,k,fr,rg)])
        else:
            r=next(q for q in ('ok','1') if os.path.exists(f'ref/{w}_{q}.wav')); print('ref',w,[round(v) for v in low(f'ref/{w}_{r}.wav',f'ref/{w}_v.wav',k,fr,rg)])
        L=[]
        for o in O:
            if o['w']!=w: continue
            f=f"wav/{o['id']}.wav"; b=f"wav_old/{o['id']}.wav"
            if not os.path.exists(b):
                if not os.path.exists(f): continue
                os.rename(f,b)
            L.append(low(b,f,k,fr,rg)[1])
        print(w,len(L),'中位 %.0f'%np.median(L),'%.0f–%.0f'%(min(L),max(L)))
