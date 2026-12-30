import asyncio,sys
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(); g=await b.new_page(viewport={'width':int(sys.argv[3]),'height':int(sys.argv[4])}); await g.goto('file://'+sys.argv[1]); await g.wait_for_timeout(400); await g.screenshot(path=sys.argv[2]); await b.close()
asyncio.run(m())
