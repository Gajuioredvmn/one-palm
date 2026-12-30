"""把遊戲裡真正播的每一句（voice1–4.mp3）聽寫，跟字幕逐字比拼音。python3 audit_v.py i n"""
import json,re,sys,io,os,subprocess,numpy as np,difflib
from pypinyin import lazy_pinyin; from faster_whisper import WhisperModel
A='/home/claude/wx/web/assets/'; V=json.load(open(A+'voice.json')); S={o['w']+'|'+o['t']:o for o in json.load(open('/home/claude/one-palm/dev/voice/script.json'))}
I,N=int(sys.argv[1]),int(sys.argv[2]); raw=[open(A+p,'rb').read() for p in V['parts']]; M=WhisperModel('m/whisper',device='cpu',compute_type='int8',cpu_threads=4)
py=lambda t:lazy_pinyin(re.sub(r'[^\u4e00-\u9fff]','',t)); FN=f'heard_{I}.json'; R=json.load(open(FN)) if os.path.exists(FN) else {}
norm=lambda L:[re.sub(r'^(zh|ch|sh)',lambda m:m.group(1)[0],x).replace('ing','in').replace('eng','en').replace('ang','an') if 0 else x for x in L]
def wav(k):
    p,o,n=V['L'][k][:3]; r=subprocess.run(['ffmpeg','-v','error','-i','pipe:0','-f','f32le','-ac','1','-ar','16000','pipe:1'],input=raw[p][o:o+n],capture_output=True); return np.frombuffer(r.stdout,'f4')
K=[k for i,k in enumerate(V['L']) if i%N==I]
for k in K:
    if k in R: continue
    w,t=k.split('|',1); say=S.get(k,{}).get('say',t); a=wav(k); a=a/max(.05,abs(a).max())*.8; x=np.r_[np.zeros(4000,'f4'),a,np.zeros(8000,'f4')]; A_=py(say); best=(0,'')
    for kw in (dict(beam_size=5,initial_prompt='以下是普通话的武侠剧台词。'),dict(beam_size=5),dict(beam_size=8,initial_prompt='阿掌、何嫂、老赖、大当家、扁担、竹子、馒头、这一掌、八文钱。'),dict(beam_size=5,temperature=.4)):
        s,_=M.transcribe(x,language='zh',condition_on_previous_text=False,**kw); h=''.join(q.text for q in s); r=difflib.SequenceMatcher(None,A_,py(h)).ratio() if A_ else 1
        if r>best[0]: best=(r,h)
        if r>=.999: break
    R[k]=dict(r=round(best[0],3),h=best[1],say=say,d=round(len(a)/16000,2)); json.dump(R,open(FN,'w'),ensure_ascii=False)
print('完',len(K))
