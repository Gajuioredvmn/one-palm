import sys; from shot import *
from play import AUTOJS
async def main():
    L=[]
    async with B('game.html?test=1&st=0&pr=1',w=390,h=780) as b:
        await b.ev(AUTOJS)
        for v in (.45,1):
            await b.ev("(v)=>{ const l=document.querySelector('#load'); l.className='on'; document.querySelector('#lh').setAttribute('style',`clip-path:inset(${(1-v)*100}% 0 0 0)`); }",v); L.append(Image.open(io.BytesIO(await b.p.screenshot())).convert('RGB'))
        await b.ev("()=>{ document.querySelector('#load').className=''; }")
        await b.ev("async()=>{ E.nor=1; for(let i=0;i<60*500;i++){ tick(1/60); if(i%20===0) await new Promise(r=>setTimeout(r,0)); const p=document.querySelector('#palm'); if(document.body.dataset.cmd==='boy'||getComputedStyle(p).visibility==='visible') break; } E.auto=null; E.nor=0; for(let i=0;i<5;i++) tick(1/60); }"); L.append(Image.open(io.BytesIO(await b.p.screenshot())).convert('RGB'))
        await b.ev("()=>{ document.querySelector('#hcr').setAttribute('y','70'); document.body.dataset.hold='1'; }"); L.append(Image.open(io.BytesIO(await b.p.screenshot())).convert('RGB').crop((190,560,390,780)).resize((709,780)))
        L.append(Image.open('/tmp/page.png').convert('RGB').resize((555,780))); print(b.err[-2:])
    W=sum(x.width for x in L); o=Image.new('RGB',(W,780)); x=0
    for i in L: o.paste(i,(x,0)); x+=i.width
    o.save(sys.argv[1],quality=92)
asyncio.run(main())
