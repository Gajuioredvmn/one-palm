import asyncio,sys; from g import *
which=sys.argv[1]
async def go():
    async with GG() as b:
        L=[]
        async def at(js,n=3000): r=await b.ev(f"()=>until(()=>{js},{n})"); L.append(await b.shot()); return r
        await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn');G.joy=[0,0];T_(60);G.qi=6;}")
        pal="()=>{G.act='palm';G.press=true;until(()=>G.mode==='charge');until(()=>G.held>%s);G.press=false;until(()=>G.mode==='strike');}"
        if which=='leap':
            await b.ev(pal%2.52); await at("G.mode==='chase'&&h_.t>G.t3+.8"); await b.full('r/pg_chase.png'); await b.ev("()=>{G.inp='chase'}"); await at("G.mode==='leap'&&h_.run&&h_.run.v>9"); 
            for t in (.12,.28,.42,.50,.56,.8): await at(f"h_.max>2&&!h_.run&&h_.O&&G.mode==='leap'&&h_.t>={t}")
            await at("h_.max<1&&h_.t>.2"); await at("G.mode==='watch'&&f_.t>.5"); await at("f_.t>1.2"); await at("f_.run&&f_.run.v>3"); await at("f_.max===1.2&&f_.t>.38"); await at("f_.t>.75"); print(await b.ev("()=>{const n=until(()=>G.mode==='turn',900);T_(30);return [n,G.fp]}")); L.append(await b.shot())
        if which=='win':
            await b.ev("()=>{G.fp=20}"); await b.ev(pal%1.55); await at("h_.t>1.6"); await at("G.mode==='win'"); await at("f_.T.hR&&h_.max===2.2&&h_.t>.3"); await at("h_.t>1.2"); await at("document.querySelector('#end').classList.contains('go')"); await b.full('r/pg_win.png'); await b.ev("()=>{api.again()}"); await b.p.wait_for_timeout(300); await b.ev("()=>T_(5)"); L.append(await b.shot())
        if which=='lose':
            await b.ev("()=>{G.seen.foe=9;G.force=['chop'];G.act='rest';until(()=>G.mode==='foe');G.hp=8;}"); await at("G.mode==='foe'&&f_.max<9&&G.hp<=0"); await at("G.mode==='lose'&&h_.t>.3"); await at("h_.t>.9"); await at("document.querySelector('#end').classList.contains('go')"); await b.full('r/pg_lose.png')
        if which=='pole':
            await b.ev(pal%2.52); await at("h_.t>1.5"); await at("h_.t>2.4"); await b.ev("()=>{until(()=>G.mode==='turn',2400);T_(30)}"); L.append(await b.shot()); print(await b.ev("()=>JSON.stringify([G.br.map(b=>[b.done,+b.a.toFixed(2),b.H]),h_.O.p,G.fp])")); await b.ev("()=>{G.cy+=70;G.dy=70;G.joy=[-1,.6];T_(80);}"); L.append(await b.shot())
        if which=='tri':
            await b.ev("()=>{window.R=[]}")
            for js in ("G.mode==='turn'",): L.append(await b.shot())
            print(await b.ev('''()=>{const o={};const r=gfx.r,sh=[];const old=r.render.bind(r);let last=0;r.render=(a,c)=>{const t0=r.info.render.triangles;old(a,c);sh.push(r.info.render.triangles-t0);};api.render();r.render=old;o.pass=sh.filter(x=>x>1000);const M={};sc_.traverse(m=>{if(!(m.isMesh)||!m.visible)return;const g=m.geometry,n=(g.index?g.index.count:g.attributes.position.count)/3*(g.isInstancedBufferGeometry?g.instanceCount:1);const k=(m.userData.lod||m.material.name||'')+(g.isInstancedBufferGeometry?'I'+(g.index?g.index.count:0):'S'+(g.index?g.index.count:0))+(m.userData.only?'shadow':'');M[k]=(M[k]||0)+n;});o.M=Object.entries(M).sort((a,b)=>b[1]-a[1]).slice(0,14).map(([k,v])=>k+':'+Math.round(v/1000)+'k');return JSON.stringify(o)}'''))
        row(L,f'r/{which}.jpg',4)
asyncio.run(go())
