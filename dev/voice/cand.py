"""短喊聲和沒念好的句子：多錄幾次，之後挑最好的"""
from tts import *; from cast import C; import json,re,sys
os.makedirs('cand',exist_ok=True); O=json.load(open('script.json')); BY={(o['w'],o['t']):o for o in O}
def ref(k):
    for q in ('v','ok','1'):
        if os.path.exists(f'ref/{k}_{q}.wav'): return f'ref/{k}_{q}.wav'
def trim(w,sr):
    e=np.convolve(np.abs(w),np.ones(480)/480,'same'); k=np.where(e>max(.004,e.max()*.03))[0]; return w[max(0,k[0]-int(.03*sr)):min(len(w),k[-1]+int(.10*sr))] if len(k) else w
J=json.load(open('cand.json')); m=q8(load(),'fbgemm'); slim(); n=0
for j in J:
    for k in range(j['n']):
        f=f"cand/{j['id']}_{k}.wav"
        if os.path.exists(f): continue
        t=j['say'][k%len(j['say'])]; L=len(re.sub(r'[^\u4e00-\u9fff]','',t)); w,sr,s=gen(m,f"({j['sty'][k%len(j['sty'])]}){t}",seed=9000+k*37+n,ref=ref(j['w']),steps=8,retry_badcase=False,max_len=max(j.get('ml',50),int(L*7+40))); w=trim(w,sr); sf.write(f,w,sr); n+=1
    slim(); print(j['w'],j['say'][0],j['n'],flush=True)
print('候選全部完',flush=True)
