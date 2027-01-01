"""套招整段：python3 sparfilm.py out 誰 格距 張數 [每列]（遊戲真正的鏡頭；SEQ=招:接,招:接 指定；MISS=第幾下不按；SEED）"""
import sys,os,json; from shot import *
from play import AUTOJS
async def main():
    out,k,gap,n=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]); cols=int(sys.argv[5]) if len(sys.argv)>5 else 12; seq=[x.split(':') for x in os.environ.get('SEQ','').split(',') if x]; miss=int(os.environ.get('MISS','-1'))
    async with B("game.html?test=1&st=7&nat=1&pr="+os.environ.get('PR','1'),w=int(os.environ.get('W','250')),h=int(os.environ.get('H','450'))) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<40000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.upd=null; if(E.enc) E.enc.clearAll(); E.enc=null; E.tasks.length=0; }")
        r=await b.ev("""async([ks,seq,miss])=>{ E.tasks.length=0; const S=S_(),BT=BATTLE; B.on=0; H_.battle(null); H_.counter&&H_.counter(0); G.view=null; for(const p of E.L) if(p!==E.pw.boy) p.show(false); E.pw.boy.show(true); S.hp=S.hpM=400; S.qi=S.qiM=5; S.lai.in=0; window.SPAR=1; window.SEQ_=seq.length?seq:null; const boy=E.pw.boy,c=[ST_.cx(74)-1,0,74]; let u=null; QQ.mkFoe('c_'+ks,ks).then(x=>u=x); while(!u) await new Promise(r=>setTimeout(r,5)); u.hp=u.hpM=900; boy.idle='h_guard'; boy.put([c[0],0,c[2]],0); boy.rest(1); u.pw.show(true); u.pw.put([c[0],0,c[2]+2.6],180); H_.mode('fight'); E.hitAt=null; window.LOG=[]; E.mark=(s)=>LOG.push(s+'@'+G.t.toFixed(2)); window.FH={u}; E.auto=()=>{}; E.qn0=E.qn||0; if(miss>=0){ const iv=()=>{ E.noQ=(E.qn-E.qn0-1)===miss?1:0; }; E.tasks.push; E.missf=iv; } run((function*(){ yield* BT.battle({U:[BT.mkHero(boy),u],c:[c[0],c[2]+1],r:5.4,first:u.id}); })()); for(let i=0;i<600&&!LOG.some(x=>x.startsWith('套招 '));i++) tick(1/60); return LOG.join(' | '); }""",[k,seq,miss]); print(r)
        S=[]; 
        for i in range(n):
            e=await b.ev("""async(g)=>{ E.nor=1; const N=Math.max(1,Math.round(g*60)); for(let i=0;i<N;i++){ E.missf?.(); tick(1/60); if(i%9===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return 'ERR '+String(E.err.stack).slice(0,700); } E.nor=0; tick(1/480); E.nor=1; const u=FH.u,m=u.pw.m,t=E.pw.boy.m; return (m?m.n+' '+m.t.toFixed(2):'走')+' / '+(t?t.n+' '+t.t.toFixed(2):'走')+(E.qte()?' ['+E.qte()+']':''); }""",gap)
            if e.startswith('ERR'): print(e); break
            im=Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB'); from PIL import ImageDraw; ImageDraw.Draw(im).text((4,im.height-14),e,fill=(255,255,0)); S.append(im)
        print(await b.ev("()=>LOG.slice(0,30).join(' | ')")); row(S,out,cols); print(len(S),b.err[:3])
asyncio.run(main())
