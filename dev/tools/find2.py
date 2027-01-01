"""嗶哩嗶哩搜尋，三種入口都試：python3 find2.py 關鍵字…"""
import sys,asyncio,json,urllib.parse,re
from playwright.async_api import async_playwright
UM='Mozilla/5.0 (Linux; Android 14; ASUS_AI2501) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Mobile Safari/537.36'; UD='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--mute-audio'])
        cm=await b.new_context(viewport={'width':412,'height':900},locale='zh-CN',user_agent=UM,is_mobile=True,has_touch=True); cd=await b.new_context(viewport={'width':1280,'height':900},locale='zh-CN',user_agent=UD); gd=await cd.new_page(); await gd.goto('https://www.bilibili.com/',wait_until='domcontentloaded',timeout=45000); await gd.wait_for_timeout(3000)
        for k in sys.argv[1:]:
            q=urllib.parse.quote(k); print('##',k)
            try:
                g=await cm.new_page(); await g.goto(f'https://m.bilibili.com/search?keyword={q}',wait_until='domcontentloaded',timeout=45000); await g.wait_for_timeout(5000); r=await g.evaluate("()=>[...document.querySelectorAll('a[href*=\"/video/\"]')].slice(0,20).map(a=>[a.href.match(/BV\\w+/)?.[0]||a.href.slice(0,60),a.innerText.replace(/\\s+/g,' ').slice(0,60)])"); print(' 手機版',await g.title(),len(r)); [print('   ',x) for x in r]; await g.close()
            except Exception as e: print(' 手機版 錯',str(e)[:120])
            try:
                r=await gd.evaluate("async(q)=>{ const r=await fetch('https://api.bilibili.com/x/web-interface/search/type?search_type=video&page=1&keyword='+q,{credentials:'include'}); const t=await r.text(); return [r.status,t.slice(0,200000)]; }",q); j=json.loads(r[1]) if r[1].startswith('{') else {}; L=(j.get('data') or {}).get('result') or []; print(' 介面',r[0],j.get('code'),len(L)); [print('   ',x['bvid'],re.sub('<.*?>','',x['title'])[:46],x['duration'],x['author']) for x in L[:20]]
            except Exception as e: print(' 介面 錯',str(e)[:120])
        await b.close()
asyncio.run(main())
