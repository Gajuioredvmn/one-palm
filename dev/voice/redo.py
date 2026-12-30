from tts import *; from cast import C; import json,re,parselmouth
os.makedirs('cand2',exist_ok=True); m=q8(load(),'fbgemm'); slim(); O={o['id']:o for o in json.load(open('script.json'))}; R=json.load(open('redo_ids.json'))
def trim(w,sr):
    e=np.convolve(np.abs(w),np.ones(480)/480,'same'); k=np.where(e>max(.004,e.max()*.03))[0]; return w[max(0,k[0]-int(.03*sr)):min(len(w),k[-1]+int(.14*sr))] if len(k) else w
def ref(k):
    for q in ('v','ok','1'):
        f=f'ref/{k}_{q}.wav'
        if os.path.exists(f): return f
for sd in range(1,7):
    for n,i in enumerate(R):
        o=O[i]; f=f'cand2/{i}_{sd}.wav'
        if os.path.exists(f): continue
        L=len(re.sub(r'[^\u4e00-\u9fff]','',o['say'])); sty=o['sty']+('，咬字清楚' if sd%2 else ''); say=o['say'] if sd<4 else re.sub(r'……','，',o['say']); w,sr,s=gen(m,f"({sty}){say}",seed=7000+sd*131+n,ref=ref(o['w']),steps=8,retry_badcase=False,max_len=max(60,int(L*7+45))); w=trim(w,sr); sf.write(f,w,sr); print(sd,n,o['w'],o['t'][:12],'%.1f秒 花%.0f'%(len(w)/sr,s),flush=True)
    slim()
print('全部完',flush=True)
