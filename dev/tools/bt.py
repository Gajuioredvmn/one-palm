"""python3 bt.py out 起 訖 間隔 [wood]：自己練功的鏡頭"""
import sys,json,subprocess
o,a,z,g=sys.argv[1],*map(float,sys.argv[2:5])
js="""const s=S_(); s.fl.day=3; s.lai.in=0; for(const t of E.tasks) t.done=true; E.tasks.length=0; E.upd=null; E.enc=null; H_.sayEnd(); await need(3); E.auto=AU_; E.trainN=12; s.st=3; const b=E.L.find(p=>p.C&&p.C.key==="boy")||E.L.find(p=>p.bone&&p.idle&&String(p.idle).startsWith("h_")); const [x,z]=W.grove; b.show(true).put([x,0,z-1.6],0); E.LV&&0; H_.mode('train'); RUN_((function*(){ yield* E.TR_.beat({p:[x,z],yaw:0,leaf:()=>{}}); })(),'main');"""
n=int((z-a)/g)+1
json.dump(dict(js=js,cam='game',n=n,gap=g,dt=1/30,pre=a,out='r/%s.jpg'%o,cols=12,size=[260,520],ui=1),open('/tmp/bt.json','w'))
print(subprocess.run(['timeout','590','python3','fs.py','@/tmp/bt.json'],capture_output=True,text=True).stdout[:900])
