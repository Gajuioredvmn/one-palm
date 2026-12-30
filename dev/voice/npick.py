"""旁白：先照平穩排序，再聽寫，第一個聽得對的就用"""
import json,re,sys,os,glob,numpy as np,difflib,soundfile as sf,shutil
from pypinyin import lazy_pinyin; from faster_whisper import WhisperModel; from scipy.signal import resample_poly
O=[o for o in json.load(open('script.json')) if o['w']=='旁白' or o['t']=='要看腳。' or o['say'].startswith('五担')]; Me=json.load(open('ncand/m.json')); W=WhisperModel('m/whisper',device='cpu',compute_type='int8',cpu_threads=2); FN='npick.json'; R=json.load(open(FN)) if os.path.exists(FN) else {}
py=lambda t:lazy_pinyin(re.sub(r'[^\u4e00-\u9fff]','',t)); out=[]
for o in O:
    fs=sorted(glob.glob(f"ncand/{o['id']}_*.wav"),key=lambda f:Me.get(f,[99])[0]); A_=py(o['say']); best=None
    for f in fs:
        if f not in R:
            w,sr=sf.read(f); a=resample_poly(w,16000,sr).astype('f4'); a=a/max(.05,abs(a).max())*.8; x=np.r_[np.zeros(4000,'f4'),a,np.zeros(8000,'f4')]; hs=[]
            for kw in (dict(beam_size=5,initial_prompt='以下是普通话的武侠剧台词。'),dict(beam_size=5)):
                s,_=W.transcribe(x,language='zh',condition_on_previous_text=False,**kw); h=''.join(q.text for q in s); hs.append((round(difflib.SequenceMatcher(None,A_,py(h)).ratio(),3),h))
                if hs[-1][0]>=.95: break
            R[f]=max(hs); json.dump(R,open(FN,'w'),ensure_ascii=False)
        sc=Me[f][0]+max(0,.96-R[f][0])*25
        if best is None or sc<best[0]: best=(sc,f)
        if R[f][0]>=.9 and Me[f][0]<2.5: break
    out.append((o['id'],best[1],best[0])); print(o['say'][:16],best[1][-5],'%.1f'%best[0],Me[best[1]],R[best[1]],flush=True)
json.dump(out,open('npick_out.json','w'))
