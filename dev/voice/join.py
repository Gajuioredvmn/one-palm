import soundfile as sf,numpy as np
a,sr=sf.read('wav/41ea7eb37e.wav'); b,_=sf.read('wav/f31a8bab5d.wav'); e=np.convolve(np.abs(a),np.ones(960)/960,'same'); t=e>e.max()*.05
g=[];s=None
for i in range(0,len(a),240):
    if not t[i]: s=i if s is None else s
    else:
        if s is not None and i-s>sr*.06: g.append((s/sr,i/sr))
        s=None
print(len(a)/sr,g,len(b)/sr); c=int((g[-1][1]-.03)*sr); x=a[c:]; r=lambda v:np.sqrt(np.mean(v[np.abs(v)>.02]**2)); x=x*r(b)/r(x); o=np.concatenate([x,np.zeros(int(.22*sr)),b]); sf.write('c1/j.wav',o,sr); print(len(o)/sr)
