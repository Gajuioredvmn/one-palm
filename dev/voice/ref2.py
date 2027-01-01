from tts import *; from cast import C; import parselmouth,re
N={'旁白':'五十多岁的男性，男中音，低沉、平稳、有故事感的说书老先生，说话慢','老賴':'三十五岁的男性，男声，嗓门大，热闹逗趣，爱吹牛，讲话快','阿土':'二十五岁的男性，年轻男声，带一点鼻音，懒散，说话欠揍，爱嘲笑人','大當家':'四十五岁的男性，男低音，声音非常低沉粗厚，说话很慢，冷静，有压迫感','二當家':'四十岁的男性，粗哑的男声，喝醉了，讲话含糊拖长','快刀':'三十岁的男性，低沉冷淡的男声，咬字利落','棍手':'四十岁的男性，浑厚的男中音，傲慢','拳師':'二十八岁的男性，有精神的男声，好斗，挑衅','摔跤的':C['摔跤的'][0].replace('四十岁的','四十岁的男性，')}
m=None
def pit(w,sr): p=parselmouth.Sound(w.astype('f8'),sr).to_pitch(pitch_floor=60,pitch_ceiling=500).selected_array['frequency']; p=p[p>0]; return np.median(p) if len(p) else 0
for k,d in N.items():
    _,t,r=C[k]; f=f'ref/{k}_ok.wav'
    if os.path.exists(f): continue
    best=None
    for sd in (3,4,5,6):
        m=m or load(); w,sr,s=gen(m,f'({d}){t}',seed=sd*7,steps=8,retry_badcase=False); x=pit(w,sr); cps=len(re.sub(r'[，。！？…—、]','',t))/(len(w)/sr); print(k,sd,'%.1f秒'%(len(w)/sr),'音高 %.0f'%x,r,'字/秒 %.1f'%cps,'花%.0f秒'%s,flush=True); bad=max(0,r[0]-x)+max(0,x-r[1])+(30 if not 2.2<cps<7 else 0)
        if best is None or bad<best[0]: best=(bad,w)
        if bad==0: break
    sf.write(f,best[1],sr)
print('完',flush=True)
