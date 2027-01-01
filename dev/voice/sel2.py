import json,re,os,numpy as np,soundfile as sf,parselmouth
J=json.load(open('cand.json'))
for j in J:
    if j['org'] in('喝！','哈！','嘿！','呃！','啊！','站住！','啊——！','手酸。','是脚。','起——！','哈！来。朝这里打。'):
        print(j['w'],j['org'],j['id'])
        for i in range(j['n']):
            f=f"cand/{j['id']}_{i}.wav"; w,sr=sf.read(f); p=parselmouth.Sound(w.astype('f8'),sr).to_pitch(pitch_floor=60,pitch_ceiling=520).selected_array['frequency']; v=p[p>0]; e=np.sqrt(np.convolve(w**2,np.ones(960)/960,'same')); on=e>e.max()*.2; k=np.where(on)[0]; S=np.abs(np.fft.rfft(w)); fr=np.fft.rfftfreq(len(w),1/sr); hf=S[(fr>3000)].sum()/S.sum()
            print('  ',i,j['say'][i%len(j['say'])],'長%.2f 響段%.2f 高%.0f~%.0f 大%.2f 有聲%.2f 高頻%.2f'%(len(w)/sr,(k[-1]-k[0])/sr,np.median(v) if len(v) else 0,np.percentile(v,90) if len(v) else 0,e.max(),len(v)/len(p),hf))
