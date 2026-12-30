"""照手機的條件拍：python3 ph.py OUT  (392x779, dpr 2.755)"""
import asyncio,sys; from shot import *; from g import JS
async def go():
    out=sys.argv[1]; pr=sys.argv[2] if len(sys.argv)>2 else '1.9'
    class P(B):
        async def __aenter__(s):
            for _ in range(60):
                try: serve(s.port); break
                except OSError: s.port+=1
            s.pw=await async_playwright().start(); s.b=await s.pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--use-gl=angle','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-dev-shm-usage']); c=await s.b.new_context(viewport=dict(width=392,height=779),device_scale_factor=2.755); s.p=await c.new_page(); s.p.set_default_timeout(150000); s.p.on('pageerror',lambda e:print('ERR',str(e)[:600])); s.p.on('console',lambda m:m.type=='error' and '404' not in m.text and print('CON',m.text[:900])); s.err=[]
            await s.p.goto(f'http://127.0.0.1:{s.port}/index.html?test=1&pr={pr}&nat=1'); await s.p.wait_for_function('window.ready===1'); return s
    async with P(None) as b:
        await b.ev(JS); print(await b.ev("()=>window.fail||[gfx.W,gfx.H,gfx.NW,gfx.NH].join()"))
        await b.ev("()=>{G.joy=[0,1];T_(40)}"); await b.ev("()=>api.render()"); await b.p.screenshot(path=f'r/{out}_a.png')
        await b.ev("()=>{until(()=>G.mode==='turn');G.joy=[0,0];T_(80);api.render()}"); await b.p.screenshot(path=f'r/{out}_b.png')
        await b.ev("()=>{G.hp=61;G.fp=72;api.ui.bars(G);G.act='rest';until(()=>G.mode==='foe');until(()=>f_.max<9&&f_.t>.3,600);}"); await b.p.wait_for_timeout(1800); await b.ev("()=>api.render()"); await b.p.screenshot(path=f'r/{out}_c.png')
        row([Image.open(f'r/{out}_{k}.png').convert('RGB') for k in 'abc'],f'r/{out}.jpg',3)
asyncio.run(go())
