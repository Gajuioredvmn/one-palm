"""在自己的工作區安靜看嗶哩嗶哩：搜尋或播放影片，截畫面來看。只看，不存影片。
python3 look.py find 關鍵字 | python3 look.py watch BV號 起 迄 張數 out"""
import sys,asyncio,io,json,urllib.parse
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required','--mute-audio']); c=await b.new_context(viewport={'width':1280,'height':760},locale='zh-CN',user_agent=UA); g=await c.new_page()
        if sys.argv[1]=='find':
            await g.goto('https://search.bilibili.com/all?keyword='+urllib.parse.quote(sys.argv[2]),wait_until='domcontentloaded',timeout=45000); await g.wait_for_timeout(4000)
            r=await g.evaluate("()=>[...document.querySelectorAll('.bili-video-card')].slice(0,14).map(e=>[(e.querySelector('a[href*=\"/video/BV\"]')||{}).href,(e.querySelector('.bili-video-card__info--tit')||{}).innerText,(e.querySelector('.bili-video-card__stats__duration')||{}).innerText])")
            print(await g.title()); [print(x) for x in r]
        else:
            bv,t0,t1,n,out=sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),sys.argv[6]; W=int(sys.argv[7]) if len(sys.argv)>7 else 420
            await g.goto(f'https://www.bilibili.com/video/{bv}/',wait_until='domcontentloaded',timeout=45000); await g.wait_for_timeout(6000)
            print(await g.title(), await g.evaluate("()=>{const v=document.querySelector('video'); return v?[v.duration,v.videoWidth,v.videoHeight,v.readyState,v.error&&v.error.message,v.currentSrc.slice(0,60)]:null}"))
            await g.add_style_tag(content='.bpx-player-row-dm-wrap,.bpx-player-toast-wrap,.bpx-player-state-wrap,.bpx-player-top-wrap,.bpx-player-control-wrap,.bpx-player-dialog-wrap,.bpx-player-cmd-dm-wrap,.bili-mini-mask,.bili-mini-login-right-wp{display:none!important}')
            L=[]
            for i in range(n):
                t=t0+(t1-t0)*i/max(1,n-1); await g.evaluate("(t)=>new Promise(r=>{const v=document.querySelector('video'); v.pause(); let d=0; const f=()=>{ if(!d){d=1;setTimeout(r,120);} }; v.addEventListener('seeked',f,{once:true}); v.currentTime=t; setTimeout(f,5000); })",t)
                e=await g.query_selector('video'); im=Image.open(io.BytesIO(await e.screenshot(type='jpeg',quality=80))).convert('RGB'); 
                if sum(im.crop((0,40,im.width//5,im.height)).convert('L').resize((8,8)).getdata())<64*14: q=await g.evaluate("()=>{const v=document.querySelector('video');return v.videoWidth/v.videoHeight}"); cw=int(im.height*q); im=im.crop(((im.width-cw)//2,0,(im.width+cw)//2,im.height))
                h=int(im.height*W/im.width); im=im.resize((W,h)); ImageDraw.Draw(im).text((4,4),f'{t:.2f}',fill=(255,255,0)); L.append(im)
            cols=int(sys.argv[8]) if len(sys.argv)>8 else 6; w,h=L[0].size; S=Image.new('RGB',(w*cols,h*((n+cols-1)//cols))); [S.paste(x,((k%cols)*w,(k//cols)*h)) for k,x in enumerate(L)]; S.save(out,quality=85); print(out,S.size)
        await b.close()
asyncio.run(main())
