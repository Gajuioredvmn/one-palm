from nref import *; import json,re,glob
O=[o for o in json.load(open('script.json')) if o['w']=='旁白']; os.makedirs('ntest',exist_ok=True)
for o in O[::12]:
    a,sr=sf.read('wav/%s.wav'%o['id']); print('舊',o['say'][:12],'%.1f秒'%(len(a)/sr),'音高%.0f 起伏%.1f 標準差%.1f'%st(a if a.ndim==1 else a.mean(1),sr),flush=True)
for r in ('2_1','2_2','1_2','0_2'):
    for j,o in enumerate(O[::12]):
        L=len(re.sub(r'[^\u4e00-\u9fff]','',o['say'])); w,sr,t=gen(m,f"(平静、缓慢、低沉，像纪录片旁白，没有情绪起伏){o['say']}",seed=900+j,ref=f'nref/{r}.wav',steps=10,cfg=1.8,retry_badcase=False,max_len=max(60,int(L*8+45))); sf.write(f'ntest/{r}_{j}.wav',w,sr); print(r,o['say'][:12],'%.1f秒 每秒%.1f字'%(len(w)/sr,L/(len(w)/sr)),'音高%.0f 起伏%.1f 標準差%.1f'%st(w,sr),flush=True)
