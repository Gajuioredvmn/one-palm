"""重錄的每一版聽寫 3 次，挑最準的"""
import json,re,sys,os,glob,numpy as np,difflib,soundfile as sf
from pypinyin import lazy_pinyin; from faster_whisper import WhisperModel; from scipy.signal import resample_poly
O={o['id']:o for o in json.load(open('script.json'))}; M=WhisperModel('m/whisper',device='cpu',compute_type='int8',cpu_threads=4); FN='pick2.json'; R=json.load(open(FN)) if os.path.exists(FN) else {}
py=lambda t:lazy_pinyin(re.sub(r'[^\u4e00-\u9fff]','',t))
old={}
for i in json.load(open('redo_ids.json')):
    A_=py(O[i]['say'])
    for f in ['wav/%s.wav'%i]+sorted(glob.glob(f'cand2/{i}_*.wav')):
        if f in R: continue
        w,sr=sf.read(f); w=w if w.ndim==1 else w.mean(1); a=resample_poly(w,16000,sr).astype('f4'); a=a/max(.05,abs(a).max())*.8; x=np.r_[np.zeros(4000,'f4'),a,np.zeros(8000,'f4')]; hs=[]
        for kw in (dict(beam_size=5,initial_prompt='以下是普通话的武侠剧台词。'),dict(beam_size=5),dict(beam_size=8,initial_prompt='阿掌、何嫂、老赖、大当家、扁担、竹子、馒头、这一掌、八文钱。')):
            s,_=M.transcribe(x,language='zh',condition_on_previous_text=False,**kw); s=list(s); h=''.join(q.text for q in s); lp=np.mean([q.avg_logprob for q in s]) if s else -3; hs.append((round(difflib.SequenceMatcher(None,A_,py(h)).ratio(),3),h,round(float(lp),2)))
        R[f]=dict(m=round(float(np.mean([h[0] for h in hs])),3),x=max(h[0] for h in hs),h=[h[1] for h in hs],lp=round(float(np.mean([h[2] for h in hs])),2),d=round(len(a)/16000,2)); json.dump(R,open(FN,'w'),ensure_ascii=False)
for i in json.load(open('redo_ids.json')):
    fs=[f for f in R if f"/{i}." in f or f"/{i}_" in f]; fs.sort(key=lambda f:-(R[f]['m']+.08*R[f]['lp'])); print(O[i]['w'],O[i]['say'],'舊%.2f'%R[f'wav/{i}.wav']['m'],'→',fs[0].split('_')[-1],'%.2f'%R[fs[0]]['m'],R[fs[0]]['d'],R[fs[0]]['h'][0],'|',' '.join('%s:%.2f'%(f.split('_')[-1][:1],R[f]['m']) for f in fs[1:4]))
