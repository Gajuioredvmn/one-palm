"""分鏡表：python3 cutfilm.py st out [最多幾格] [停在哪個 st]；每切一次鏡頭拍一格（不含走路、打鬥），底下寫當時的台詞"""
import sys,json; from shot import *
from play import AUTOJS
from PIL import ImageDraw,ImageFont
FN=ImageFont.truetype('/home/claude/wx/src/LXGWWenKaiTC-Regular.ttf',13) if __import__('os').path.exists('/home/claude/wx/src/LXGWWenKaiTC-Regular.ttf') else None
async def main():
    st,outp,N=sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 60; end=int(sys.argv[4]) if len(sys.argv)>4 else int(st)+1; off=int(sys.argv[5]) if len(sys.argv)>5 else 0; L=[]
    async with B(f'game.html?test=1&st={st}&pr=.62',w=390,h=844) as b:
        await b.ev("()=>{E.skill=1;}"); await b.ev(AUTOJS); await b.ev("""()=>{ const r0=E.autoRoam; E.autoRoam=p=>{ const s=S_(), X=(x,z)=>[ST_.cx(z)+x,0,z]; E.goalTo=null; E.goalZ=null; if(s.st===1) E.goalTo='he'; if(s.st===7&&!s.fl.camp){ if(p.pelvis()[2]>66) E.goalZ=X(-2.2,70.4); } r0(p); if(s.st===7&&!s.fl.camp&&E.goalZ){ const P=p.pelvis(); if(Math.hypot(P[0]-E.goalZ[0],P[2]-E.goalZ[2])<1.9) E.wantAct=1; } };
          E.pend=0; E.onCut=(f,o)=>{ E.pend=1; E.pt=0; }; E.stepSay=1; E.nx=0; E.onSay=(n,t)=>{ E.line=(n?n+'：':'')+t; E.sayN=(E.sayN||0)+1; E.nx=.9; }; E.god=1; }""")
        await b.ev("()=>{ window.unst=()=>{ const P=E.pw.boy.pelvis(); if(document.body.dataset.m!=='roam') return; window.sk_=(window.sk_||0)+1; if(sk_%90===0){ if(window.skp&&Math.hypot(P[0]-skp[0],P[2]-skp[2])<.35) window.dt_=70; skp=[...P]; } if(window.dt_>0){ dt_--; if(dt_===69){ window.da_=Math.random()*6.28; const o=E.autoRoam; window.oR||=o; E.autoRoam=()=>{ G.joy=[Math.sin(da_),Math.cos(da_)]; }; } if(dt_===0) E.autoRoam=oR; } }; }"); 
        n=0
        while len(L)<N:
            r=await b.ev("""async ()=>{ E.nor=1; for(let i=0;i<1500;i++){ unst(); tick(1/30); if(E.err) return 'ERR '+E.err; if(E.nx>0&&(E.nx-=1/30)<=0) E.next=1; const m=document.body.dataset.m; if(E.pend){ E.pt+=1/30; if(E.pt>=.6){ E.pend=0; if(m!=='roam'&&!B.on&&!document.querySelector('#fade.on')){ E.nor=0; tick(1/240); E.nor=1; const l=document.querySelector('#say.on')?E.line:(document.querySelector('#cap')?.textContent||''); return 'st'+S_().st+' '+(l||'')+' |'+m; } } } if(i%6===0) await new Promise(r=>setTimeout(r,0)); } return 'none st'+S_().st+' '+document.body.dataset.m+' '+B.on; }""")
            cur=await b.ev("()=>S_().st")
            if r.startswith('ERR'): print(r); break
            if r.startswith('none'): 
                n+=1; print(r)
                if n>12: break
                continue
            if cur>=end: break
            if off>0: off-=1; continue
            await b.p.wait_for_timeout(40); im=Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=85))).convert('RGB').resize((234,506)); d=ImageDraw.Draw(im); d.rectangle([0,0,240,17],fill=(0,0,0)); d.text((3,1),f'{len(L)+1} '+r.split('|')[0][:17],fill=(255,240,120),font=FN); L.append(im); print(len(L),r,flush=True)
        row(L,outp,10); print(b.err[-3:])
asyncio.run(main())
