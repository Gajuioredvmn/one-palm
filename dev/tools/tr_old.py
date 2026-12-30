"""python3 tr.py st 方式 out n：練功測試（beat grove|post、spar、squat）"""
import sys,shot; from shot import *; _s=shot.serve; shot.serve=lambda port,d=None: _s(port,'/home/claude/one-palm'); from play import shot_,AUTOJS
async def main():
    st,k,outp=sys.argv[1:4]; N=int(sys.argv[4]); L=[]
    async with B(f'index.html?test=1&st={st}&pr=1',w=390,h=780) as b:
        await b.ev(AUTOJS); await b.ev("""async (k)=>{ E.nor=1; for(let i=0;i<150;i++){ tick(1/30); if(i%8===0) await new Promise(r=>setTimeout(r,0)); } const X=(x,z)=>[ST_.cx(z)+x,0,z], V=ST_.VZ; E.autoRoam=()=>{G.joy=[0,0];}; const st=S_().st, q= k.startsWith('grove')?[ST_.GV()[0],0,ST_.GV()[1]]: X(...(st>5?V.post2:V.post)); const p=E.pw.boy; p.put([q[0]-.3,0,q[2]-1.2],0); if(E.pw.lai&&E.pw.lai.on) E.pw.lai.put([q[0]-1.8,0,q[2]-2.6],20); window.pickT={grove:'打竹子',post:'打木樁',spar:'跟老賴對練',squat:'蹲馬步',grovesq:'蹲馬步'}[k]; E.pick=L=>{ const i=L.indexOf(window.pickT); return i<0?L.length-1:i; }; E.autoAct=()=>1; E.trainN=8; E.sqN=26; E.mk=[]; E.mark=(n,d)=>E.mk.push([n,d]); }""",k)
        for i in range(N):
            r=await b.ev("""async (sq)=>{ E.nor=1; for(let i=0;i<900;i++){ const m=E.mk.findIndex(q=>q[1]--<=0); if(m>=0){ const q=E.mk.splice(m,1)[0]; E.nor=0; tick(1/240); E.nor=1; return q[0]; } tick(1/30); if(i%4===0) await new Promise(r=>setTimeout(r,0)); if(E.err) throw E.err; if(sq&&i>100){ E.nor=0; tick(1/60); E.nor=1; return '蹲'; } if(document.body.dataset.m==='talk'&&!window.dd){ window.dd=1; E.nor=0; tick(1/60); E.nor=1; return '選單'; } } E.nor=0; tick(1/60); E.nor=1; return '沒'; }""",'sq' in k)
            await b.p.wait_for_timeout(60); L.append(await shot_(b)); print(i+1,r,await b.ev("()=>JSON.stringify([S_().lv,S_().exp,S_().hits,S_().bond,S_().hpM,S_().tr])"),flush=True)
            if r=='沒': break
        row(L,outp,8)
asyncio.run(main())
