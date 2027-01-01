"""腋下、拳頭近看（平常畫面）：python3 limbv.py out 誰:動作[:t] …（每人三張：上半身正面、上半身側面、右拳近看）"""
import sys,os; from shot import *; from play import AUTOJS
async def main():
    S=[]
    async with B("game.html?test=1&st=7&nat=1&pr=1.6",w=300,h=360) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.nor=1; E.autoRoam=()=>{ G.joy=[0,0]; }; let k=0; for(let i=0;i<40000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.upd=null; if(E.enc) E.enc.clearAll(); E.enc=null; E.tasks.length=0; document.querySelector('#ui').style.display='none'; }")
        for m in sys.argv[2:]:
            k,n,*t=m.split(':'); await b.ev("""async([k,n,t])=>{ for(const q of E.L) q.show(false); let p; if(E.pw[k]&&!QQ.FOE[k]) p=E.pw[k]; else { const f=await KIT_.mkFoe('v_'+k,k); p=f.pw; if(f.d.w) p.take(f.d.w==='pole'?'pole':'dao',f.d.w==='pole'?{mode:'two'}:f.d.wo); p.x=f.d.hx?{fL:f.d.hx,fR:f.d.hx}:{fL:'grip',fR:'grip'}; } window.VP=p; p.show(true); p.look=null; p.ghost=true; const c=[ST_.cx(74)-1,0,74]; p.put(c,180); p.idle=n; p.rest(1); if(k==='boy'){ p.lbT=1; p.lb=1; p.x={fL:'rel',fR:'open'}; } for(let i=0;i<50;i++) tick(1/60); if(p.m) p.m.t=t||.5; p.rate=0; }""",[k,n,float(t[0]) if t else 0.5])
            for v in ([25,1.55,'c',34],[-65,1.55,'c',34],[40,1.1,'R',15],[-30,1.1,'L',15]):
                await b.ev("""([a,d,w,f])=>{ const p=VP; G.view=()=>{ const c=w==='c'?[p.bone('spine3')[0],p.bone('spine3')[1]-.02,p.bone('spine3')[2]]:p.bone('f31'+w), y=(p.bodyYaw()+a)*Math.PI/180; return {p:[c[0]+Math.sin(y)*d,c[1]+.12*d,c[2]+Math.cos(y)*d],t:c,f,raw:1}; }; G.vo={k:0}; G.camS=null; E.nor=1; for(let i=0;i<3;i++) tick(1/60); E.nor=0; tick(1/480); E.nor=1; }""",v); S.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=92))).convert('RGB'))
            await b.ev("()=>{ VP.rate=1; }")
        row(S,sys.argv[1],int(os.environ.get('C','8'))); print(len(S),b.err[:2])
asyncio.run(main())
