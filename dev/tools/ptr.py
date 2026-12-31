"""python3 ptr.py out who,who,… [角度,角度] [衣服]：同一個光、同一個距離的大頭照"""
import sys,json,subprocess,os
from PIL import Image
o=sys.argv[1]; W=sys.argv[2].split(','); A=(sys.argv[3] if len(sys.argv)>3 else '0,38').split(','); d=float(os.environ.get('DD','1.0')); fv=os.environ.get('FV','24')
L=[]
for w in W:
    for a in A:
        js=f"""if(!E.pw['{w}']) await QQ.mkFoe('{w}','{w}'); H_.sayEnd(); H_.mode('cine'); E.upd=null; E.enc=null; for(const p of E.L) p.show(false); const p=E.pw['{w}']; p.take(null); p.look=null; p.ovr=null; p.pz=null; p.show(true); const y0=-18; p.put([ST_.cx(-30),0,-30],y0); p.play('b_idle',{{t:0,k:0,rate:.0001,yaw:y0}}); p.m.t=.6; p.C.face.set('{os.environ.get("EX","calm")}',1,30); G.dim=1; {os.environ.get('XJ','')} window.PP=p; if(p.r.ix.hat!==undefined) p.r.hat={int(os.environ.get('HAT','2'))}; window.AA={float(a)};"""
        cam=f"(()=>{{const p=window.PP,h=p.bone('head'),y=(-18+window.AA)*Math.PI/180;return [h[0]+Math.sin(y)*{d},h[1]+.02,h[2]+Math.cos(y)*{d},h[0],h[1]+{os.environ.get('HY','-.0')},h[2],{fv}]}})()"
        json.dump(dict(js=js,cam=cam,n=1,gap=.1,dt=1/60,pre=.8,each="if(window.PP.m) window.PP.m.t=.9",out='r/_p.jpg',cols=1,size=[int(v) for v in os.environ.get('SZ','420,560').split(',')]),open('/tmp/pt.json','w'))
        r=subprocess.run(['timeout','200','python3','fs.py','@/tmp/pt.json'],capture_output=True,text=True).stdout
        if "'e': None" not in r: print(w,r[:400])
        L.append(Image.open('r/_p.jpg').convert('RGB').copy())
c=int(os.environ.get('COLS','6')); w,h=L[0].size; S=Image.new('RGB',(w*c,h*((len(L)+c-1)//c))); [S.paste(g,((i%c)*w,(i//c)*h)) for i,g in enumerate(L)]; S.thumbnail((2400,2400)); S.save(f'r/{o}.jpg',quality=92); print(S.size)
