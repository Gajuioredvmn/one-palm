"""某人某動作的刀尖跳動細節：python3 tipt.py st 名字 動作 部位 [門檻]"""
import sys; from shot import *
from play import AUTOJS
async def main():
    st,nm,cl,part=sys.argv[1:5]; th=float(sys.argv[5]) if len(sys.argv)>5 else .1
    async with B(f'game.html?test=1&st={st}&pr=.3',w=160,h=260) as b:
        await b.ev("(s)=>{E.skill=s;}",.35 if st=='3' else .7); await b.ev(AUTOJS)
        print(await b.ev("""async([nm,cl,part,th])=>{ E.nor=1; const R=[]; const out=[]; for(let i=0;i<60*60&&out.length<9;i++){ tick(1/60); if(i%30===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return String(E.err.stack); if(!(E.d>.012)){ R.length=0; continue; } const p=E.L.find(p=>p.on&&p.name===nm&&p.C.group.visible); if(!p||(p.m?p.m.n:'走')!==cl){ R.length=0; continue; } const q=part==='tip'?p.tip(1):p.bone(part), r=p.r, I=r.info; const f3=a=>a.map(x=>x.toFixed(2)).join(','); R.push({q:[...q],s:G.t.toFixed(2)+' '+(p.m?.t||0).toFixed(2)+' 位'+f3(q)+' 手R'+f3(p.bone('handR'))+' 肘R'+f3(p.bone('larmR'))+' 握轉'+(I.qR||0).toFixed(0)+' 肘轉'+(I.vR||0).toFixed(0)+' gA'+(r.gA||0).toFixed(2)+' 讓'+(p.w?.fx?f3(p.w.fx.c)+'/'+f3(p.w.fx.a):'')+' bl'+(p.bl?(p.bl.t/p.bl.T).toFixed(2):'-')+' sbw'+r.sbw+' two'+r.two+' dk'+(p.w?.dk||0).toFixed(2)+' vt'+(p.w?.vt||0).toFixed(2)+' oth'+(p.others?p.others.length:'-')}); if(R.length>6) R.shift(); if(R.length>=4){ const n=R.length,v=[n-4,n-3,n-2].map(j=>R[j+1].q.map((x,c)=>x-R[j].q[c])),a=[0,1].map(j=>v[j+1].map((x,c)=>x-v[j][c])),l=a.map(x=>Math.hypot(...x)); if(l[0]>th&&l[1]>th&&(a[0][0]*a[1][0]+a[0][1]*a[1][1]+a[0][2]*a[1][2])<-.5*l[0]*l[1]){ out.push(R.slice(-5).map(x=>x.s).join('\\n')); R.length=0; } } } return out.join('\\n--\\n'); }""",[nm,cl,part,th]))
asyncio.run(main())
