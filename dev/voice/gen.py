from tts import *; from cast import C; import json,re,parselmouth
os.makedirs('wav',exist_ok=True); m=q8(load(),'fbgemm'); slim(); O=json.load(open('script.json'))
def pit(w,sr):
    p=parselmouth.Sound(w.astype('f8'),sr).to_pitch(pitch_floor=60,pitch_ceiling=520).selected_array['frequency']; p=p[p>0]; return float(np.median(p)) if len(p)>4 else 0
def trim(w,sr):
    e=np.convolve(np.abs(w),np.ones(480)/480,'same'); k=np.where(e>max(.004,e.max()*.03))[0]; return w[max(0,k[0]-int(.03*sr)):min(len(w),k[-1]+int(.10*sr))] if len(k) else w
for k,D,t in (('老賴',['三十五岁的男性，男中音，声音厚实有点沙哑，语气轻松，爱开玩笑的挑夫，正常音高','三十八岁的男性，沙哑低沉的男声，像市井挑夫，讲话轻松带笑意','四十岁的男性，低沉的男中音，幽默，讲话不快不慢'],'这条路我挑了二十年，闭着眼睛都会走。'),('拳師',['二十八岁的男性，低沉结实的男声，自信，慢慢挑衅','三十岁的男性，男中音，冷静，自信'],'来，让你先打。一掌，对不对？')):
    f=f'ref/{k}_v.wav'
    if os.path.exists(f): continue
    best=None
    for i,d in enumerate(D*2):
        w,sr,s=gen(m,f'({d}){t}',seed=31+i,steps=8,retry_badcase=False); x=pit(w,sr); r=(95,200); bad=max(0,r[0]-x)+max(0,x-r[1]); print('聲音',k,i,'%.0f'%x,'%.1f秒'%(len(w)/sr),flush=True)
        if best is None or bad<best[0]: best=(bad,w)
        if bad==0: break
    sf.write(f,best[1],sr)
def ref(k):
    for q in ('v','ok','1'):
        f=f'ref/{k}_{q}.wav'
        if os.path.exists(f): return f
SO=int(open('seed').read()) if os.path.exists('seed') else 0; RP={}; T0=time.time(); tot=0
for n,o in enumerate(O):
    f=f"wav/{o['id']}.wav"
    if os.path.exists(f): continue
    k=o['w']; R=ref(k); L=len(re.sub(r'[^\u4e00-\u9fff]','',o['say'])); best=None
    if k not in RP: a,s0=sf.read(R); RP[k]=pit(a,s0)
    for sd in (1,2,3):
        w,sr,s=gen(m,f"({o['sty']}){o['say']}",seed=(sd+SO)*100+n,ref=R,steps=8,retry_badcase=False,max_len=max(60,int(L*7+45))); w=trim(w,sr); d=len(w)/sr; x=pit(w,sr); cps=L/max(.1,d); loud=any(q in o['sty'] for q in('喊','叫','吼','大笑','喝','哭')); pr=x/max(1,RP[k]) if x else 1; bad=(0 if .9<cps<8.5 else 2)+max(0,pr-(1.5 if k in ('瘦猴','說書的','壯漢') and loud else 1.28 if k in ('瘦猴','說書的','壯漢') else 1.95 if loud else 1.42))+max(0,.62-pr)+(1 if np.abs(w).max()<.03 else 0)
        if best is None or bad<best[0]: best=(bad,w,d,x)
        if bad==0: break
    slim(); sf.write(f,best[1],sr); tot+=best[2]; print(n,k,o['t'][:14],'%.1f秒 音高%.0f/%.0f 壞%.1f 試%d 花%.0f  累計%.0f秒/%.0f分'%(best[2],best[3],RP[k],best[0],sd,s,tot,(time.time()-T0)/60),flush=True)
print('全部完',flush=True)
