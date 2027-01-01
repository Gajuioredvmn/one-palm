import json,shutil,os,numpy as np,soundfile as sf,parselmouth
from parselmouth.praat import call
J={(j['w'],j['org']):j for j in json.load(open('cand.json'))}
for w,t,i,p in (('阿掌','喝！',4,238),('阿掌','哈！',0,235),('阿掌','嘿！',2,232),('阿掌','啊——！',6,262),('阿掌','呃！',0,None),('阿掌','啊！',4,None),('瘦猴','站住！',2,None),('老人','手酸。',0,None),('老人','是脚。',2,None),('老賴','起——！',0,None)):
    j=J[(w,t)]; x,sr=sf.read(f"cand/{j['id']}_{i}.wav"); x=x if x.ndim==1 else x.mean(1)
    if p: s=call(parselmouth.Sound(x.astype('f8'),sr),'Change gender',75,520,.97,p,1.0,1.0); x=s.values[0]
    e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same')); k=np.where(e>e.max()*.05)[0]; x=x[max(0,k[0]-int(.02*sr)):min(len(x),k[-1]+int(.10*sr))]; sf.write(f"wav/{j['id']}.wav",x,sr); v=parselmouth.Sound(x.astype('f8'),sr).to_pitch(pitch_floor=60,pitch_ceiling=520).selected_array['frequency']; v=v[v>0]; print(w,t,'%.2f秒 %.0fHz'%(len(x)/sr,np.median(v) if len(v) else 0))
