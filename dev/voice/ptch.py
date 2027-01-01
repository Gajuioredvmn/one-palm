import json,soundfile as sf,numpy as np,parselmouth,collections
O=json.load(open('script.json')); D=collections.defaultdict(list)
for o in O:
    x,sr=sf.read(f"wav/{o['id']}.wav"); x=x if x.ndim==1 else x.mean(1); f=parselmouth.Sound(x.astype('f8'),sr).to_pitch(pitch_floor=60,pitch_ceiling=520).selected_array['frequency']; f=f[f>0]; D[o['w']].append((float(np.median(f)) if len(f)>4 else 0,o['id'],o['say'].replace('\n','')[:22],o['sty'][:10]))
json.dump(D,open('ptch.json','w'),ensure_ascii=False)
for w,L in D.items():
    v=np.array([a[0] for a in L if a[0]>0]); m=np.median(v); print(w,len(L),'中位%.0f'%m,'四分位%.0f~%.0f'%tuple(np.percentile(v,[25,75])),'離群:',' '.join('%s(%.0f)'%(a[2],a[0]) for a in sorted(L) if a[0]>0 and (a[0]>m*1.28 or a[0]<m*.74) and not any(k in a[3] for k in('喊','叫','吼','笑','哭','喝')))[:900])
