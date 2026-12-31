"""走路總表：python3 wg.py out "who:走路段[:速度]" n 角度 [walk|run]"""
import sys,json,subprocess
from PIL import Image,ImageDraw
o,S,n,a=sys.argv[1],sys.argv[2].split(','),int(sys.argv[3]),float(sys.argv[4]); kd=sys.argv[5] if len(sys.argv)>5 else 'walk'; d=3.1; L=[]
MO=json.load(open('web/assets/mo.json'))
for s in S:
    who,cl,*v=s.split(':'); v=float(v[0]) if v else MO[cl]['v']; T=len(MO[cl]['d'])*3/4/108/MO[cl]['fps']
    js=f"""if(!E.pw['{who}']) await QQ.mkFoe('{who}','{who}'); H_.sayEnd(); H_.mode('cine'); E.upd=null; E.enc=null; E.tasks.length=0; for(const p of E.L) p.show(false); const p=E.pw['{who}']; p.take(null); p.look=null; p.ovr=null; p.pz=null; p.m=null; p.show(true); p.lbT=p.lb=0; p.set={{...p.set,{'walk' if kd!='run' else 'run'}:'{cl}'{",a:9,b:10" if kd!='run' else ",a:.1,b:.2"}}}; p.put([ST_.cx(-30),0,-30],0); G.dim=1; window.PP=p; {'p.take("dao",{L:.86,w:.092}); p.w.drag=1;' if kd=='drag' else ''} p.go({v},.2); p.v=p.vT={v};"""
    each=f"const p=window.PP; p.yaw=0; p.v=p.vT={v}; const z=p.p[2]+{v}/60; p.p=[p.p[0],QQ.groundH(p.p[0],z),z]"
    cam=f"(()=>{{const p=window.PP,h=p.pelvis(),g=QQ.groundH(h[0],h[2]),y={a}*Math.PI/180;return [h[0]+Math.sin(y)*{d},g+1.05,h[2]+Math.cos(y)*{d},h[0],g+.90,h[2],36]}})()"
    json.dump(dict(js=js,cam=cam,n=n,gap=T/n,dt=1/60,pre=1.2,each=each,out='r/_c.jpg',cols=n,size=[200,330]),open('/tmp/cg.json','w'))
    r=subprocess.run(['timeout','200','python3','fs.py','@/tmp/cg.json'],capture_output=True,text=True).stdout
    if "'e': None" not in r: print(s,r[:300])
    im=Image.open('r/_c.jpg').convert('RGB').copy(); ImageDraw.Draw(im).text((4,316),s+' %.2f'%v,fill=(255,255,0)); L.append(im)
W=max(i.width for i in L); H=sum(i.height for i in L); Z=Image.new('RGB',(W,H)); y=0
for i in L: Z.paste(i,(0,y)); y+=i.height
Z.save(f'r/{o}.jpg',quality=90); print(Z.size)
