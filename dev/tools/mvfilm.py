"""把招式一格一格拍下來（含收拳的另一隻手）：python3 mvfilm.py 誰 out 角度 格數 lb 名稱[:t0:t1] ..."""
import sys; from shot import *
async def main():
    who,outp,ang,N,lb=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); st='5' if who in ('g1',) else '3' if who in('t1','t2') else '8' if who in('f2','t3','g2') else '9' if who in('f3','he') else '7'
    async with B(f'game.html?test=1&st={st}&pr=1',w=int(__import__("os").environ.get("W","230")),h=int(__import__("os").environ.get("H","300"))) as b:
        await b.ev("()=>{ E.auto=()=>{}; document.querySelector('#ui').style.display='none'; MOOD_?.(); }".replace("MOOD_?.();","")); L=[]
        for m in sys.argv[6:]:
            n,*tt=m.split(':'); 
            for i in range(N):
                r=await b.ev("""([w,n,i,N,a,lb,t0,t1])=>{ const p=E.pw[w]; for(const k in E.pw) E.pw[k].show(k===w); const Z=108.5, D=QQ.CLD?QQ.CLD(n):2; const A=t0??0, B_=Math.min(t1??D,D-.03), t=A+(B_-A)*i/(N-1); if(i===0){ p.put([ST_.cx(Z),0,Z],180); p.lb=p.lbT=lb; p.x={fL:'rel',fR:lb?'open':'grip'}; p.look=null; const F0=QQ.FOE[w]; if(F0&&F0.w&&!p.w) p.take(F0.w,{...(F0.wo||{}),mode:F0.mode}); if(w==='lai'&&p.w) p.w.mode='two'; } p.play(n,{t:Math.max(0,t-.12),k:0,rate:1,yaw:180,O:{p:[ST_.cx(Z),QQ.groundH(ST_.cx(Z),Z),Z],yaw:180}}); G.vo={k:0}; document.querySelector('#load').className=''; H_.black(0,0); G.fade=0; G.fadeT=0; const y=(180+a)*Math.PI/180; G.view=()=>{ const q=p.pelvis(); const g=QQ.groundH(q[0],q[2]); return {p:[q[0]+Math.sin(y)*3.1,g+1.15,q[2]+Math.cos(y)*3.1],t:[q[0],g+.88,q[2]],f:40,foc:q,kl:.9}; }; E.nor=1; for(let k=0;k<3;k++) tick(.04); E.nor=0; p.rate=0; tick(1/240); p.rate=1; return t; }""",[who,n,i,N,ang,lb,float(tt[0]) if tt else None,float(tt[1]) if len(tt)>1 else None]); await b.p.wait_for_timeout(50)
                im_=Image.open(io.BytesIO(await b.p.screenshot(type='jpeg'))).convert('RGB'); from PIL import ImageDraw; ImageDraw.Draw(im_).text((4,4),f'{n} {r:.2f}',fill=(255,255,0)); L.append(im_)
        row(L,outp,N); print(b.err[-2:])
asyncio.run(main())
