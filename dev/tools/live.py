"""真的跑一遍：不開測試模式，用按鈕操作"""
import asyncio; import shot; from shot import *
async def go():
    port=8391; serve(port,'/home/claude/wx/dist')
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--use-gl=angle','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required']); pg=await b.new_page(viewport=dict(width=260,height=130)); pg.on('console',lambda m:print('CON',m.type,m.text[:300]) if m.type in('error','warning') and 'GPU stall' not in m.text else None); pg.on('pageerror',lambda e:print('ERR',e)); pg.on('requestfailed',lambda r:print('REQ',r.url)); 
        await pg.goto(f'http://127.0.0.1:{port}/index.html'); await pg.wait_for_function("document.body.classList.contains('ok')",timeout=60000); st=lambda: pg.evaluate("()=>[G.mode,G.lv,+G.T.toFixed(2),+G.hold.toFixed(2),snd.c.state,document.getElementById('tip').textContent]")
        print('載入後',await st()); 
        async def until(f,t=240): await pg.wait_for_function(f,timeout=t*1000,polling=100)
        bx=await pg.locator('#palm').bounding_box(); cx,cy=bx['x']+bx['width']/2,bx['y']+bx['height']/2
        await pg.mouse.move(cx,cy); await pg.mouse.down(); await until("G.hold>.9"); print('按住',await st()); await pg.mouse.up(); await until("G.mode==='strike'"); print('放開',await st()); await until("G.mode==='after'"); print('打完',await st())
        await pg.wait_for_timeout(900); await pg.click('#slow',force=True); await until("G.mode==='strike'&&G.replay"); print('重看',await st()); await until("G.mode==='after'",400); print('重看完',await st())
        await pg.wait_for_timeout(600); await pg.mouse.move(cx,cy); await pg.mouse.down(); await pg.mouse.up(); await until("G.mode==='strike'"); print('輕點',await st()); await until("G.mode==='after'"); print('完',await st())
        await pg.evaluate("document.querySelector('.m2').click()"); await until("G.mode==='strike'"); print('點五成',await st()); await until("G.mode==='after'"); print('完',await st()); await b.close()
asyncio.run(go())
