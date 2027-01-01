"""整場打鬥每 0.1 秒量：鏡頭看著的人（foc）有沒有被別人、石頭擋住，臉在不在畫面裡"""
import sys,os,json; from shot import *
from play import AUTOJS
async def main():
    st=sys.argv[1]; sec=float(sys.argv[2])
    async with B(f"game.html?test=1&st={st}&nat=1&pr=.5",w=360,h=650) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ window.BK_={n:0,occ:0,off:0,L:[]}; window.pj=q=>{ const v=E.cam.position.clone().set(...q).project(E.cam); return [v.x,v.y,v.z]; }; }")
        r=await b.ev("""async(sec)=>{ E.nor=1; const r0=E.autoRoam; E.autoRoam=p=>{ const s=S_(); E.goalTo=null; if(s.st===1) E.goalTo='he'; r0(p); }; let t=0,k=0,run=null; const t0=performance.now(); while(t<sec&&performance.now()-t0<500000){ tick(1/30); t+=1/30; if(++k%5===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return String(E.err.stack).slice(0,500); if(k%3||!B.on||!G.fo||!G.fo[0]) continue; const c=E.cam.position,f=G.fo[0],me=E.L.find(p=>p.on&&Math.hypot(p.pelvis()[0]-f[0],p.pelvis()[2]-f[2])<.6); if(!me) continue; const h=me.bone('head'),C=[c.x,c.y,c.z],O=E.L.filter(p=>p.on&&p!==me&&p.C.group.visible); const oc=QQ.occl(C,h,O,.2)+QQ.occl(C,me.bone('spine3'),O,.2),ck=QQ.clear(C,h),q=pj(h); BK_.n++; const bad=oc>1.6?'人擋':ck>2?'石擋':(Math.abs(q[0])>1||Math.abs(q[1])>1||q[2]>1)?'出畫面':''; if(bad){ if(run&&run.v===G.view&&run.bad===bad) run.k++; else { run={v:G.view,bad,k:1,t:+t.toFixed(1),me:me.k,src:String(G.view).slice(0,90)}; BK_.L.push(run); } } else run=null; } const by={}; for(const q of BK_.L) by[q.bad]=(by[q.bad]||0)+q.k; return JSON.stringify({n:BK_.n,by,L:BK_.L.filter(q=>q.k>=4).map(q=>[q.bad,q.k,q.t,q.me,q.src])}); }""",sec)
        try:
            r=json.loads(r); print(st,'樣本',r['n'],r['by']); 
            for x in r['L']: print('  ',x)
        except Exception: print(r)
        print(b.err[-2:])
asyncio.run(main())
