from shot import *
async def main():
    async with B('game.html?test=1&st=5&pr=.3',w=200,h=300) as b:
        print(await b.ev("""()=>{ const o=[]; for(const who of ['boy','lai']){ const p=E.pw[who]; if(!p) continue; p.show(true); p.put([ST_.cx(-30),0,-30],0); p.go(1,.1); for(const v of [.9,1.2,1.4,1.55,2.2,3,4.1]){ p.v=v; p.vT=v; const a=p.ph; for(let i=0;i<60;i++){ p.v=v; p.solve(1/60);} o.push(who+v+':'+(p.ph-a).toFixed(2)); } } return o.join(' '); }"""))
asyncio.run(main())
