import sys,json; from shot import *
from play import AUTOJS
async def main():
    L=[]
    async with B('game.html?test=1&st=1&pr=1.3',w=360,h=480) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<30000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; G.dim=1; document.body.dataset.m='cine'; document.querySelector('#ui').style.display='none'; }")
        for o in json.loads(sys.argv[2]):
            print(o,await b.ev("""(o)=>{ E.nor=1; Object.assign(DRW,o.D||{}); const p=window.PP=E.pw.boy; p.noJt=o.nj||0; p.noTc=o.nt||0; const X=ST_.cx(-24); p.put([X,0,-24],0); p.lbT=1; p.idle='h_guard'; p.rest(1); p.dr=0; p.play('h_chg',{yaw:0,k:.13,t:0,to:1.1}); for(let i=0;i<150;i++){ p.dr=(o.e??1.05)*Math.min(1,i/60); tick(1/60);} const r=p.r,c=r.P[r.ix.spine3],q=r.Q[r.ix.spine3],cj=[-q[0],-q[1],-q[2],q[3]]; const rot=(q,v)=>{const [x,y,z,w]=q,[a,b,c]=v; const ix=w*a+y*c-z*b,iy=w*b+z*a-x*c,iz=w*c+x*b-y*a,iw=-x*a-y*b-z*c; return [ix*w+iw*-x+iy*-z-iz*-y,iy*w+iw*-y+iz*-x-ix*-z,iz*w+iw*-z+ix*-y-iy*-x];}; const L=n=>rot(cj,r.P[r.ix[n]].map((v,i)=>v-c[i])).map(v=>+(v/p.s).toFixed(3)); return JSON.stringify({s:p.s,肩:L('uarmR'),肘:L('larmR'),腕:L('handR'),胸朝:rot(q,[0,0,1]).map(v=>+v.toFixed(2)),dw:p.dw}); }""",o))
            for a in (-95,-60,-140):
                await b.ev("""(a)=>{ E.nor=1; G.view=()=>{ const q=PP.pelvis(),g=QQ.surfH(q[0],q[2]),y=a*Math.PI/180; return {p:[q[0]+Math.sin(y)*4.2,g+1.25,q[2]+Math.cos(y)*4.2],t:[q[0],g+.98,q[2]],f:30,dof:0,see:null}; }; G.vo={k:0}; tick(1/240); E.nor=0; tick(1/240); }""",a); L.append(Image.open(io.BytesIO(await b.p.screenshot())).convert('RGB'))
        row(L,sys.argv[1],6); print(b.err[-2:])
asyncio.run(main())
