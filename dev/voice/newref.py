"""重新挑嗓子：只要真的像男人的。python newref.py → ref/{誰}_v.wav（低沉、粗啞）"""
from tts import *; import parselmouth,json
from parselmouth.praat import call
m=q8(load(),'fbgemm'); slim()
def st(w,sr):
    s=parselmouth.Sound(w.astype('f8'),sr); p=s.to_pitch(pitch_floor=55,pitch_ceiling=500).selected_array['frequency']; p=p[p>0]; f=s.to_formant_burg(maximum_formant=5000); F=[f.get_value_at_time(k,t) for k in (2,3) for t in np.arange(.1,len(w)/sr,.05)]; F=np.array([x for x in F if x==x]); return (float(np.median(p)) if len(p)>4 else 0,float(np.percentile(p,90)) if len(p)>4 else 0,float(np.median(F)) if len(F) else 0)
J={'壯漢':(['三十五岁的壮汉，男低音，声音又厚又粗，憨，凶','四十岁的大块头男人，非常低沉粗厚的嗓子，说话慢'],'小不点，回去砍竹子！别挡路。',(80,150))}
import shutil
for k,(D,t,r) in J.items():
    L=[]
    for i,d in enumerate(D*2):
        w,sr,s=gen(m,f'({d}){t}',seed=311+i*17,steps=8,retry_badcase=False,max_len=200); a,b,f=st(w,sr); bad=max(0,r[0]-a)+max(0,a-r[1])+max(0,b-r[1]*1.45)*.5+(40 if not 1.5<len(w)/sr<9 else 0); print(k,i,'音高%.0f 高點%.0f 共振%.0f %.1f秒 壞%.0f 花%.0f'%(a,b,f,len(w)/sr,bad,s),flush=True); sf.write(f'cand3/{k}_{i}.wav',w,sr); L.append((bad,f,i)); slim()
        if sum(1 for x in L if x[0]==0)>=1: break
    L.sort(); i=L[0][2]; shutil.copy(f'cand3/{k}_{i}.wav',f'ref/{k}_v.wav'); print('選',k,i,L[:3],flush=True)
