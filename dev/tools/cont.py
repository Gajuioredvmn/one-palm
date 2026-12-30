import asyncio,http.server,threading,functools
from playwright.async_api import async_playwright
import live4
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); c=await b.new_context(viewport=dict(width=260,height=520),has_touch=True,is_mobile=True); g=await c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e)[:300]))
        await g.goto('http://127.0.0.1:8455/index.html'); await g.evaluate("""()=>{ const s={v:2,st:5,lv:2,exp:4,hp:100,hpM:114,qi:4,qiM:6,atk:12,def:5,spd:100,hits:5,bond:20,money:12,items:{bun:3},eq:{},bag:[],fl:{lai:1},lai:{in:1,lv:2,hp:102,hpM:102,atk:12,def:5,spd:88},known:[],hurt:[.2,.2,0,.2]}; localStorage.setItem('one-palm-prologue-2',JSON.stringify(s)); }"""); await g.reload(); await g.wait_for_selector('#load.rdy',timeout=240000); print(await g.evaluate("()=>[...document.querySelectorAll('#load .go button')].map(b=>b.textContent+(b.offsetParent?'':'(藏)'))")); await g.locator('#g-cont').tap(); await g.wait_for_timeout(25000); await g.screenshot(path='r/ct.png'); print(E,await g.evaluate("()=>[document.body.dataset.m,document.querySelector('#goal').textContent,localStorage.getItem('one-palm-prologue-2').slice(0,200)]")); await b.close()
asyncio.run(m())
