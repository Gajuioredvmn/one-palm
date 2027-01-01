cd /home/claude/wx; i=0
for ang in 90 -90 20 -50; do i=$((i+1)); python3 - $ang $i <<'P'
import json,sys
A,i=sys.argv[1:3]
js="""for(const k in E.pw) E.pw[k].show(k==='boy'); const p=E.pw.boy; p.look=null; p.fxA=null; p.ovr=null; p.pz=null; p.busy=0; p.flr=undefined; p.take(null); p.lbT=p.lb=1; document.body.dataset.m='cine'; ST_.MOOD.morn(); const z=70; p.put([ST_.cx(z),0,z],0); p.aimY=0; p.dr=0; p.play('h_chg',{t:0,k:0,to:1.1,yaw:0,O:{p:[ST_.cx(z),QQ.groundH(ST_.cx(z),z),z],yaw:0}}); window.tt=0;"""
each="const p=E.pw.boy; tt+=1/60; if(tt<2.4){ p.dr=Math.max(0,Math.min(1.06,(tt-.35)/1.9*1.06)); } else if(p.m.n==='h_chg'){ p.dr=0; p.play('h_tree',{t:.03,k:.095,rate:1,O:{p:[...p.O.p],yaw:0}}); }"
cam="(()=>{const q=[ST_.cx(70),QQ.groundH(ST_.cx(70),70),70],a=%s*Math.PI/180; return [q[0]+Math.sin(a)*2.9,q[1]+1.1,q[2]+Math.cos(a)*2.9,q[0],q[1]+.82,q[2],38]})()"%A
json.dump(dict(js=js,each=each,cam=cam,n=9,gap=[.45][0],out='r/chg%s.jpg'%i,cols=9,size=[290,360]),open('/tmp/a.json','w'))
P
timeout 280 python3 fs.py @/tmp/a.json; done
python3 -c "
from PIL import Image
L=[Image.open('/home/claude/wx/r/chg%d.jpg'%k) for k in (1,2,3,4)]; o=Image.new('RGB',(2610,1440)); [o.paste(i,(0,360*k)) for k,i in enumerate(L)]; o.save('/home/claude/wx/r/chg.jpg',quality=90)"
