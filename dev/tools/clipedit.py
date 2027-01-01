"""讀寫 mo.json 的動作片段"""
import json,base64,numpy as np
F='/home/claude/wx/web/assets/mo.json'
def rd(d,n): c=d[n]; w=len(c['lo']); q=np.frombuffer(base64.b64decode(c['d']),'<u2').reshape(-1,w).astype(float); return q*np.array(c['st'])+np.array(c['lo']),c['fps'],c
def wr(d,n,A,fps,like=None,**k):
    lo=A.min(0); st=np.maximum((A.max(0)-lo)/65535,1e-9); q=np.round((A-lo)/st).astype('<u2'); c=dict({a:b for a,b in (like or {}).items() if a not in('lo','st','d','fps')},fps=fps,lo=[round(float(x),6) for x in lo],st=[float('%.4g'%x) for x in st],d=base64.b64encode(q.tobytes()).decode(),**k); d[n]=c
