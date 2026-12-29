"""真的照時間走、真的放聲音：看每句台詞的配音有沒有放、講完有沒有自己接下一句：python3 vt.py st 秒"""
import sys; from shot import *
async def main():
    st,T=sys.argv[1],float(sys.argv[2]); tap=len(sys.argv)>3
    async with B(f'game.html?test=1&st={st}&pr=.3',w=200,h=400) as b:
        await b.p.wait_for_timeout(1500)
        await b.ev("""()=>{ window.LOG=[]; E.nor=1; const t0=performance.now(); const now=()=>((performance.now()-t0)/1000).toFixed(1); const V=E.voice; LOG.push('voice '+!!V+' '+(V&&V.raw.length));
          if(V){ const s=V.say.bind(V), k=V.bark.bind(V); V.say=(w,t)=>{ const v=s(w,t); LOG.push(now()+' 說 '+w+'：'+t.slice(0,16)+' '+(v?v.dur+'秒':'沒聲音')); if(v){ const iv=setInterval(()=>{ const l=V.level(v); v.mx=Math.max(v.mx||0,l); if(v.t0&&!v.lg){ v.lg=1; v.d0=now(); } if(l<0){ clearInterval(iv); LOG.push('   '+now()+' 講完 最大'+v.mx.toFixed(2)+' 開口'+v.d0+' 配樂'+(E.music?.bus?.gain.value||0).toFixed(2)); } },40); } return v; }; V.bark=(w,t,o)=>{ const v=k(w,t,o); LOG.push(now()+' 喊 '+w+'：'+t+' '+(v?v.dur+'秒':'沒聲音')); return v; }; } }""")
        await b.p.click('#g-new');
        if st=='9': await b.ev("()=>{ E.tasks.length=0; S_().st=9; run((function*(){ yield need(9); const f=yield QQ.mkFoe('f3','f3'); yield* ST_.finale(f); LOG.push('結束'); })(),'main'); setInterval(()=>{ B.inp='c'; },700); }")
        await b.ev("()=>{ let l=performance.now(); window.iv=setInterval(()=>{ const n=performance.now(), d=Math.min(.06,(n-l)/1000); l=n; tick(d); },16); LOG.push('ctx '+E.snd.c.state+' '+E.snd.c.sampleRate); }")
        n=0; 
        for i in range(int(T)):
            await b.p.wait_for_timeout(1000)
            if tap and i%3==2: await b.p.mouse.click(100,330)
            L=await b.ev("()=>LOG.splice(0)"); 
            for x in L: print(x)
        print(await b.ev("()=>document.body.dataset.m+' '+document.body.className"), [e for e in b.err if '404' not in e][:4])
asyncio.run(main())
