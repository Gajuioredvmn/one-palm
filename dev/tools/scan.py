"""把一刀的刀身軌跡印出來（他自己的座標），找真正砍到的時刻"""
import asyncio,sys; from g import *; import ct_js
JS="""(kind)=>{ const O={p:[0,0,0],yaw:0},s=api.swing(kind,0,0),o=[]; const r=F.rig,g=r.gnd,g2=r.gnd2; r.gnd=()=>0;r.gnd2=()=>0; const hw=r.hw;r.hw=1;
 for(let t=s.tI-.10;t<=s.tI+.16;t+=.02){ for(let k=0;k<3;k++) r.solve(s.T,t,O,{dt:-1}); const a=api.blade(0),b=api.blade(.5),c=api.blade(1); o.push((t-s.tI).toFixed(2)+' 根'+a.map(v=>v.toFixed(2))+' 中'+b.map(v=>v.toFixed(2))+' 尖'+c.map(v=>v.toFixed(2))); }
 r.gnd=g;r.gnd2=g2;r.hw=hw; return kind+'\\n'+o.join('\\n');}"""
async def go():
    async with GG(320,200) as b:
        for k in sys.argv[1:] or ('chop','sweep','rise','thrust','smash'): print(await b.ev(JS,k))
        print(await b.ev("()=>{const O={p:[0,0,0],yaw:0};const r=H.rig;r.gnd=()=>0;r.gnd2=()=>0;r.solve(api.SG,0,O,{dt:-1});return ['head','neck','spine3','spine2','spine1','pelvis','uarmL','uarmR','handR'].map(k=>k+' '+r.get(k).map(v=>v.toFixed(2))).join(' | ')}"))
asyncio.run(go())
