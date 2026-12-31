"""任意機位：vw.py out st 秒 'js 運算式(回傳{p,t,f})' …  （phone 比例；QQ 有 groundH/surfH/solidAt）"""
import os,sys; os.environ.setdefault("WEB","/home/claude/wx/web3"); from shot import *
from play import AUTOJS
async def main():
    L=[]
    async with B(f"game.html?test=1&st={sys.argv[2]}&nat=1&pr=1.8",w=int(os.environ.get('W','420')),h=int(os.environ.get('H','640'))) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ S_().fl.cutB=1; E.autoRoam=p=>{ G.joy=[0,0]; E.wantAct=0; }; }"); await b.ev("async(n)=>{ E.nor=1; for(let i=0;i<n*30;i++){ tick(1/30); if(i%9===0) await new Promise(r=>setTimeout(r,0)); } document.querySelector('#ui').style.display='none'; }",float(sys.argv[3]))
        if os.environ.get('EVAL'): print(await b.ev(os.environ['EVAL']))
        for x in sys.argv[4:]:
            await b.ev("async(x)=>{ document.body.dataset.m='cine'; E.enc=null; const v=()=>({foc:null,dof:0,...eval(x)}); G.view=()=>{ const o=v(); o.foc=o.t; return o; }; const g=G.view; E.nor=1; for(let i=0;i<8;i++){ G.vo={k:0}; G.camS=null; G.view=g; tick(1/30); } E.nor=0; G.camS=null; G.view=g; G.vo={k:0}; tick(1/60); E.nor=1; }",x); await b.p.wait_for_timeout(80); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=90))).convert('RGB'))
        row(L,sys.argv[1],int(os.environ.get('COLS','5'))); print(len(L),b.err[-2:])
asyncio.run(main())
