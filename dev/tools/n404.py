from shot import *
async def main():
    async with B('game.html?test=1&st=1&pr=.3',w=200,h=300) as b:
        pass
import playwright.async_api as pw
async def m2():
    async with B('game.html?test=1&st=1&pr=.3',w=200,h=300) as b:
        b.p.on('response',lambda r: print(r.status,r.url) if r.status>=400 else None); await b.p.reload(); await b.p.wait_for_timeout(4000)
asyncio.run(m2())
