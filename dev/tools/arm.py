import asyncio,sys; from g import *
SEG="""()=>{const S=(a,b)=>a.map((v,i)=>v-b[i]),D=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cl=x=>Math.max(0,Math.min(1,x));window.sd=(p1,q1,p2,q2)=>{let m=9;for(let i=0;i<=16;i++){const p=p1.map((v,k)=>v+(q1[k]-v)*i/16),d=S(q2,p2),t=cl(D(S(p,p2),d)/D(d,d)),q=p2.map((v,k)=>v+d[k]*t);m=Math.min(m,Math.hypot(...S(p,q)));}return m;};window.arms=()=>{const h=k=>H.rig.get(k),f=k=>F.rig.get(k),o={};for(const a of 'RL')for(const b of 'RL'){const f3=f('f33'+b);o[a+b]=Math.min(sd(h('larm'+a),h('hand'+a),f('larm'+b),f('hand'+b)),sd(h('larm'+a),h('hand'+a),f('hand'+b),f3),sd(h('uarm'+a),h('larm'+a),f('hand'+b),f3));}return o;}}"""
async def go():
    P=[]
    for kind,lv in (('palm',1),('palm',2),('palm',3),('chain',2)):
        async with GG(390,844) as b:
            await b.ev(SEG); await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn');G.joy=[0,0];T_(70);G.qi=6;}")
            await b.ev("([k,l])=>{G.act=k;G.want=l;until(()=>G.mode===(k==='chain'?'chain':'strike'),3000);if(k==='chain')for(const x of [.42,.82,1.42]){until(()=>h_.t>=x-.03||G.pr,900);G.inp='tap';T_(1);}until(()=>G.pr,900);}",[kind,lv])
            print(kind,lv,await b.ev("()=>{const m={};let n=0,shot=0;while(n++<140){const a=arms();for(const k in a)if(!m[k]||a[k]<m[k][0])m[k]=[+a[k].toFixed(3),G.pr?(G.pr.on?'壓'+G.pr.t.toFixed(2):'放'+G.pr.rel.toFixed(2)):'後'];T_(1);if(n===12)window.shp=snapit();}return JSON.stringify(m)}"))
            P.append(im(await b.ev("()=>shp")))
    row(P,'r/port2.jpg',4)
asyncio.run(go())
