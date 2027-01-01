"""把聲音壓低（音高＋共振一起降，聽起來像換了一個比較粗的人）。python low.py 來源 目的 目標音高 共振比例"""
import sys,parselmouth,soundfile as sf,numpy as np; from parselmouth.praat import call
def low(src,dst,hz,fr,rng=1.0):
    s=parselmouth.Sound(src); o=call(s,'Change gender',65,520,fr,hz,rng,1.0); sf.write(dst,o.values[0],int(o.sampling_frequency)); p=o.to_pitch(pitch_floor=55,pitch_ceiling=500).selected_array['frequency']; p=p[p>0]; return float(np.median(p)) if len(p) else 0
if __name__=='__main__': print(low(sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])))
