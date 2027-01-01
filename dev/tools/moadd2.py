"""拳師：真人拳擊動作（CMU 13、14 號）剪進 mo.json（不動原本的）"""
import moset; from moset import *
moset.act('x_12','14_01',14.55,17.2,keep=1)      # 左刺拳→右直拳
moset.act('x_swing','14_01',36.35,38.3,keep=1)   # 左探→右擺拳，整個人壓上去
moset.act('x_big','13_17',1.05,3.0,keep=1)       # 重直拳
moset.act('x_idle','13_17',33.3,35.1,loop=1)     # 拳架，腳下一直在彈
f='/home/claude/wx/web/assets/mo.json'; d=json.load(open(f))
for k,v in moset.OUT.items(): d[k]=v
json.dump(d,open(f,'w'),separators=(',',':')); print(len(d),list(moset.OUT))
