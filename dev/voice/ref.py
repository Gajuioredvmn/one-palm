from tts import *; from cast import C; import parselmouth
os.makedirs('ref',exist_ok=True); m=None
for sd in (1,):
    for i,(k,(d,t,r)) in enumerate(C.items()):
        f=f'ref/{k}_{sd}.wav'
        if os.path.exists(f): continue
        m=m or load(); w,sr,s=gen(m,f'({d}){t}',seed=sd*10+i,steps=8); sf.write(f,w,sr); p=parselmouth.Sound(w.astype('f8'),sr).to_pitch(pitch_floor=60,pitch_ceiling=500).selected_array['frequency']; p=p[p>0]; print(k,sd,'%.1f秒'%(len(w)/sr),'音高中位 %.0f'%(np.median(p) if len(p) else 0),r,'字/秒 %.1f'%(len(t)/(len(w)/sr)),'花%.0f秒'%s,flush=True)
print('完')
