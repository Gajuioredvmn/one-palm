"""懸賞、買賣的真正流程：用手指點，不是自動"""
import sys,json; from shot import *
from play import AUTOJS
async def main():
    L=[]; W,H=390,844
    async with B("game.html?test=1&st=5&pr=1",w=W,h=H) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ window.AU=E.auto; E.autoRoam=p=>{ G.joy=[0,0]; }; }")
        async def go(t):
            await b.ev("async(n)=>{ E.nor=1; const N=Math.round(n*30); for(let i=0;i<N;i++){ tick(1/30); if(i%4===0) await new Promise(r=>setTimeout(r,0)); if(E.err) throw E.err; } }",t)
        async def shot(n=''):
            await b.ev("()=>{ E.nor=0; tick(1/240); E.nor=1; }"); await b.p.wait_for_timeout(350); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB')); print(len(L),n,flush=True)
        for i in range(160):
            await go(1)
            if await b.ev("()=>document.body.dataset.m==='roam'&&!S_().fl.lai"): await b.ev("()=>{ const q=E.pw.lai.pelvis(); E.pw.boy.put([q[0]-.6,0,q[2]-1.2],0); }")
            if await b.ev("()=>document.body.dataset.m==='roam'&&S_().fl.lai&&S_().lai.in&&document.querySelector('#gl,#goal,body').ownerDocument.body.innerText.includes('往上走')"): break
        print('走動',i); await b.ev("()=>{ E.auto=null; S_().money=60; }")
        async def tap(sel): 
            r=await b.ev("(s)=>{ const e=document.querySelector(s); if(!e) return null; const r=e.getBoundingClientRect(); return [r.x+r.width/2,r.y+r.height/2,r.width,r.height]; }",sel); print('點',sel,r and [round(v) for v in r]); 
            if r: await b.p.mouse.click(r[0],r[1])
        async def put(x,z,y): await b.ev("([x,z,y])=>{ E.pw.boy.put([ST_.cx(z)+x,0,z],y); G.cy=y; }",[x,z,y]); await go(1.2)
        steps=sys.argv[2].split(',') if len(sys.argv)>2 else ['board','shop','rice','sprig','menu']
        if 'board' in steps:
            await shot('一開始'); await put(2.7,-14.2,30); await shot('榜前'); await tap('#act'); await go(.9); await shot('看榜'); await go(.5); await tap('#mk .ok'); await go(.2); await shot('揭'); await go(1.2); await shot('揭完')
        else: await b.ev("()=>{ S_().fl.board=1; S_().q={}; }")
        if 'shop' in steps:
            await put(1.2,-10.6,40); await shot('籮筐旁'); await tap('#act'); await go(1.0); await shot('攤子'); await tap('#mk .gbg button:nth-child(1)'); await go(.1); await tap('#mk .gln button'); await go(.4); await shot('買饅頭'); await tap('#mk .gbg button:nth-child(4)'); await go(.1); await shot('看護心鏡'); await tap('#mk .gln button'); await go(.8); await shot('買護心鏡'); await tap('#mk .gbg button:nth-child(3)'); await tap('#mk .gln button'); await go(.8); await shot('錢不夠'); await tap('#mk .cx'); await go(.8); await shot('離開')
        if 'rice' in steps:
            await put(2.6,-1.2,15); await shot('遠'); await put(2.5,1.4,30); await shot('米袋旁'); await tap('#act')
            for t in (.5,.5,.4,.3,.3,.4,.5,.6): await go(t); await shot('綁'); print(await b.ev("()=>JSON.stringify([document.body.dataset.m,E.enc&&E.enc.Z.map(z=>[z.k,z.st,z.ct,z.al,z.U&&z.U.map(u=>[u.pw.pelvis().map(v=>+v.toFixed(1)),u.pw.v])]),E.pw.boy.pelvis().map(v=>+v.toFixed(1))])"))
        if 'sprig' in steps:
            await put(3.2,-10.2,20); await shot('遠'); await put(3.6,-7.8,30); await shot('草旁'); await tap('#act')
            for t in (.5,.5,.4,.3,.3,.4,.5,.6): await go(t); await shot('採')
        if 'menu' in steps:
            await go(2); 
            await tap('#me'); await go(.6); await shot('裝備'); await tap('[data-p="q"]'); await go(.3); await shot('懸賞頁')
        print(json.dumps(await b.ev("()=>({q:S_().q,got:S_().got,m:S_().money,it:S_().items,fl:S_().fl})"),ensure_ascii=False)); row([m.resize((W*2//3,H*2//3)) for m in L],sys.argv[1],8); print(b.err[-5:])
asyncio.run(main())
