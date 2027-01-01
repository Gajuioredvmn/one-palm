"""對打用的真人動作：弓步衝拳、迴旋踢、彈腿、連三拳、三種格擋（CMU 135、144）"""
import moset; from moset import *
moset.act('x_lunge','135_09',1.95,3.95,keep=1)
moset.act('x_round','135_07',.35,2.05,keep=1)
moset.act('x_snap','135_04',6.20,7.70,keep=1)
moset.act('x_trip','144_20',4.55,6.60,keep=1)
moset.act('h_pup','144_26',.85,2.10,keep=1)
moset.act('h_pin','144_26',13.95,15.05,keep=1)
moset.act('h_pdn','144_26',23.35,24.60,keep=1)
f='/home/claude/wx/web/assets/mo.json'; d=json.load(open(f))
for k,v in moset.OUT.items(): d[k]=v
json.dump(d,open(f,'w'),separators=(',',':')); print(len(d),list(moset.OUT))
# 手、腳最往前伸的那一刻
for k,v in moset.OUT.items():
    A=np.frombuffer(base64.b64decode(v['d']),'<u2').reshape(-1,54)*np.array(v['st'])+np.array(v['lo']); t=np.arange(len(A))/v['fps']; 
    print(k,'長%.2f'%t[-1],'右手前%.2f@%.2f 左手前%.2f@%.2f 右腳高%.2f@%.2f 左腳高%.2f@%.2f'%(A[:,30].max(),t[A[:,30].argmax()],A[:,18].max(),t[A[:,18].argmax()],A[:,48].max(),t[A[:,48].argmax()],A[:,41].max(),t[A[:,41].argmax()]),'右手高%.2f@%.2f 低%.2f@%.2f'%(A[:,29].max(),t[A[:,29].argmax()],A[:,29].min(),t[A[:,29].argmin()]))
