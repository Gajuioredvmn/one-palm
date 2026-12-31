"""動作總表：python3 cg.py out "who:clip[@t0-t1][+兵器],…" n 角度 → 每列一個人的一段動作"""
import sys,json,subprocess
from PIL import Image,ImageDraw
o,S,n,a=sys.argv[1],sys.argv[2].split(','),int(sys.argv[3]),float(sys.argv[4]); d=float(sys.argv[5]) if len(sys.argv)>5 else 3.1; L=[]
for s in S:
    who,r=s.split(':'); r,_,wp=r.partition('+'); cl,_,tt=r.partition('@'); idl=cl[0]=='*'; cl=cl.strip('*')
    js=f"""if(!E.pw['{who}']) await (QQ.load?QQ.load('{who}'):QQ.mkFoe('{who}','{who}')); H_.sayEnd(); H_.mode('cine'); E.upd=null; E.enc=null; E.tasks.length=0; for(const p of E.L) p.show(false); const p=E.pw['{who}']; p.take(null); p.look=null; p.ovr=null; p.pz=null; p.show(true); p.lbT=p.lb=0; p.put([ST_.cx(-30),0,-30],-18); G.dim=1; window.PP=p; {'p.take("'+wp+'",{});' if wp else ''} p.play('{cl}',{{k:0,rate:1,yaw:-18{',loop:1' if not tt else ''}}}); window.T0_={tt.split('-')[0] if tt else 0}; window.T1_={tt.split('-')[1] if tt else '(QQ.CLD("'+cl+'")||2)'}; p.m.t=window.T0_; window.DT_=(window.T1_-window.T0_)/{n};"""
    cam=f"(()=>{{const p=window.PP,h=p.pelvis(),g=QQ.groundH(h[0],h[2]),y=(-18+{a})*Math.PI/180;return [h[0]+Math.sin(y)*{d},g+1.05,h[2]+Math.cos(y)*{d},h[0],g+.90,h[2],36]}})()"
    js+=(f" p.idle='{cl}'; p.m=null; p.rest(1,{{yaw:-18}}); window.DT_=.75;" if idl else '')
    json.dump(dict(js=js,cam=cam,n=n,gap="0",dt=1/60,pre=0,each=('if(t>2.2) window.PP.C.face.tk=1' if idl else ''),out='r/_c.jpg',cols=n,size=[200,330]),open('/tmp/cg.json','w'))
    q=json.load(open('/tmp/cg.json')); q['gap']=None; q['gap']=0.0; q['gapjs']='window.DT_'; json.dump(q,open('/tmp/cg.json','w'))
    r=subprocess.run(['timeout','200','python3','fs.py','@/tmp/cg.json'],capture_output=True,text=True).stdout
    if "'e': None" not in r: print(s,r[:300])
    im=Image.open('r/_c.jpg').convert('RGB').copy(); ImageDraw.Draw(im).text((4,316),s,fill=(255,255,0)); L.append(im)
W=max(i.width for i in L); H=sum(i.height for i in L); Z=Image.new('RGB',(W,H)); y=0
for i in L: Z.paste(i,(0,y)); y+=i.height
Z.save(f'r/{o}.jpg',quality=90); print(Z.size)
