"""練得很兇以後，頭目還打不打得起來：python3 bossfit.py st lv atk def hp spd eye"""
import sys
from shot import *
from play import AUTOJS
async def main():
    st=sys.argv[1]; v=[int(x) for x in sys.argv[2:8]]
    async with B(f"game.html?test=1&st={st}&nat=1&pr=1",w=300,h=500) as b:
        await b.ev("()=>{E.skill=.7}"); await b.ev(AUTOJS)
        r=await b.ev("""async([lv,atk,def,hp,spd,eye])=>{ E.nor=1; const S=S_(); Object.assign(S,{lv,atk,def,hpM:hp,hp,spd,eye,qiM:8,qi:8}); S.lai.lv=lv; S.lai.hpM=90+12*(lv-1); S.lai.hp=S.lai.hpM; S.lai.atk=8+2*(lv-1); S.lai.def=5+lv-1; S.known=[...new Set([...S.known,'side','duck','chop','inch','low','turn','rise','spin','stomp'])]; S.mv={step:200,push:200,sink:120,inch:150};
          const o=[]; let on=0,mn=1,tn=0,t=0,lc=null,s0=S.st; for(let i=0;i<60000&&S.st<=s0&&!document.querySelector('#endm.on');i++){ tick(1/30); if(i%20===0) await new Promise(r=>setTimeout(r,0)); if(E.err) throw E.err; if(B.on){ if(!on){ on=1; mn=1; tn=0; t=0; lc=null; o.push('開打 '+B.U.filter(u=>u.side==='f').map(u=>u.n+' 血'+u.hpM+' 攻'+u.atk).join('、')); } t+=1/30; mn=Math.min(mn,S.hp/S.hpM); if(B.cur!==lc){ lc=B.cur; if(lc&&lc.hero) tn++; } } else if(on){ on=0; o.push('  打完：我出手'+tn+'次 最低血'+Math.round(mn*100)+'% '+Math.round(t)+'秒'); } } return o; }""",v); print('\n'.join(r)); print(b.err[:2])
asyncio.run(main())
