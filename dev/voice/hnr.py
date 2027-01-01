import json,parselmouth,numpy as np,os; from parselmouth.praat import call
O=json.load(open('script.json')); import sys
def h(f): s=parselmouth.Sound(f); return call(s.to_harmonicity_cc(.01,75,.1,1.0),'Get mean',0,0)
for w in ('說書的','壯漢','阿土','村長'):
    L=[o for o in O if o['w']==w and os.path.exists(f"wav_old/{o['id']}.wav") and os.path.exists(f"wav/{o['id']}.wav")][:12]; print(w,'諧噪比 原 %.1f → 新 %.1f'%(np.mean([h(f"wav_old/{o['id']}.wav") for o in L]),np.mean([h(f"wav/{o['id']}.wav") for o in L])))
