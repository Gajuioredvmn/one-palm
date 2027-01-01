import sys,glob,soundfile as sf,numpy as np; from scipy.signal import resample_poly; from faster_whisper import WhisperModel
M=WhisperModel('m/whisper',device='cpu',compute_type='int8',cpu_threads=2)
for f in sys.argv[1:]:
    a,sr=sf.read(f); a=resample_poly(a,1,3).astype('f4') if sr==48000 else a.astype('f4')
    s,i=M.transcribe(a,language='zh',beam_size=3,initial_prompt='以下是普通话。'); print(f,'|',''.join(x.text for x in s))
