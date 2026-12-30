import sys,json; from shot import *
from play import AUTOJS
async def main():
    sets=json.loads(sys.argv[2]); L=[]
    async with B('game.html?test=1&st=0&pr=1.3',w=420,h=420) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ E.nor=1; for(let i=0;i<60*400;i++){ tick(1/60); if(i%20===0) await new Promise(r=>setTimeout(r,0)); const k=E.pw&&E.pw.kid; if(k&&k.pg2&&k.m&&k.m.t>3.0) break; } document.querySelector('#ui')&&(document.querySelector('#ui').style.display='none'); E.pw.kid.m.rate=0; }")
        for st in sets:
            print(st,await b.ev("""(o)=>{ Object.assign(PG_,o); E.nor=1; const k=E.pw.kid; G.black=0; k.m.t=3.0; k.m.rate=0; for(let i=0;i<20;i++){ k.m.t=3.0; tick(1/120);} const P=k.r.P,ix=k.r.ix; const a=k.palmAt('R'),c=k.palmAt('L'); window.PC=[(a[0]+c[0])/2,(a[1]+c[1])/2+.03,(a[2]+c[2])/2]; { const o_=[]; const qi=PGQ.q,cj=[-qi[0],-qi[1],-qi[2],qi[3]]; const rot=(q,v)=>{const [x,y,z,w]=q,[a,b,c]=v; const ix=w*a+y*c-z*b,iy=w*b+z*a-x*c,iz=w*c+x*b-y*a,iw=-x*a-y*b-z*c; return [ix*w+iw*-x+iy*-z-iz*-y,iy*w+iw*-y+iz*-x-ix*-z,iz*w+iw*-z+ix*-y-iy*-x];}; const zs=(x,y)=>-.9*Math.max(0,y+.02)**2-.35*x*x+.002*Math.sin(y*31+x*9); for(const s of 'LR') for(const f of [1,2,3,4,5]){ const A=P[ix['f'+f+(f===1?'2':'2')+s]],B=P[ix['f'+f+'3'+s]],T=B.map((v,i)=>v+(v-A[i])*.85); o_.push(s+f+':'+[A,B,T].map(v=>{const l=rot(cj,v.map((q,i)=>q-PGQ.p[i])); return (l[0]*1000|0)+','+(l[1]*1000|0)+'高'+((l[2]-zs(l[0],l[1]))*1000).toFixed(0);}).join(' ')); } window.OO=o_.join(' / '); } return OO+' / '+['f22','f13','hand'].map(n=>n+' 相距'+Math.hypot(...[0,1,2].map(i=>P[ix[n+'R']][i]-P[ix[n+'L']][i])).toFixed(3)).join(' '); }""",st))
            for v in ((150,.25),(20,.45),(75,.2)):
                await b.ev("""([a,h])=>{ const k=E.pw.kid,y=(k.bodyYaw()+a)*Math.PI/180; k.m.t=3.0; G.view=()=>({p:[PC[0]+Math.sin(y)*.55,PC[1]+h,PC[2]+Math.cos(y)*.55],t:PC,f:36,dof:0,see:null,raw:1}); G.vo={k:0}; E.nor=1; tick(1/120); E.nor=0; tick(1/240); }""",list(v)); L.append(Image.open(io.BytesIO(await b.p.screenshot())).convert('RGB'))
        row(L,sys.argv[1],6); print(b.err[-2:])
asyncio.run(main())
