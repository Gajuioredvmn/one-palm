import json,os,sys,numpy as np,soundfile as sf,parselmouth,collections
S=json.load(open('script.json')); D=collections.defaultdict(list)
for o in S:
    f=f"wav/{o['id']}.wav"
    if not os.path.exists(f): D[o['w']].append((0,0,o['t'])); continue
    w,sr=sf.read(f); p=parselmouth.Sound(w.astype('f8'),sr).to_pitch(pitch_floor=60,pitch_ceiling=520).selected_array['frequency']; p=p[p>0]; D[o['w']].append((float(np.median(p)) if len(p)>4 else 0,len(w)/sr,o['t']))
for k,v in sorted(D.items(),key=lambda x:-np.median([a for a,_,_ in x[1] if a] or [0])): a=[x for x,_,_ in v if x]; print(k,len(v),'中位 %.0f'%np.median(a) if a else '', '範圍 %.0f–%.0f'%(min(a),max(a)) if a else '','缺',sum(1 for x in v if not x[1]))
for n in sys.argv[1:]: print(n,[(round(a),t) for a,_,t in D[n]])
