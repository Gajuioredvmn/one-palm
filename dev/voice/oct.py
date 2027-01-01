import json,soundfile as sf,numpy as np,parselmouth
O=json.load(open('script.json'))
for w in ('瘦猴','阿土','何嫂','阿桃','二當家','壯漢','村長','老賴','阿掌'):
    r=[];fm=[];p5=[]
    for o in [o for o in O if o['w']==w][:9]:
        x,sr=sf.read(f"wav/{o['id']}.wav"); s=parselmouth.Sound(x.astype('f8'),sr); P=s.to_pitch(pitch_floor=60,pitch_ceiling=520); f=P.selected_array['frequency']; F=s.to_formant_burg(maximum_formant=5500)
        for t,q in zip(P.xs(),f):
            if q<=0: continue
            a=int((t-.03)*sr); g=x[max(0,a):a+int(.06*sr)]
            if len(g)<int(.06*sr): continue
            S=np.abs(np.fft.rfft(g*np.hanning(len(g)),1<<15)); h=lambda z: S[int((z-12)/sr*(1<<15)):int((z+12)/sr*(1<<15))+1].max(); r.append(h(q/2)/ (h(q)+1e-9)); fm.append([F.get_value_at_time(k,t) for k in(1,2,3,4)]); p5.append(q)
    fm=np.array(fm); print(w,'音高中位 %.0f'%np.median(p5),'半頻能量比 %.2f'%np.median(r),'共振峰',np.nanmedian(fm,0).round())
