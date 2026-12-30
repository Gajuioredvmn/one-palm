import asyncio,sys,os,gzip; from shot import *
async def main():
    from playwright.async_api import async_playwright
    port=serve(8791,'dist') if serve.__code__.co_argcount>1 else None
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); c=await b.new_page(viewport=dict(width=390,height=780)); R=[]; c.on('request',lambda r:R.append(r.url.split('?')[0]))
        await c.goto('http://127.0.0.1:8791/index.html'); await c.wait_for_selector('#load.rdy',timeout=200000); T=0
        for u in R:
            f='dist/'+u.split('8791/')[-1]
            if not os.path.isfile(f): continue
            d=open(f,'rb').read(); n=len(gzip.compress(d,6)) if f.endswith(('json','js','html')) else len(d); T+=n; print('%7.0fK'%(n/1e3),f.split('/')[-1])
        print('到出現「開始」為止 %.1f MB'%(T/1e6)); await b.close()
asyncio.run(main())
