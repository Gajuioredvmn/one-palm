"""把一句一句的錄音整理好接成幾個檔：python packv.py → web/assets/voice*.mp3、voice.json"""
import json,os,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfiltfilt
O=json.load(open('script.json')); OUT='/home/claude/wx/web/assets/'; os.makedirs('mp3',exist_ok=True); L={}; blobs=[b'']; parts=0; secs=0; LIM=1_600_000; miss=[]
sos=butter(2,75,'hp',fs=48000,output='sos')
SRC=open('/home/claude/wx/js/story.js').read(); PS=lambda o:(lambda i:i if i>=0 else SRC.find('function* s1'))(SRC.find(o['t'].replace('\n','\\n'))); O.sort(key=PS)   # 照劇情先後排，開頭的先載到
for o in O:
    f=f"wav/{o['id']}.wav"
    if not os.path.exists(f): miss.append(o['t']); continue
    m=f"mp3/{o['id']}.mp3"; e=f"mp3/{o['id']}.json"
    if not os.path.exists(m) or os.path.getmtime(m)<os.path.getmtime(f):
        w,sr=sf.read(f); w=w if w.ndim==1 else w.mean(1); w=sosfiltfilt(sos,w); fr=max(1,len(w)//960); r=np.sqrt(np.array([np.mean(w[i*960:i*960+960]**2) for i in range(fr)])+1e-12); act=r[r>r.max()*.12]; lv=np.sqrt(np.mean(act**2)); loud=any(k in o['sty'] for k in('喊','叫','吼','大笑','喝')); g=(.155 if loud else .115)/max(lv,1e-4); w=w*g; pk=np.abs(w).max(); w=np.tanh(w*1.0/.9)*.9 if pk>.9 else w; n=int(.012*sr); w[:n]*=np.linspace(0,1,n); n=int(.05*sr); w[-n:]*=np.linspace(1,0,n); sf.write('tmp.wav',w,sr); subprocess.run(['ffmpeg','-y','-loglevel','error','-i','tmp.wav','-ac','1','-ar','44100','-c:a','libmp3lame','-b:a','64k','-write_xing','0','-id3v2_version','0',m],check=True)
        k=int(sr/20); ev=[float(np.sqrt(np.mean(w[i:i+k]**2)+1e-12)) for i in range(0,len(w),k)]; mx=np.percentile(ev,95)+1e-6; json.dump([round(len(w)/sr,3),''.join(chr(48+int(min(40,40*v/mx))) for v in ev)],open(e,'w'))
    d,ev=json.load(open(e)); b=open(m,'rb').read()
    if len(blobs[-1])+len(b)>LIM: blobs.append(b'')
    L[o['w']+'|'+o['t']]=[len(blobs)-1,len(blobs[-1]),len(b),d,ev]; blobs[-1]+=b; secs+=d
for i,b in enumerate(blobs): open(OUT+f'voice{i+1}.mp3','wb').write(b)
json.dump(dict(parts=[f'voice{i+1}.mp3' for i in range(len(blobs))],L=L),open(OUT+'voice.json','w'),ensure_ascii=False,separators=(',',':')); print(len(L),'句',round(secs),'秒',round(sum(map(len,blobs))/1e6,2),'MB',len(blobs),'檔','缺',len(miss),miss[:6])
