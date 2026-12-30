import sys; from shot import *
from play import AUTOJS
async def main():
    async with B('game.html?test=1&st=8&pr=.3',w=160,h=260) as b:
        await b.ev("(s)=>{E.skill=s;}",.7); await b.ev(AUTOJS)
        print(await b.ev("""async()=>{ E.nor=1; const out=[]; let run_=0; for(let i=0;i<400*60&&out.length<24;i++){ tick(1/60); if(i%30===0) await new Promise(r=>setTimeout(r,0)); for(const p of E.L){ if(p.name!=='醉刀'||!p.on||!p.m||p.m.n!=='d_idle'||!(E.d>.0015)) continue; const lo=['L','R'].map(s=>p.ftL(s)); if(Math.min(...lo)>.03) run_++; else run_=0; if(G.t>20&&(run_===3||run_===20)) out.push(G.t.toFixed(2)+' low '+lo.map(x=>x.toFixed(3))+' on'+[p.ft_.L.on,p.ft_.R.on]+' up'+[p.ft_.L.up,p.ft_.R.up].map(x=>x.toFixed(3))+' n'+['L','R'].map(s=>Math.hypot(...p.ft_[s].c).toFixed(3))+' gr'+p.gr_+' air'+p.air+' mair'+p.m.air+' fu'+(p.fu||0).toFixed(3)+' nd'+(p.nd||0).toFixed(3)+' py'+(p.pelvis()[1]-QQ.surfH(p.pelvis()[0],p.pelvis()[2])).toFixed(3)+' gfl'+p.gfl+' noFt'+p.noFt+' step'+p.stepSky+' rate'+p.rate+' dr'+(p.dr_||0).toFixed(3)+' t'+p.m.t.toFixed(3)+' bl'+!!p.bl+' busy'+p.busy); } } return out.join('\\n'); }"""))
asyncio.run(main())
