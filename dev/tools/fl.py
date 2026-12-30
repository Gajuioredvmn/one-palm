import asyncio,sys; sys.path.insert(0,'/home/claude/wx'); from g import *
async def go():
    async with B('index.html?test=1&map=1&pr=1',200,430) as b:
        await b.ev(JS); await b.ev("async()=>{await CF_('f2');QS_.got=1;QS_.i=1;api.reset(false);G.co.next();G.joy=[0,1];until(()=>G.mode==='meet',3000);G.joy=[0,0];until(()=>G.mode==='turn',900);G.hp=1;G.act='rest';until(()=>G.mode==='foe',900);G.hp=1;until(()=>G.mode==='lose',4000);T_(200)}"); print('敗',await b.ev("()=>[G.mode,G.hp,QS_.i]")); await b.ev("()=>api.again()"); await b.p.wait_for_timeout(500); await b.ev("()=>T_(20)"); print('再來',await b.ev("()=>[G.mode,G.fk,G.fp,G.hp,h_.O.p,f_.O.p,document.querySelector('#obj').textContent]"))
    serve(8466,'/home/claude/wx/dist')
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--use-gl=angle','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required']); ctx=await b.new_context(viewport=dict(width=390,height=844),has_touch=True,is_mobile=True); pg=await ctx.new_page(); er=[]
        pg.on('pageerror',lambda e:er.append(str(e))); pg.on('console',lambda m:m.type=='error' and er.append(m.text)); pg.on('response',lambda r:r.status>=400 and er.append(r.url))
        await pg.goto('http://127.0.0.1:8466/index.html'); await pg.wait_for_timeout(1500); await pg.screenshot(path='r/p0.png'); await pg.tap('#pick button[data-map="1"]'); await pg.wait_for_timeout(600); await pg.screenshot(path='r/p1.png'); await pg.wait_for_function("document.body.classList.contains('ok')",timeout=120000); await pg.wait_for_timeout(5000); await pg.screenshot(path='r/p2.png'); print('錯誤',er,await pg.evaluate("()=>[G.mode,G.fk,snd.c&&snd.c.state]")); await b.close()
    row([Image.open(f'r/p{i}.png').convert('RGB') for i in range(3)],'r/a.jpg',3)
asyncio.run(go())
