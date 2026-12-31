"""開一場指定的架來拍：python3 duel.py out st 等級 老賴 敵人,敵人 "步驟"；步驟：秒數、s 截圖、e:js"""
import sys,os,json; from shot import *
from play import AUTOJS
async def main():
    out,st,lv,wl,ks,steps=sys.argv[1:7]; L=[]; cols=int(os.environ.get('COL','6'))
    async with B(f"game.html?test=1&st={st}&pr=1",w=390,h=780) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<40000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.upd=null; if(E.enc) E.enc.clearAll(); E.enc=null; E.tasks.length=0; E.auto=null; H_.sayEnd(); }")
        await b.ev("""async([lv,wl,ks,kn,POS])=>{ const S=S_(),BT=BATTLE; while(S.lv<lv) ADDX(10); S.known=[...new Set([...S.known,...kn])]; S.hp=S.hpM; S.qi=S.qiM; const boy=E.pw.boy,lai=E.pw.lai,c=(px=>px?[ST_.cx(px[1])+px[0],0,px[1]]:boy.pelvis())(POS),U=[]; for(const k of ks){ let u=null; QQ.mkFoe('c_'+k,k).then(x=>u=x); while(!u) await new Promise(r=>setTimeout(r,5)); U.push(u); } boy.idle='h_guard'; boy.put([c[0],0,c[2]],0); boy.rest(1); const T=[BT.mkHero(boy)]; if(wl){ S.lai.in=1; lai.show(true); lai.put([c[0]-1.3,0,c[2]-.8],0); lai.idle='l_guard'; lai.take('pole',{mode:'two'}); lai.rest(1); T.push(BT.mkLai(lai)); } else lai&&lai.show(false); U.forEach((u,i)=>{ u.pw.show(true); u.pw.put([c[0]+(i-(U.length-1)/2)*1.6,0,c[2]+2.4],180); }); window.DU=U; H_.mode('fight'); E.auto=null; run((function*(){ window.DR=yield* BT.battle({U:[...T,...U],c:[c[0],c[2]+1],r:5.4,first:'boy'}); })()); }""",[int(lv),int(wl),ks.split(','),json.loads(os.environ.get('KN','[]')),json.loads(os.environ.get('POS','null'))])
        for s in steps.split():
            if s=='s': await b.ev("()=>{E.nor=0; tick(1/60); E.nor=1;}"); await b.p.wait_for_timeout(140); png=await b.p.screenshot(type='jpeg',quality=88); L.append(Image.open(io.BytesIO(png)).convert('RGB'))
            elif s.startswith('e:'): print(s[2:][:70],'→',json.dumps(await b.ev('()=>{'+('return ' if ';' not in s else '')+s[2:].replace('~',' ')+'}'),ensure_ascii=False)[:500])
            else: await b.ev("async(n)=>{ E.nor=1; const N=Math.round(n*60); for(let i=0;i<N;i++){ tick(1/60); if(i%8===0) await new Promise(r=>setTimeout(r,0)); if(E.err) throw E.err; } }",float(s))
        if L: row(L,out,cols)
        print('錯誤',b.err[-4:])
asyncio.run(main())
