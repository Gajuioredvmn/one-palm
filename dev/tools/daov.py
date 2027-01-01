"""刀近看：python3 daov.py out"""
import sys; from shot import *; from play import AUTOJS
async def main():
    S=[]
    async with B("game.html?test=1&st=7&nat=1&pr=1.6",w=260,h=420) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.nor=1; E.autoRoam=()=>{ G.joy=[0,0]; }; let k=0; for(let i=0;i<40000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.upd=null; if(E.enc) E.enc.clearAll(); E.enc=null; E.tasks.length=0; document.querySelector('#ui').style.display='none'; }")
        for k,n in (('t1','e_t1'),('t2','e_t2'),('t3','f_guard'),('f2','e_f2'),('f3','e_f3')):
            await b.ev("""async([k,n])=>{ for(const q of E.L) q.show(false); const f=await KIT_.mkFoe('v_'+k,k),p=f.pw; p.take('dao',f.d.wo); p.x={fL:'grip',fR:'grip'}; window.VP=p; p.show(true); p.look=null; p.ghost=true; p.put([ST_.cx(74)-1,0,74],180); p.idle=n; p.rest(1); for(let i=0;i<40;i++) tick(1/60); p.rate=0; }""",[k,n])
            for v in ([40,3.0,'body',40],[90,1.5,'w',36],[10,1.5,'w',36]):
                await b.ev("""([a,d,w,f])=>{ const p=VP; G.view=()=>{ const c=w==='w'?p.tip(.35):[p.pelvis()[0],p.pelvis()[1]+.15,p.pelvis()[2]], y=(p.bodyYaw()+a)*Math.PI/180; return {p:[c[0]+Math.sin(y)*d,c[1]+.1*d,c[2]+Math.cos(y)*d],t:c,f,raw:1}; }; G.vo={k:0}; G.camS=null; E.nor=1; for(let i=0;i<3;i++) tick(1/60); E.nor=0; tick(1/480); E.nor=1; }""",v); S.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=92))).convert('RGB'))
            await b.ev("()=>{ VP.rate=1; }")
        row(S,sys.argv[1],8); print(len(S),b.err[:2])
asyncio.run(main())
