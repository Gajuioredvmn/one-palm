from tts import *; import json,re,parselmouth
O=json.load(open('script.json')); m=q8(load(),'fbgemm'); slim()
def pit(w,sr):
    p=parselmouth.Sound(w.astype('f8'),sr).to_pitch(pitch_floor=60,pitch_ceiling=520).selected_array['frequency']; p=p[p>0]; return float(np.median(p)) if len(p)>4 else 0
def trim(w,sr):
    e=np.convolve(np.abs(w),np.ones(480)/480,'same'); k=np.where(e>max(.004,e.max()*.03))[0]; return w[max(0,k[0]-int(.03*sr)):min(len(w),k[-1]+int(.10*sr))] if len(k) else w
def ref(k):
    for q in ('v','ok','1'):
        if os.path.exists(f'ref/{k}_{q}.wav'): return f'ref/{k}_{q}.wav'
W=[('旁白',s,149) for s in('他看着自己的手。','画着一只手掌。','石头是从下面','那天，掉了几片','胖子跺一脚','八岁。打不动','刀快，是因为','眼前一黑')]+[('村長','没事，去吧',185),('老人','你一直看我的手',80),('何嫂','付了茶钱',205),('快刀','二当家，就是这个',175)]
for w,s,T in W:
    for o in O:
        if o['w']==w and o['say'].startswith(s):
            best=None; L=len(re.sub(r'[^\u4e00-\u9fff]','',o['say']))
            for k in range(5):
                x,sr,_=gen(m,f"({o['sty']}){o['say']}",seed=5000+k*91,ref=ref(w),steps=8,retry_badcase=False,max_len=max(60,int(L*7+45))); x=trim(x,sr); p=pit(x,sr); cps=L/(len(x)/sr); b=abs(np.log(max(p,40)/T))+(0 if 1.6<cps<7.5 else 1)
                if best is None or b<best[0]: best=(b,x,p,k)
                if b<.13: break
            sf.write(f"wav/{o['id']}.wav",best[1],sr); print(w,o['say'][:14],'%.0f'%best[2],'差%.2f'%best[0],'第',best[3],flush=True)
    slim()
print('好',flush=True)
