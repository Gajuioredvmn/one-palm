import os
def A(t): print(t,[l.split()[1] for l in open('/proc/self/status') if l.startswith(('RssAnon','RssFile'))],flush=True)
from tts import *
A('匯入'); import json
c=json.load(open('m/voxcpm2/config.json')); print(c.get('max_length'),c.get('dtype'))
m=load(); A('載入'); q8(m,'fbgemm'); A('int8')
import ctypes; ctypes.CDLL('libc.so.6').malloc_trim(0); A('trim')
w,sr,s=gen(m,'(平静)她说没有。',steps=8,ref='ref/阿掌_1.wav',retry_badcase=False,max_len=30); A('一句 %.1f'%s); ctypes.CDLL('libc.so.6').malloc_trim(0); A('trim')
