from tts import *; import parselmouth
m=q8(load(),'fbgemm'); slim(); os.makedirs('nref',exist_ok=True)
T='那年他八岁。山贼来收粮，全村没有人敢出声。他捡到半张纸，上面画着一只手掌。后来的十年，他每天都去竹林。'
D=['五十岁的男性，低沉、平静的旁白，语速缓慢，语气平淡克制，没有情绪起伏，像纪录片旁白','六十岁的男性，声音低沉沙哑，安静地回忆往事，语速很慢，音量不大，语气平稳','四十五岁的男性，磁性低音，纪录片解说，沉稳、冷静、不带感情，慢速','五十五岁的男性，深夜电台主持人，声音很低很轻，慢慢说，平静','六十多岁的老人，低声讲一件很久以前的事，平静、缓慢、不激动']
def st(w,sr):
    p=parselmouth.Sound(w.astype('f8'),sr); f=p.to_pitch(pitch_floor=55,pitch_ceiling=400).selected_array['frequency']; f=f[f>0]
    if len(f)<5: return 85.,9.,9.
    s=12*np.log2(f/np.median(f)); e=np.abs(w); return np.median(f),np.percentile(s,90)-np.percentile(s,10),np.std(s)
if __name__=='__main__':
    a,sr=sf.read('ref/旁白_ok.wav' if os.path.exists('ref/旁白_ok.wav') else 'ref/旁白_1.wav'); print('舊參考 音高%.0f 起伏%.1f 標準差%.1f'%st(a if a.ndim==1 else a.mean(1),sr),flush=True)
    for i,d in enumerate(D):
        for s in (1,2):
            w,sr,t=gen(m,f'({d}){T}',seed=500+i*10+s,steps=10,retry_badcase=False); sf.write(f'nref/{i}_{s}.wav',w,sr); q=st(w,sr); print(i,s,'%.1f秒 每秒%.1f字 音高%.0f 起伏%.1f 標準差%.1f'%(len(w)/sr,46/(len(w)/sr),*q),flush=True)
