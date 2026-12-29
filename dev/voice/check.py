"""聽一遍：每句轉成文字，用拼音比對有沒有念錯、漏字；音高差太多的也抓出來 → redo.json"""
import json,os,re,sys,numpy as np,soundfile as sf,difflib,parselmouth
from scipy.signal import resample_poly; from pypinyin import lazy_pinyin; from faster_whisper import WhisperModel
O=json.load(open('script.json')); R=json.load(open('heard.json')) if os.path.exists('heard.json') else {}
M=WhisperModel('m/whisper',device='cpu',compute_type='int8',cpu_threads=2)
def pit(w,sr):
    p=parselmouth.Sound(w.astype('f8'),sr).to_pitch(pitch_floor=60,pitch_ceiling=520).selected_array['frequency']; p=p[p>0]; return float(np.median(p)) if len(p)>4 else 0
def py(t): return lazy_pinyin(re.sub(r'[^\u4e00-\u9fff]','',t))
def ref(k):
    for q in ('v','ok','1'):
        if os.path.exists(f'ref/{k}_{q}.wav'): return f'ref/{k}_{q}.wav'
RP={}; bad=[]
for o in O:
    f=f"wav/{o['id']}.wav"
    if not os.path.exists(f): continue
    mt=os.path.getmtime(f); h=R.get(o['id'])
    if not h or h['mt']!=mt:
        w,sr=sf.read(f); a=resample_poly(w,1,3).astype('f4'); s,_=M.transcribe(np.r_[np.zeros(4000,'f4'),a,np.zeros(6000,'f4')],language='zh',beam_size=3,initial_prompt='以下是普通话的武侠剧台词。'); t=''.join(x.text for x in s); h=R[o['id']]=dict(mt=mt,t=t,p=pit(w,sr),d=len(w)/sr); json.dump(R,open('heard.json','w'),ensure_ascii=False)
    k=o['w']
    if k not in RP: a,s0=sf.read(ref(k)); RP[k]=pit(a,s0)
    A,B=py(o['say']),py(h['t']); r=difflib.SequenceMatcher(None,A,B).ratio() if A else 1; loud=any(q in o['sty'] for q in('喊','叫','吼','大笑','喝','哭')); pr=h['p']/max(1,RP[k]) if h['p'] else 1; lim=1.95 if loud else 1.5; cps=len(A)/max(.1,h['d']); why=[]
    if len(A)>3 and r<.62: why.append('字%.2f'%r)
    if pr>lim or pr<.6: why.append('高%.2f'%pr)
    if len(A)>2 and (cps<1.3 or cps>8.5): why.append('速%.1f'%cps)
    if why: bad.append(dict(id=o['id'],w=k,say=o['say'],heard=h['t'],why=why))
json.dump(bad,open('redo.json','w'),ensure_ascii=False,indent=0); print('聽過',len(R),'要重錄',len(bad))
for b in bad: print(b['w'],b['say'],'→',b['heard'],b['why'])
