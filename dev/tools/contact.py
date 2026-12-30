import asyncio,sys; from g import *
async def go():
    async with GG() as b:
        await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn');G.joy=[0,0];T_(70);G.qi=6;G.act='chain'}")
        await b.ev("()=>until(()=>h_.T===G.X_||(G.mode==='chain'&&h_.max<3&&h_.t>.2),3000)")
        print(await b.ev("""()=>{const o=[];const S=(a,b)=>a.map((v,i)=>v-b[i]);for(const tb of [.42,.82]){until(()=>h_.t>=tb-.012);G.inp='tap';for(let j=0;j<8;j++){const p=tb<.6?api.palm():api.palmL();let m=9,v=null,uu=0;for(let u=0;u<=1;u+=.02){const b=api.blade(u),d=S(b,p),l=Math.hypot(...d);if(l<m){m=l;v=d;uu=u;}}
          const bx=S(api.blade(1),api.blade(0));o.push(tb+' t'+h_.t.toFixed(3)+' f'+f_.t.toFixed(3)+' d'+m.toFixed(3)+' u'+uu.toFixed(2)+' v'+v.map(x=>x.toFixed(3)).join()+' foe yaw '+f_.O.yaw.toFixed(0)+' hp '+f_.O.p.map(x=>x.toFixed(2)).join());T_(1);}}return o.join('\\n')}"""))
asyncio.run(go())
