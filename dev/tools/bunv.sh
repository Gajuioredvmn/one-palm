cd /home/claude/wx; # 近看手和饅頭：不同時間、兩個角度
for a in "28,.30" "-30,.30"; do A=${a%,*}; D=${a#*,}; python3 - "$A" "$D" <<'P'
import json,sys
A,D=sys.argv[1:3]
js="for(const k in E.pw) E.pw[k].show(k==='boy'); const p=E.pw.boy; p.look=null; p.fxA=null; p.ovr=null; p.pz=null; p.busy=0; p.flr=undefined; p.lbT=p.lb=0; document.body.dataset.m='cine'; ST_.MOOD.morn(); p.put([ST_.cx(70),0,70],0); p.idle='b_idle'; p.rest(1); p.take('bun'); p.play('l_eat',{t:0,k:0,to:2.9,rate:1}); if(p.ps) p.ps.t=0; for(let i=0;i<(window.PRE_N||40);i++) p.step(1/30);"
if len(sys.argv)>3: js+=sys.argv[3]
cam="(()=>{const h=E.pw.boy.bone('handR'),y=(E.pw.boy.bodyYaw()+%s)*Math.PI/180,D=%s; return [h[0]+Math.sin(y)*D,h[1]+.10,h[2]+Math.cos(y)*D,h[0]+.02,h[1]+.03,h[2]+.03,42]})()"%(A,D)
json.dump(dict(js=js,cam=cam,n=4,gap=.33,out='r/bun_%s.jpg'%A,cols=4,size=[300,300]),open('/tmp/a.json','w'))
P
timeout 280 python3 fs.py @/tmp/a.json; done
python3 -c "
from PIL import Image
L=[Image.open('/home/claude/wx/r/bun_%s.jpg'%k) for k in ("28","-30")]; o=Image.new('RGB',(1200,600)); [o.paste(i,(0,300*k)) for k,i in enumerate(L)]; o.save('/home/claude/wx/r/bun.jpg')"
