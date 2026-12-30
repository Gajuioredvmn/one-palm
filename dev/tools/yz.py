import asyncio,sys
sys.path.insert(0,'/home/claude/wx')

from shot import *
async def main():
    async with B('game.html?test=1&st=8&pr=.3',w=200,h=400) as b:
        r=await b.ev("""async()=>{ E.auto=()=>{}; go(1); E.nor=1; const o=[]; const p=()=>E.pw.boy; let bad=0; for(let i=0;i<1500&&bad<6;i++){ tick(1/60); if(i%8===0) await new Promise(r=>setTimeout(r)); const q=p(); if(!q) continue; const c=q.C.cloth; if(i===940){ const f=c.sub; c.sub=function(...a){ try{ return f.apply(this,a);}catch(e){ if(!window.zz){ window.zz=1; o.push('ERR '+e.stack.slice(0,500)); } throw e; } }; } if(i===941) o.push('pg '+(window.zerr||'')); let m=0,n=0; for(let k=0;k<c.x.length;k++){ if(!(c.x[k]===c.x[k])) n++; else m=Math.max(m,Math.abs(c.x[k]-c.b[k])); } if(n||m>.6){ bad++; const by={}; for(const s of c.S){ let mm=0; for(let k=s.o;k<s.o+s.nu*s.nv;k++) mm=Math.max(mm,Math.hypot(c.x[k*3]-c.b[k*3],c.x[k*3+1]-c.b[k*3+1],c.x[k*3+2]-c.b[k*3+2])); by[s.name]=mm.toFixed(2); } o.push([JSON.stringify(by),i,c.on,c.t.toFixed(3),document.body.dataset.m,n,m.toFixed(2),q.on,q.C.group.visible,JSON.stringify(c.bv),JSON.stringify(c.bw),q.m?.n].join(' ')); } } return o.join('\\n')+' end'; }""")
        print(r, b.err[-3:])
asyncio.run(main())
