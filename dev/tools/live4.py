"""像玩家一樣打開成品：不加測試參數"""
import asyncio,http.server,threading,functools,sys,time
from playwright.async_api import async_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',8455),functools.partial(H,directory='dist')); threading.Thread(target=s.serve_forever,daemon=True).start()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        c=await b.new_context(viewport=dict(width=260,height=520),has_touch=True,is_mobile=True,device_scale_factor=1); g=await c.new_page(); E=[]; g.on('pageerror',lambda e:E.append('PE '+str(e)[:300])); g.on('requestfailed',lambda r:E.append('RF '+r.url)); g.on('response',lambda r: E.append(str(r.status)+' '+r.url) if r.status>=400 else None)
        t=time.time(); await g.goto(sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:8455/index.html'); await g.wait_for_selector('#load.rdy',timeout=240000); print('可以按開始',round(time.time()-t,1),'秒'); await g.screenshot(path='r/lv0.png')
        await g.locator('#g-new').tap(); 
        for i in range(1,7): await g.wait_for_timeout(9000); await g.screenshot(path=f'r/lv{i}.png'); print(i,await g.evaluate("()=>document.body.dataset.m+' '+(document.querySelector('#say.on p')?.textContent||'')+document.querySelector('#tip').textContent"))
        print(E[:8]); await b.close()
if __name__=="__main__": asyncio.run(main())
