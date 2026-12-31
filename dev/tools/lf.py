"""python3 lf.py out 起 訖 間隔：落葉那一段，真正的鏡頭"""
import sys,json,subprocess,os
o,a,z,g=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4])
js="""const s=S_(); s.fl.day=3; s.lai.in=0; for(const t of E.tasks) t.done=true; E.tasks.length=0; E.upd=null; E.enc=null; H_.sayEnd(); E.auto=null; await need(2); E.auto=AU_; E.sayT=1.0; E.stepSay=1; E.onSay=()=>{ E.next=0; RUN_((function*(){ yield {r:1.0}; E.next=1; })(),'br'); }; s.st=2; for(const p of E.L){ p.ovr=null; p.pz=null; p.busy=0; p.flr=undefined; } MISS_; RUN_((function*(){ yield* ST_.s2(); })(),'main');"""
js=js.replace('MISS_',"window.NQ_="+os.environ.get('MISS','0')+"; if(NQ_){ const A0=E.auto; let k=0; Object.defineProperty(E,'auto',{configurable:true,get(){ return NQ_>0&&B.tel&&B.solo? null : A0; },set(){}}); }")
n=int((z-a)/g)+1
json.dump(dict(js=js,cam='game',n=n,gap=g,dt=1/30,pre=a,out='r/%s.jpg'%o,cols=int(os.environ.get('COLS','12')),size=[int(v) for v in os.environ.get('SZ','260,520').split(',')],ui=int(os.environ.get('UI','1'))),open('/tmp/lf.json','w'))
print(subprocess.run(['timeout','590','python3','fs.py','@/tmp/lf.json'],capture_output=True,text=True).stdout[:900])
