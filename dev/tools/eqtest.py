"""每件裝備、每樣東西、每一點修為：有沒有真的作用"""
import json
from shot import *
from play import AUTOJS
async def main():
    async with B("game.html?test=1&st=5&nat=1&pr=1",w=300,h=500) as b:
        await b.ev(AUTOJS)
        r=await b.ev("""async()=>{ E.nor=1; const o=[]; const DT=await import('/game.js').catch(()=>null); const S=S_(); const bn=document; const st=()=>[S.hpM,S.qiM,S.atk,S.def,S.spd,S.eye].join('/');
          const open=()=>{ document.querySelector('#me').click(); }; for(let i=0;i<600&&document.body.dataset.m!=='roam';i++){ tick(1/30); if(i%8===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null;
          const all=['rope','band','rag','coat','wrap','iron','straw','cloth','page','nut','charm','mirror']; for(const k of all) if(!Object.values(S.eq).includes(k)&&!S.bag.includes(k)) S.bag.push(k); S.items={bun:2,wine:2,herb:2}; S.pt=8; S.hp=40;
          open(); for(let i=0;i<10;i++) tick(1/30); const rd=()=>[...document.querySelectorAll('.gst p')].map(p=>p.textContent).join(' '); o.push('原本 '+rd());
          for(const k of all.filter(k=>S.bag.includes(k))){ const e=document.querySelector(`.gbg [data-i=${k}]`); if(!e){ o.push(k+' 找不到'); continue; } e.click(); for(let i=0;i<4;i++) tick(1/30); o.push(k+' → '+rd()+' ｜'+(document.querySelector('.gln')||{}).textContent); }
          for(const k of ['bun','herb','wine']){ const e=document.querySelector(`.gbg [data-i=${k}]`); if(e){ e.click(); tick(1/30); const h0=S.hp,q0=S.qi; const bt=document.querySelector('.gln button'); bt&&bt.click(); o.push(k+' 吃 '+h0+'→'+S.hp+' 內力 '+q0+'→'+S.qi+' '+(document.querySelector('.gln')||{}).textContent+(bt?'':' (沒有吃的鈕)')); } }
          document.querySelector('#gnav [data-p=stat]').click(); for(let i=0;i<5;i++) tick(1/30); const s0=st(); const bs=[...document.querySelectorAll('.gw button')]; for(let i=0;i<4;i++){ const q=[...document.querySelectorAll('.gw button')][i]; q&&q.click(); tick(1/30); o.push('修為'+i+' '+s0+' → '+st()+' 剩'+S.pt); }
          return o; }"""); print('\n'.join(r)); print(b.err[:3])
asyncio.run(main())
