import sys; from shot import *
async def main():
    async with B('game.html?test=1&st=1&pr=.3',w=200,h=300) as b: print('fail=',await b.ev('()=>window.fail'), await b.ev("()=>document.querySelector('#load').textContent.slice(0,200)"))
asyncio.run(main())
