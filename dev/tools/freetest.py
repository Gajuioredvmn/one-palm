"""閒日子走一遍：python3 freetest.py mid|end out.jpg [步驟…]"""
import sys,json
from shot import *
from play import AUTOJS
md=sys.argv[1]; OUT=sys.argv[2]; ST=sys.argv[3].split(',') if len(sys.argv)>3 else ['open','walk','screen','tale','menu','book','palm','mind']
async def main():
    L=[]
    async with B(f"game.html?test=1&st={2 if md=='mid' else 10}&nat=1&pr=1.6",w=360,h=650) as b:
        async def snap(n=1):
            await b.ev("(n)=>{ E.nor=1; for(let i=0;i<n;i++) tick(1/60); E.nor=0; tick(1/480); E.nor=1; }",n); await b.p.wait_for_timeout(90); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB'))
        async def until(js,mx=9000,dt=1/30):
            r=await b.ev("async([js,mx,dt])=>{ const f=eval(js); E.nor=1; let i=0; for(;i<mx&&!f();i++){ tick(dt); if(i%8===0) await new Promise(r=>setTimeout(r,0)); if(E.err) throw E.err; } return i; }",[js,mx,dt]); 
            if r>=mx: print('等不到',js)
        import atexit; atexit.register(lambda: (print('錯',b.err[-4:]), row(L,OUT,8)))
        await b.ev(AUTOJS); await b.ev("(m)=>{ const S=S_(); S.fl.tale=1; S.fl.board=m==='end'?1:0; Object.assign(S,{lv:m==='end'?8:3,atk:m==='end'?28:14,def:m==='end'?12:6,hpM:m==='end'?230:150,hp:150,qiM:7,qi:7}); S.known=[...new Set([...S.known,'side','duck','chop','inch',...(m==='end'?['low','turn','rise','spin','stomp']:[])])]; S.mv={step:44,push:13,sink:7,inch:130,chop:260}; for(const k of ['v_vil','p_boy','t_paper','t_y30','t_find','p_he']) if(!S.lore.includes(k)) S.lore.push(k); E.pick=null; E.autoRoam=null; window.oA=E.auto; }",md)
        if md=='mid': await b.ev("()=>{ S_().fl.day=5; }")
        await b.ev("()=>{ E.auto=null; }")
        if 'open' in ST: await until("()=>ST_.KIT.song"); await snap(60); await snap(150)
        await until("()=>document.body.dataset.m==='roam'&&E.hotL().some(h=>h.t==='聽')"); await snap(120)
        go="([k,dx,dz])=>{ const h=E.hotL().filter(h=>h.t===k)[0]; const p=h.p(); PB.boy.put([p[0]+dx,0,p[2]+dz],0); }"
        await b.ev("()=>{ window.PB=E.pw; }")
        async def at(t,i=0,d=1.4):
            return await b.ev("([t,i,d])=>{ const h=E.hotL().filter(h=>h.t===t)[i]; if(!h) return '沒有'+t; const p=h.p(), b=E.pw.boy; let bs=null; for(let a=0;a<16;a++){ const x=p[0]+Math.sin(a/16*6.283+Math.PI)*d, z=p[2]+Math.cos(a/16*6.283+Math.PI)*d; if(!QQ.solidAt(x,z,.35)&&!bs) bs=[x,0,z]; } bs||=p; const y=Math.atan2(p[0]-bs[0],p[2]-bs[2])*57.3; b.put(bs,y); G.cy=y; b.rest(1); return 1; }",[t,i,d])
        press="()=>{ const e=document.querySelector('#act'); e.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true})); e.dispatchEvent(new PointerEvent('pointerup',{bubbles:true})); e.click(); }"
        opt="(i)=>{ const q=[...document.querySelectorAll('#opt button')]; if(!q[i]) return '沒有選項'; q[i].dispatchEvent(new PointerEvent('pointerdown',{bubbles:true})); return q.map(x=>x.textContent).join('|'); }"
        if 'screen' in ST: print(await at('聽',0,1.9)); await snap(40); await snap(60)
        if 'tale' in ST:
            print(await at('聽',0,1.9)); await snap(20); await b.ev(press); await snap(50); await until("()=>document.querySelector('#jh.on')"); await snap(70); await snap(150); await b.ev("()=>{E.auto=window.oA}"); await until("()=>!document.querySelector('#jh.on')"); await b.ev("()=>{E.auto=null}"); await until("()=>document.body.dataset.m==='roam'"); await snap(120)
        if 'menu' in ST: print(await at('練',0,1.0)); await snap(20); await b.ev(press); await until("()=>document.querySelector('#opt.on')"); await snap(10); n=await b.ev("()=>document.querySelectorAll('#opt button').length"); print(await b.ev(opt,n-1)); await until("()=>document.body.dataset.m==='roam'")
        for p in ('book','palm','stat'):
            if p in ST:
                await snap(5); await b.ev("()=>document.querySelector('#me').click()"); await snap(20); await b.ev("(p)=>document.querySelector(`#gnav [data-p=${p}]`).click()",{'book':'q','palm':'palm','stat':'stat'}[p]); await snap(12)
                if p!='stat': await b.ev("(p)=>{ const q=[...document.querySelectorAll(p==='book'?'.lr button':'.kn button')]; q[p==='book'?3:1]?.click(); }",p); await snap(5); await b.ev("()=>{const q=document.querySelector('#gm .gpp'); if(q) q.scrollTop=400;}"); await snap(4)
                await b.ev("()=>document.querySelector('#mx').click()"); await snap(5)
        if 'mind' in ST:
            await at('練',0,1.0); await snap(20); await b.ev(press); await until("()=>document.querySelector('#opt.on')"); n=await b.ev("()=>document.querySelectorAll('#opt button').length"); print(await b.ev(opt,n-2)); await until("()=>document.querySelector('#opt.on')&&/閉眼/.test(document.querySelector('#opt').textContent)"); await snap(4); await b.ev(opt,0); await snap(60); await until("()=>B.on",9000); await snap(20); await snap(40); print(await b.ev("()=>JSON.stringify([B.c,B.U.map(u=>[u.id,u.pw.pelvis().map(v=>+v.toFixed(2)),u.pw.m&&u.pw.m.n,u.pw.on])])"))
            await b.ev("()=>{E.auto=window.oA}"); await until("()=>B.cur&&B.cur.hero&&document.body.dataset.cmd==='boy'"); await snap(90); await snap(60)
            r=await b.ev("async()=>{ let o=[]; const t0=performance.now(); let k=0,last=B.U.map(u=>u.kind); E.pick=L=>{ const q=L.findIndex(x=>/下一場/.test(x)); if(q>=0){ k++; o.push((S_().tr.mind)+' 血'+Math.round(S_().hp)+' '+B.U.filter(u=>u.side==='f').map(u=>u.kind+u.hpM+'/'+u.atk).join()); return k>=2?1:0; } return 0; }; for(let i=0;i<90000&&document.body.dataset.m!=='roam';i++){ tick(1/30); if(i%10===0) await new Promise(r=>setTimeout(r,0)); if(E.err) throw E.err; if(performance.now()-t0>360000){ o.push('時間到'); break; } } return JSON.stringify([o,S_().tr,S_().lv,S_().exp]); }"); print(r); await b.ev("()=>{E.auto=null}"); await snap(30)
        print('錯',b.err[-4:]); row(L,OUT,8)
asyncio.run(main())
