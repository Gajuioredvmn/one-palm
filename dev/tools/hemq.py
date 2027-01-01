import sys,os; from shot import *
from play import AUTOJS
async def main():
    async with B('game.html?test=1&st=1&pr=1',w=360,h=640) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; }")
        print(await b.ev("""()=>{ const p=E.pw.boy; p.idle='b_idle'; p.rest(1); for(let i=0;i<90;i++) tick(1/60); const C=p.C.cloth,o=[]; const pe=p.pelvis(); const y=p.bodyYaw?p.bodyYaw():0; for(const s of C.S){ if(!/hem/.test(s.name)) continue; for(const j of [0,3,6,9]){ let x0=9,x1=-9,z0=9,z1=-9,yy=0; for(let i=0;i<s.nu;i++){ const k=(s.o+j*s.nu+i)*4; const X=C.tex[k]-pe[0],Y=C.tex[k+1],Z=C.tex[k+2]-pe[2]; const c=Math.cos(-y*Math.PI/180),sn=Math.sin(-y*Math.PI/180); const lx=X*c+Z*sn, lz=-X*sn+Z*c; x0=Math.min(x0,lx);x1=Math.max(x1,lx);z0=Math.min(z0,lz);z1=Math.max(z1,lz); yy=Y; } o.push(s.name+' 列'+j+' y'+yy.toFixed(2)+' x '+x0.toFixed(3)+'~'+x1.toFixed(3)+' z '+z0.toFixed(3)+'~'+z1.toFixed(3)); } } o.push('s='+p.s+' caps '+JSON.stringify(C.caps.filter(c=>c.g.includes('leg')).map(c=>[c.a,c.b,+c.ra.toFixed(3),+c.rb.toFixed(3)]))); o.push(JSON.stringify(Object.keys(C.S[0]))); return o.join('\\n'); }"""))
asyncio.run(main())
