from tts import *; import json
m=q8(load(),'fbgemm'); slim(); os.makedirs('c1',exist_ok=True); R='ref/瘦猴_1.wav'
for i,(t,s) in enumerate([('打竹子的，这条路，到此为止！','狐假虎威，尖酸，大声喊'),('打竹子的！这条路到此为止！','得意，尖酸，大声'),('喂，打竹子的，这条路，到此为止！','狐假虎威，大声喊'),('打竹子的，这条路，到此为止！','得意')]):
    w,sr,_=gen(m,f'({s}){t}',seed=700+i*13,ref=R,steps=8,retry_badcase=False,max_len=160); sf.write(f'c1/{i}.wav',w,sr); print(i,len(w)/sr,flush=True)
