from tts import *; import resource
m=q8(load(),os.environ.get('ENG','onednn'))
for st in (8,8):
    w,sr,s=gen(m,'(平静老实，话不多)她说没有。会痛喔。',steps=st,ref='ref/阿掌_1.wav',retry_badcase=False,max_len=60); sf.write('out_q8.wav',w,sr); print('步數',st,round(len(w)/sr,2),'秒音檔',round(s,1),'秒生成',round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,2),'GB',flush=True)
