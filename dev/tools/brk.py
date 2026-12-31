"""python3 brk.py out 起 訖 間隔 [quick階段]：棧道斷掉那段的真正鏡頭；對話自動往下"""
import sys,json,subprocess,os
o,a,z,g=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); at=sys.argv[5] if len(sys.argv)>5 else ''
js="""const s=S_(); s.fl.camp=1; s.fl.brk=0; s.lai.in=1; for(const t of E.tasks) t.done=true; E.tasks.length=0; E.upd=null; E.enc=null; H_.sayEnd(); E.auto=null; await need(7); E.auto=AU_; E.sayT=1.4; E.stepSay=1; E.onSay=()=>{ E.next=0; RUN_((function*(){ yield {r:HOLD_}; E.next=1; })(),'br'); }; W.span.reset(); s.st=7; for(const p of E.L){ p.ovr=null; p.pz=null; p.busy=0; p.flr=undefined; } E.pw.boy.show(true).put([ST_.cx(81.8)+.1,0,81.8],0); E.pw.lai.show(true).put([ST_.cx(80.8)-.4,0,80.8],0); MOODX&&MOODX.dawn(); window.T_done=0; RUN_((function*(){ yield* ST_.BR.crossing(ST_.K_); window.T_done=1; })(),'main');"""
js=js.replace("MOODX&&MOODX.dawn();","ST_.MOOD.dawn();")
js=(js if os.environ.get('FAIL')!='1' else js+" E.qn=0; Object.defineProperty(E,'noQ',{configurable:true,get(){ return E.qte()!=='mash'&&E.qn%2===1; }});"); js=js.replace('HOLD_',os.environ.get('HOLD','1.0')); n=int((z-a)/g)+1
json.dump(dict(js=js+(at or ''),cam='game',n=n,gap=g,dt=1/30,pre=a,out='r/%s.jpg'%o,cols=int(os.environ.get('COLS','12')),size=[int(v) for v in os.environ.get('SZ','260,520').split(',')],ui=int(os.environ.get('UI','0'))),open('/tmp/a.json','w'))
print(subprocess.run(['timeout','590','python3','fs.py','@/tmp/a.json'],capture_output=True,text=True).stdout)
