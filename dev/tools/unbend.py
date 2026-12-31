"""上半身彎過頭的招式：收到跟真人一樣（真人棍、刀的弓步，腰彎 11~28 度，發力時最多四十上下）"""
import json,sys; sys.path.insert(0,'.')
from clipedit import *
import numpy as np
SRC=json.load(open('/tmp/mo_pre3.json')); d=json.load(open(F))
ARM={}
for n,k,lim in (('l_smash',.28,24),('f_chop',.32,24),('l_jab',.32,24),('f_stag',.42,26),('f_drag',.48,28),('f_bash',.50,30),('l_low2',.55,30)):
    A,f,c=rd(SRC,n); A=A.copy(); L=A[:,4]+A[:,7]; T=np.where(L>lim,lim+(L-lim)*k,L); cut=L-T
    sp=np.minimum(cut,np.maximum(0,A[:,7]-18)); A[:,7]-=sp; A[:,4]-=cut-sp; A[:,10]=np.where(A[:,10]<0,np.minimum(A[:,10]+cut*.62,4),A[:,10])
    # 身體挺起來了，手臂就要自己往下揮：繞著肩膀補回去
    th=np.radians(cut*ARM.get(n,.8)); C,S=np.cos(th),np.sin(th); ys=.13
    for o in (16,28):
        for j in range(4):
            i=o+j*3; y=A[:,i+1]-(ys if j==0 else 0); z=A[:,i+2].copy(); A[:,i+1]=y*C-z*S+(ys if j==0 else 0); A[:,i+2]=y*S+z*C
    wr(d,n,A,f,c); print(n,'最彎',round(L.max()),'→',round((A[:,4]+A[:,7]).max()))
json.dump(d,open(F,'w'),separators=(',',':'))
