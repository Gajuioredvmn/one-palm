from tts import *
m=load()
for st in (4,6):
    w,sr,s=gen(m,'(二十岁的乡下年轻人，话很少，声音干净，老实，有点低)她说没有。……会痛喔。',steps=st); sf.write(f'out_s{st}.wav',w,sr); print('步數',st,round(len(w)/sr,2),'秒音檔',round(s,1),'秒生成',flush=True)
