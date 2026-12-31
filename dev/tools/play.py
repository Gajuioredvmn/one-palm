"""試玩：python3 play.py st out "步驟腳本"；步驟：數字＝跑幾秒（不畫）、s＝截圖、e:js＝執行"""
import sys,json,time; from shot import *
async def shot_(b): 
    png=await b.p.screenshot(type='jpeg',quality=86); return Image.open(io.BytesIO(png)).convert('RGB')
async def main():
    st,outp=sys.argv[1:3]; steps=sys.argv[3].split(); cols=int(sys.argv[4]) if len(sys.argv)>4 else 6; auto=int(sys.argv[5]) if len(sys.argv)>5 else 1; L=[]
    async with B(f'game.html?test=1&st={st}&pr=1',w=390,h=780) as b:
        f=await b.ev("()=>window.fail||''"); 
        if f: print('FAIL',f); return
        await b.ev("(a)=>{ E.auto = a ? AUTO : null; go(1); }",auto) if auto==0 else await b.ev(AUTOJS)
        t0=time.time()
        for s in steps:
            if s.startswith('fight'):
                a=s[5:].split(':'); k=int(a[0] or 40); flt=a[1] if len(a)>1 else ''; await b.ev("()=>{E.mk=[];E.mark=(n,d)=>E.mk.push([n,d]);}")
                for _ in range(k):
                    r=await b.ev("async (flt)=>{ E.nor=1; for(let i=0;i<6000;i++){ const m=E.mk.findIndex(q=>q[1]--<=0); if(m>=0){ const q=E.mk.splice(m,1)[0]; if(!flt||q[0].includes(flt)){ E.nor=0; tick(1/240); E.nor=1; return q[0]+' | '+(B.U||[]).map(u=>u.n+Math.round(u.hp)).join(' ')+' 默'+S_().bond; } } tick(1/30); if(i%4===0) await new Promise(r=>setTimeout(r,0)); if(E.err) throw E.err; if(document.querySelector('#res.on')) return null; } return null; }",flt)
                    if not r:
                        print('沒了',json.dumps(await b.ev("()=>[G.t,B.on,B.cur&&B.cur.n,B.free,B.act&&B.act.k,B.U.map(u=>[u.n,Math.round(u.hp),'busy'+u.busy,'down'+u.down,!!(u.task&&!u.task.done),u.pw.m&&u.pw.m.n,u.pw.m&&+u.pw.m.t.toFixed(2),u.pw.m&&u.pw.m.to,JSON.stringify(u.st)]),document.body.dataset.m,E.tasks.length]"),ensure_ascii=False)); break
                    await b.p.wait_for_timeout(60); L.append(await shot_(b)); print(len(L),r,flush=True)
                continue
            if s.startswith('talk'):
                k=int(s[4:] or 40); await b.ev("()=>{E.stepSay=1;E.said=0;E.onSay=()=>{E.said=1;}}")
                for _ in range(k):
                    r=await b.ev("async ()=>{ E.nor=1; for(let i=0;i<900&&!E.said&&!B.on;i++){ tick(1/30); if(i%4===0) await new Promise(r=>setTimeout(r,0)); if(E.err) throw E.err; } if(!E.said) return null; E.said=0; for(let i=0;i<12;i++) tick(1/30); E.nor=0; tick(1/60); E.nor=1; return document.querySelector('#say p').textContent; }")
                    if not r: break
                    await b.p.wait_for_timeout(60); L.append(await shot_(b)); print('話',r); await b.ev("()=>{E.next=1;}")
                await b.ev("()=>{E.stepSay=0;}"); continue
            if s=='n':
                await b.ev("async ()=>{ E.nor=1; for(let i=0;i<4000&&B.on;i++){ tick(1/30); if(i%4===0) await new Promise(r=>setTimeout(r,0)); if(E.err) throw E.err; } }"); continue
            if s=='b':
                r=await b.ev("async ()=>{ E.nor=1; for(let i=0;i<4000&&!B.on;i++){ tick(1/30); if(i%4===0) await new Promise(r=>setTimeout(r,0)); if(E.err) throw E.err; } return [B.on,G.t]; }"); print('戰鬥',r); continue
            if s=='s': await b.ev("()=>{E.nor=0; tick(1/60); E.nor=1;}"); await b.p.wait_for_timeout(120); L.append(await shot_(b))
            elif s.startswith('e:'): print(s[2:][:60],'→',json.dumps(await b.ev('()=>{'+('return ' if ';' not in s else '')+s[2:].replace('~',' ')+'}'),ensure_ascii=False)[:600])
            else:
                n=float(s); r=await b.ev("async (n)=>{ E.nor=1; const N=Math.round(n*30); for(let i=0;i<N;i++){ tick(1/30); if(i%4===0) await new Promise(r=>setTimeout(r,0)); if(E.err) throw E.err; } return {st:S_().st,m:document.body.dataset.m,b:B.on,hp:S_().hp,f:(B.U||[]).map(u=>u.n+':'+Math.round(u.hp)).join(' '),t:G.t.toFixed(1),say:document.querySelector('#say.on p')?.textContent||''}; }",n); print('%6.1fs'%(time.time()-t0),r)
        if L: row(L,outp,cols)
        print('錯誤',b.err[-5:])
