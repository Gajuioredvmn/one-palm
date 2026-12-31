"""把另外抓的真人動作加進 mo.json（不動原本的）"""
import moset; from moset import *
moset.act('j_leap','49_05',.02,1.36,air=1,keep=1)
moset.act('j_hang','01_12',2.0,5.36,air=1,keep=1)
moset.act('j_heave','81_08',.7,5.0,keep=1)
# 倒著爬下去的，反過來放就是爬上來
_l=moset.load
def rl(*a,**k): C=_l(*a,**k); A=arr(C)[::-1].copy(); return put(C,A)
moset.load=rl; moset.act('j_climb','81_15',9.9,15.3,air=1,keep=1); moset.load=_l
f='/home/claude/wx/web/assets/mo.json'; d=json.load(open(f)); 
for k,v in moset.OUT.items(): d[k]=v
json.dump(d,open(f,'w'),separators=(',',':')); print(len(d),list(moset.OUT))
