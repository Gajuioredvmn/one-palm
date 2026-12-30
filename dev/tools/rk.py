import sys; from shot import *
async def main():
    async with B('game.html?test=1&st=8&pr=.3',w=200,h=300) as b:
        print(await b.ev("()=>E.ROCK.filter(c=>Math.hypot(c[0]-ST_.cx(c[1])+5.2,c[1]-104.8)<3.2).map(c=>[(c[0]-ST_.cx(c[1])).toFixed(2),c[1].toFixed(2),c[2],c[3],c[5]].join(' ')).join('\\n')"))
asyncio.run(main())