AUTOJS="""()=>{ const pickZ=()=>{ const Z=['chest','belly','face','rib','chin','shol'].filter(z=>true); return Z[Math.floor(Math.random()*Z.length)]; };
 E.auto=(B,u)=>{ if(B.act) return; if(B.aH){ B.aH.t+=E.rd; B.hold=1; B.hu=Math.min(1,B.aH.t/.95); if(B.aH.t>B.aH.T){ B.hold=0; B.hu=0; B.act=B.aH.a; B.aH=null; } return; } if((B.wait=(B.wait||0)+1)<14) return; B.wait=0; const F=B.U.filter(x=>x.side==='f'&&x.hp>0); if(!F.length) return; B.sel=F[Math.floor(Math.random()*F.length)]; const S=S_(); if(S.sky&&S.bond>=100&&B.U.some(x=>x.lai&&x.hp>0)&&B.U.some(x=>x.hero)){ B.act={k:'sky'}; return; } if(u.hero&&S.hp<40&&S.items.bun>0){ B.act={k:'item',i:'bun'}; return; } if(u.lai){ B.aH={t:0,T:.5+Math.random(),a:{k:'pole',m:['jab','sweep','up','low'][Math.floor(Math.random()*4)],q:Math.random()<.5?1.45:1}}; return; } B.aH={t:0,T:.5+Math.random(),a:{k:'palm',z:(Z=>Z[Math.floor(Math.random()*Z.length)])(ZF(B.sel)),q:Math.random()<.5?1.45:.99}}; if(S_().qi>=3&&Math.random()<.3){ const K=S_().known.filter(k=>['low','turn','rise','inch','stomp','spin','drunk'].includes(k)); if(K.length) B.sk=K[Math.floor(Math.random()*K.length)]; } };
 window.ZF=T=>{ const GZ={face:'up',chin:'up',shol:'up',chest:'mid',rib:'mid',belly:'low'},Z=ZN(),o=Z.filter(z=>!T||!T.g||T.g.k!==GZ[z]); return o.length&&Math.random()<.85?o:Z; };
 window.ZN=()=>ST_.zonesNow().map(z=>z[0]);
 E.autoDef=(B,mv,a)=>{ if(B.ad===mv&&B.adt===B.tel) return; if(a<(mv.low?.12:.10)){ B.adt=B.tel; B.ad=mv; if(Math.random()<(E.skill??.75)) B.inp=mv.low||Math.random()<.3?'d':'g'; } }; E.autoCounter=()=>1;
 E.autoRoam=p=>{ if(document.body.dataset.m!=='roam'){ G.joy=[0,0]; return; } const q=E.goalTo&&E.pw[E.goalTo]; const T=q?q.pelvis():E.goalZ; if(q&&T&&(Math.hypot(T[0]-p.pelvis()[0],T[2]-p.pelvis()[2])<1.7||E.goalTo==='he'&&Math.hypot(T[0]-p.pelvis()[0],T[2]-p.pelvis()[2])<4.35)){ G.joy=[0,0]; E.wantAct=1; return; } E.wantAct=0; if(T){ const P=p.pelvis(), y=Math.atan2(T[0]-P[0],T[2]-P[2])*57.2958, a=(y-G.cy)*Math.PI/180; G.joy=[-Math.sin(a),Math.cos(a)]; if(Math.hypot(T[0]-P[0],T[2]-P[2])<.6) G.joy=[0,0]; } else { const PX=ST_.cx; const P=p.pelvis(),z=P[2]+3,y=Math.atan2(PX(z)-P[0],3)*57.2958,a=(y-G.cy)*Math.PI/180; G.joy=[-Math.sin(a),Math.cos(a)]; } };
 E.autoAct=()=>!!E.wantAct; go(1); }"""
if __name__=='__main__': asyncio.run(main())
