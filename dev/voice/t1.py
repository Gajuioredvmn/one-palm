from tts import *
m=load(); import resource
for i,(tx) in enumerate(['(四十五岁的中年男人，声音低沉粗厚，说话很慢，很有威胁感)起来啊。不是会一掌吗？','(二十岁的乡下年轻人，话很少，声音干净，老实，有点低)她说没有。……会痛喔。']):
    w,sr,s=gen(m,tx); sf.write(f'out_t{i}.wav',w,sr); print(tx[:20],round(len(w)/sr,2),'秒音檔',round(s,1),'秒生成',round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,2),'GB',flush=True)
