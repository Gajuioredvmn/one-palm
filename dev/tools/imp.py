"""每一種打中的樣子，放慢看：imp.py out "對手:部位[:招]" … → 一列一掌（打到前後 9 格）"""
import sys,os,json; from shot import *
from play import AUTOJS
async def main():
    out=sys.argv[1]; L=[]; TK=[0,3,7,13,22,34,50,72,100]
    async with B("game.html?test=1&st=7&nat=1&pr=1.6",w=360,h=650) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<40000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.upd=null; if(E.enc) E.enc.clearAll(); E.enc=null; E.tasks.length=0; E.auto=null; H_.sayEnd(); }")
        for sp in sys.argv[2:]:
            k,z,*m=sp.split(':'); await b.ev("""async([ks,kn])=>{ E.tasks.length=0; E.auto=null; const S=S_(),BT=BATTLE; B.on=0; H_.battle(null); H_.counter&&H_.counter(0); G.view=null;  for(const p of E.L) if(p!==E.pw.boy) p.show(false); E.pw.boy.show(true); S.known=[...new Set([...S.known,...kn])]; S.hp=S.hpM; S.qi=S.qiM=5; const boy=E.pw.boy,c=[ST_.cx(74)-1,0,74],U=[]; let u=null; QQ.mkFoe('c_'+ks,ks).then(x=>u=x); while(!u) await new Promise(r=>setTimeout(r,5)); U.push(u); u.hp=u.hpM=900; if(u.g) u.g.k=null; boy.idle='h_guard'; boy.put([c[0],0,c[2]],0); boy.rest(1); u.pw.show(true); u.pw.put([c[0],0,c[2]+2.3],180); H_.mode('fight'); E.auto=null; E.mk2=0; E.mark=(n)=>{ if(n.startsWith('打到')) E.mk2=1; }; run((function*(){ yield* BT.battle({U:[BT.mkHero(boy),u],c:[c[0],c[2]+1],r:5.4,first:'boy',noGd:1}); })()); for(let i=0;i<200;i++) tick(1/60); }""",[k,m or []])
            await b.ev("([z,m])=>{ B.sel=B.U[1]; if(B.sel.g) B.sel.g.k=null; if(m) B.sk=m; E.mk2=0; B.act={k:'palm',z,q:1.45}; }",[z,m[0] if m else None])
            ok=await b.ev("async()=>{ E.nor=1; for(let i=0;i<600&&!E.mk2;i++){ tick(1/60); if(i%8===0) await new Promise(r=>setTimeout(r,0)); if(E.err) throw E.err; } return E.mk2; }"); n0=0
            for t in TK:
                await b.ev("(n)=>{ E.nor=1; for(let i=0;i<n;i++) tick(1/60); E.nor=0; tick(1/960); E.nor=1; }",t-n0); n0=t; await b.p.wait_for_timeout(50); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB'))
            print(sp,ok,await b.ev('()=>String(G.view).slice(0,420)') if os.environ.get('V') else '' ,b.err[-1:],flush=True)
        row(L,out,len(TK))
asyncio.run(main())
