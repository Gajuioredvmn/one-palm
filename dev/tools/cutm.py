"""量刀刃離主角身體表面多遠（被砍中時）"""
import asyncio,sys; from g import *; import ct_js
JS3="""()=>{ window.surf=(C,skip)=>{const o=[];for(const nm of ['solid','skin']){const p=sk(C,nm),I=C.geos[nm].index.array;o.push([p,I]);}return o;};
 // 刀刃線段到身體頂點的最近距離（帶正負：點在刀的行進前方）
 window.bladeGap=(C,seg)=>{let m=9,at=null;for(const nm of ['solid','skin']){const p=sk(C,nm);for(let i=0;i<p.length;i+=9){for(const q of seg){const l=Math.hypot(p[i]-q[0],p[i+1]-q[1],p[i+2]-q[2]);if(l<m){m=l;at=[p[i],p[i+1],p[i+2]];}}}}return [m,at];};
 window.fseg=()=>{const o=[];for(let u=.1;u<=1;u+=.06)o.push(api.blade(u));return o;}; window.hseg=()=>{const o=[];for(let u=.02;u<=.72;u+=.05)o.push(H.rig.tip(u));return o;}; }"""
async def go():
    for nm in ('chop','sweep','rise','thrust'):
        async with GG(560,320) as b:
            await b.ev(ct_js.JS2); await b.ev(JS3)
            await b.ev("(seq)=>{G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(60);G.seen.foe=9;G.seen.red=1;G.force=seq;G.act='rest';until(()=>G.mode==='foe');}",[nm])
            await b.ev("(nm)=>until(()=>G.kind===nm&&G.sw1&&f_.t>0&&f_.max<9&&!h_.b,1500)",nm)
            await b.ev("()=>until(()=>f_.t>=G.sw1-.22,200)")
            print(nm,await b.ev("()=>{const o=[];for(let i=0;i<26;i++){T_(1);const [m]=bladeGap(H,fseg());o.push(f_.t.toFixed(2)+(G.stop>0?'停':'')+':'+(m*100).toFixed(0));}return o.join(' ')}"))
    async with GG(560,320) as b:
        await b.ev(ct_js.JS2); await b.ev(JS3); await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn');G.joy=[0,0];T_(70);G.qi=6;G.act='sword';until(()=>G.shot==='draw'&&h_.t>1.0,3000);until(()=>{G.inp='tap';return G.mode==='cut'},300)}")
        print('劍',await b.ev("()=>{const o=[];for(let i=0;i<30;i++){T_(1);const [m]=bladeGap(F,hseg());o.push(h_.t.toFixed(3)+(G.stop>0?'停':'')+':'+(m*100).toFixed(0));}return o.join(' ')}"))
asyncio.run(go())
