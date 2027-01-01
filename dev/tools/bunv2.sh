cd /home/claude/wx
python3 - <<'P'
import json
js="for(const k in E.pw) E.pw[k].show(k==='boy'); const p=E.pw.boy; p.look=null; p.fxA=null; p.ovr=null; p.pz=null; p.busy=0; p.lbT=p.lb=0; document.body.dataset.m='cine'; ST_.MOOD.morn(); p.put([ST_.cx(70),0,70],0); p.idle='b_idle'; p.rest(1); p.take('bun'); p.w.bt=0; p.w.m.userData.bite(0); p.play('l_eat',{t:0,k:0,to:2.9,rate:1}); if(p.ps) p.ps.t=0;"
cam="(()=>{const h=E.pw.boy.bone('spine3'),y=(-24)*Math.PI/180,D=1.0; return [h[0]+Math.sin(y)*D,h[1]+.20,h[2]+Math.cos(y)*D,h[0]+.0,h[1]+.06,h[2]+.05,40]})()"
json.dump(dict(js=js,cam=cam,n=16,gap=.45,out='r/bun2.jpg',cols=8,size=[320,420]),open('/tmp/a.json','w'))
P
timeout 280 python3 fs.py @/tmp/a.json | cut -c1-60
