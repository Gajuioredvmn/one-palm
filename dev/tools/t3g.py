import asyncio,sys; from g import *
which=sys.argv[1]
async def go():
    async with GG() as b:
        L=[]
        await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn');G.joy=[0,0];T_(70);G.qi=6;}")
        async def at(js,n=3000): r=await b.ev(f"()=>until(()=>{js},{n})"); L.append(await b.shot()); return r
        if which=='chain':
            await b.ev("()=>{G.act='chain'}"); await at("h_.T===G.X_||(G.mode==='chain'&&h_.max<3&&h_.t>.2)")
            print(await b.ev("""()=>{const o=[];for(const tb of [.42,.82]){until(()=>h_.t>=tb-.012);G.inp='tap';const i=F.rig.ix.wpn;const p=tb<.6?api.palm():api.palmL();let m=9;for(let u=0;u<=1;u+=.05){const b=api.blade(u);m=Math.min(m,Math.hypot(b[0]-p[0],b[1]-p[1],b[2]-p[2]));}o.push([m.toFixed(3),p.map(v=>v.toFixed(2)).join(),api.blade(0).map(v=>v.toFixed(2)).join(),api.blade(1).map(v=>v.toFixed(2)).join()]);T_(2);window['s'+o.length]=snapit();T_(9);window['t'+o.length]=snapit();}return JSON.stringify(o)}"""))
            for k in ('s1','t1','s2','t2'): L.append(im(await b.ev(f"()=>{k}")))
            await at("h_.t>1.2"); await b.ev("()=>{until(()=>h_.t>=1.40);G.inp='tap'}"); await b.ev("()=>T_(3)"); L.append(await b.shot()); await b.ev("()=>T_(10)"); L.append(await b.shot())
            for t in (.7,1.0,1.6,2.2): await at(f"f_.t>{t}")
            print(await b.ev("()=>{const n=until(()=>G.mode==='foe',900);return [n,G.fp,G.hp,G.qi]}")); L.append(await b.shot())
        else:
            await b.ev("()=>{G.act='sword'}"); await at("G.shot==='draw'&&h_.t>.35"); await at("h_.t>.9"); await b.ev("()=>{until(()=>document.querySelector('#beat').style.transform==='scale(1)'||G.mode==='cut');G.inp='tap'}")
            for t in (.03,.08,.12,.2,.33): await at(f"G.mode==='cut'&&h_.t>={t}&&h_.T.fL")
            await at("G.shot==='after'&&G.cutT>.5"); await at("G.shot==='sheathe'&&h_.t>.5"); await at("G.shot==='sheathe'&&h_.t>.85"); await at("G.shot==='fall'&&G.cutT>.2"); await at("G.cutT>.8"); await at("G.cutT>1.5")
            print(await b.ev("()=>{const n=until(()=>G.mode==='foe',900);return [n,G.fp,G.hp,G.qi,G.br.length]}")); L.append(await b.shot())
        row(L,f'r/{which}.jpg',4)
asyncio.run(go())
