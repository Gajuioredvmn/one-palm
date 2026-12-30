import sys,json; from shot import *
async def main():
    k=sys.argv[1]
    async with B('game.html?test=1&st=1&pr=1',w=300,h=300) as b:
        await b.ev("async()=>{ for(let i=0;i<30;i++){ tick(1/30); await new Promise(r=>setTimeout(r,0)); } }")
        r=await b.ev("""(k)=>{ const C=E.pw[k].C, u=C.u, f=u.uF.value.map(v=>[v.x,v.y,v.z,v.w]), T=u.uFT.value, o={f,T:[T.x,T.y,T.z],lid:u.uLid.value.toArray(),g:{}}; for(const g in C.geos){ const G=C.geos[g],P=G.attributes.position.array,N=G.attributes.normal.array,U=G.attributes.uv.array,I=G.index.array,L=[]; for(let i=0;i<I.length;i+=3){ const q=[I[i],I[i+1],I[i+2]].map(a=>[(P[a*3])/T.x,(P[a*3+1]-T.y)/T.x,(P[a*3+2]-T.z)/T.x,N[a*4],N[a*4+1],N[a*4+2],U[a*2],U[a*2+1],a]); const cx=(q[0][0]+q[1][0]+q[2][0])/3,cy=(q[0][1]+q[1][1]+q[2][1])/3,cz=(q[0][2]+q[1][2]+q[2][2])/3; for(const e of [f[1],f[2]]) if(Math.abs(cx-e[0])<e[2]*1.5&&Math.abs(cy-e[1])<.022&&cz>.02) L.push(q); } if(L.length) o.g[g]=L; } return JSON.stringify(o); }""",k)
        json.dump(json.loads(r),open(f'/tmp/eye_{k}.json','w')); d=json.loads(r); print([ (g,len(v)) for g,v in d['g'].items()]); print([[round(x,4) for x in q] for q in d['f']]); print(d['T'],d['lid'])
asyncio.run(main())
