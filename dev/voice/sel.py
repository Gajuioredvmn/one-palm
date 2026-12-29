import json,re,difflib,shutil,os,numpy as np,soundfile as sf,parselmouth
from scipy.signal import resample_poly; from pypinyin import lazy_pinyin; from faster_whisper import WhisperModel
J=json.load(open('cand.json')); M=WhisperModel('m/whisper',device='cpu',compute_type='int8',cpu_threads=2); py=lambda t: lazy_pinyin(re.sub(r'[^\u4e00-\u9fff]','',t)); RP={}
def feat(f):
    w,sr=sf.read(f); s=parselmouth.Sound(w.astype('f8'),sr); p=s.to_pitch(pitch_floor=60,pitch_ceiling=520).selected_array['frequency']; v=p[p>0]; e=np.sqrt(np.convolve(w**2,np.ones(960)/960,'same')); a=resample_poly(w,1,3).astype('f4'); t=''.join(x.text for x in M.transcribe(np.r_[np.zeros(4000,'f4'),a,np.zeros(6000,'f4')],language='zh',beam_size=3)[0]); at=np.argmax(e>e.max()*.6)/sr; return dict(d=len(w)/sr,p=float(np.median(v)) if len(v)>4 else 0,pm=float(np.percentile(v,90)) if len(v)>4 else 0,l=float(e.max()),vo=len(v)/max(1,len(p)),t=t.strip(),at=at)
for j in J:
    k=j.get('kind'); B=[]
    for i in range(-1,j['n']):
        f=f"wav/{j['id']}.wav" if i<0 else f"cand/{j['id']}_{i}.wav"
        if not os.path.exists(f): continue
        h=feat(f); A=py(j['org']); q=py(h['t'])
        if k=='roar': ok=all(x in('a','ya','wa','ha','la','o') for x in q); s=(1 if ok else -.5)+min(h['d'],1.9)*.9-max(0,h['d']-2.6)*1.0+min(h['pm'],330)/330+h['l']*1.2+h['vo']*.4
        elif k in('hit','hurt'): ok=any(x in('he','ha','hei','a','hai','ei','e','heng','o','wu') for x in q) or not q; s=(.8 if ok else 0)-abs(h['d']-.45)*1.6+min(h['pm'],260)/260*(1 if k=='hit' else .7)+h['l']*1.2-h['at']*1.5
        elif k=='call': s=min(h['d'],1.1)+min(h['pm'],300)/300+h['l']-max(0,h['d']-1.6)
        else:
            if j['w'] not in RP: a,sr=sf.read(next(x for x in (f"ref/{j['w']}_{z}.wav" for z in('v','ok','1')) if os.path.exists(x))); pp=parselmouth.Sound(a.astype('f8'),sr).to_pitch(pitch_floor=60,pitch_ceiling=520).selected_array['frequency']; RP[j['w']]=float(np.median(pp[pp>0]))
            r=difflib.SequenceMatcher(None,A,q).ratio(); pr=h['p']/RP[j['w']] if h['p'] else 1; cps=len(A)/h['d']; s=r*3-max(0,pr-1.35)*1.5-max(0,.75-pr)*2-max(0,1.6-cps)*.4-max(0,cps-7)*.4
        B.append((s,i,h))
    B.sort(key=lambda x:-x[0]); b=B[0]; print(j['w'],j['org'],'→ 選',b[1],'%.2f'%b[0],{x:(round(y,2) if isinstance(y,float) else y) for x,y in b[2].items()},'｜原本 %.2f'%next((x[0] for x in B if x[1]<0),0))
    if b[1]>=0: shutil.copy(f"wav/{j['id']}.wav",f"old_{j['id']}.wav"); shutil.copy(f"cand/{j['id']}_{b[1]}.wav",f"wav/{j['id']}.wav"); os.utime(f"wav/{j['id']}.wav")
