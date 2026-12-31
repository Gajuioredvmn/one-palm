"""從頭自動玩到尾：python3 full.py 起點 技術(0~1) """
import sys,json,time,shot; from shot import *
_s=shot.serve; shot.serve=lambda port,d=None: _s(port,'/home/claude/wx/dist')
from play import AUTOJS
async def main():
    st,sk=sys.argv[1],float(sys.argv[2]); 
    async with B(f'index.html?test=1&st={st}&pr=1',w=390,h=780) as b:
        REQ=set(); b.p.on('request',lambda r: REQ.add(r.url.split('/')[-1].split('?')[0])); await b.ev("(s)=>{E.skill=s;}",sk); await b.ev(AUTOJS); await b.ev("()=>{ const r0=E.autoRoam; E.autoRoam=p=>{ const s=S_(), X=(x,z)=>[ST_.cx(z)+x,0,z]; E.goalTo=null; E.goalZ=null; if(s.st===1) E.goalTo='he'; if(s.st===7&&!s.fl.camp){ if(p.pelvis()[2]>66||0) E.goalZ=X(-2.2,70.4); } r0(p); if(s.st===7&&!s.fl.camp&&E.goalZ){ const P=p.pelvis(); if(Math.hypot(P[0]-E.goalZ[0],P[2]-E.goalZ[2])<1.9) E.wantAct=1; } }; }"); t0=time.time(); last=''
        await b.ev("()=>{ window.unst=()=>{ const P=E.pw.boy.pelvis(); if(document.body.dataset.m!=='roam') return; window.sk_=(window.sk_||0)+1; if(sk_%90===0){ if(window.skp&&Math.hypot(P[0]-skp[0],P[2]-skp[2])<.35) window.dt_=70; skp=[...P]; } if(window.dt_>0){ dt_--; if(dt_===69){ window.da_=Math.random()*6.28; const o=E.autoRoam; window.oR||=o; E.autoRoam=()=>{ G.joy=[Math.sin(da_),Math.cos(da_)]; }; } if(dt_===0) E.autoRoam=oR; } }; window.LOG=[]; let bon=0,mn=999,nh=0,ph=0,bt=0; window.stp=()=>{ unst(); if(window.FFA&&!E.ff&&document.body.dataset.skip==='1'){ const k=document.querySelector('#skip'); k.click(); k.click(); if(E.ff) window.FFN=(window.FFN||0)+1; } if(B.on&&!bon){bon=1;mn=999;nh=0;ph=S_().hp;bt=G.t;LOG.push('戰 '+B.U.map(u=>u.n+Math.round(u.hp)).join(' '));} if(B.on){ const h=S_().hp; if(h<ph-.5) nh++; ph=h; mn=Math.min(mn,h); } if(!B.on&&bon){bon=0;LOG.push('  完 '+B.U.map(u=>u.n+Math.round(u.hp)).join(' ')+' | 最低'+Math.round(mn)+'/'+S_().hpM+' 挨打'+nh+' 秒'+Math.round(G.t-bt)+' 沒了'+(B.gone||0));} }; }")
        await b.ev("(v)=>{window.FFA=v;}",len(sys.argv)>3 and sys.argv[3]=='skip')
        for i in range(900):
            r=await b.ev("""async ()=>{ E.nor=1; const s0=S_().st; for(let i=0;i<450;i++){ tick(1/30); stp(); if(i%30===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return ['錯',String(E.err&&E.err.stack||E.err)]; if(document.querySelector('#endm.on')) return ['結束']; } const P=E.pw.boy.pelvis(); return [S_().st,Math.round(G.t),document.body.dataset.m,B.on,'lv'+S_().lv,'exp'+S_().exp,'hits'+S_().hits,'bun'+S_().items.bun,P.map(v=>+v.toFixed(1)).join(','),LOG.splice(0)]; }""")
            if r[0] in('錯','結束'): print(r, round(time.time()-t0),'跳了',await b.ev('()=>window.FFN'),await b.ev("()=>{ const s=S_(); return JSON.stringify([s.lv,s.exp,s.money,s.bag,s.eq,s.items,s.known,s.fl,s.met]); }")); break
            L=r.pop(); [print('   ',x) for x in L]; s=json.dumps(r,ensure_ascii=False)
            key=str(r[0])+','.join(str(round(float(v))) for v in r[8].split(',')[::2])
            if key==last: same+=1
            else: same=0
            last=key; print(s,flush=True)
            if same>14: print('卡住',await b.ev("()=>[document.querySelector('#say.on p')?.textContent,document.querySelector('#tip').textContent,E.tasks.length,B.on&&B.cur&&B.cur.n,JSON.stringify([B.free,B.act,B.aH,B.hold,B.wait,B.sel&&B.sel.n,B.sel&&B.sel.hp,typeof E.auto,document.body.dataset.m,B.U.map(u=>[u.n,u.hp,u.busy,u.down,u.g,u.pw.m&&u.pw.m.n+u.pw.m.t.toFixed(2),u.pw.idling,!!u.task])])]")); break
        print('錯誤',b.err[-5:]); json.dump(sorted(set(REQ)|set(await b.ev("()=>performance.getEntriesByType('resource').map(e=>e.name.split('/').pop().split('?')[0])"))),open('r/req_%s.json'%st,'w'))
asyncio.run(main())
