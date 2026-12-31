"""舊存檔接得回來嗎：第 5 段、演完的（10）、第 2 段走到一半"""
import json,shot; from shot import *
_s=shot.serve; shot.serve=lambda port,d=None: _s(port,'/home/claude/dist_a')
async def main():
    for st,fl in ((5,{'day':4,'tale':1}),(10,{'done':1,'day':4,'tale':1,'bow':1}),(2,{'day':3,'tale':1})):
        async with B('index.html?test=1&pr=1',w=360,h=650) as b:
            sv=dict(v=2,st=st,lv=5,exp=20,hp=120,hpM=156,qi=4,qiM=7,atk=18,**{'def':7},spd=104,eye=6,pt=1,money=60,hits=40,prof=dict(chest=20,belly=8,face=5,chin=2,rib=3,shol=2),known=['clumsy','step','push','sink','side','duck','chop','inch'],items=dict(bun=2,wine=1,herb=1),eq=dict(head='band',body='coat',hand='wrap',foot='straw',chest='page'),bag=['rope','rag'],lai=dict([('in',1 if st>4 else 0),('lv',5),('exp',0),('hp',130),('hpM',138),('atk',16),('def',9),('spd',88)]),bond=40,fl=fl,sky=0,met={'t1':2,'g1':1},why=0)
            await b.p.evaluate("s=>localStorage.setItem('one-palm-prologue-2',s)",json.dumps(sv)); await b.p.reload(); await b.p.wait_for_function('window.ready',timeout=90000)
            t=await b.ev("()=>[document.querySelector('#g-cont').style.display,document.querySelector('#g-cont').textContent]"); await b.ev("()=>document.querySelector('#g-cont').click()")
            r=await b.ev("async()=>{ E.nor=1; let i=0; for(;i<4000&&document.body.dataset.m!=='roam'||i<200;i++){ tick(1/30); if(i%8===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return String(E.err.stack).slice(0,300); if(document.body.dataset.m==='talk'&&i%20===0) document.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true})); } const S=S_(); return [i,document.body.dataset.m,S.st,S.lv,S.lore.length,JSON.stringify(S.mv),S.pt]; }"); print(st,t,r,b.err[:2])
asyncio.run(main())
