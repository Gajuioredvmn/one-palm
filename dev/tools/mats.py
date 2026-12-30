import sys; from shot import *
async def main():
    async with B('game.html?test=1&st=7&pr=.3',w=200,h=300) as b:
        print(await b.ev("""()=>{ const p=E.pw.boy,C=p.C,o={}; const G=C.geos; for(const nm of Object.keys(G)){ const g=G[nm],mi=g.attributes.mi?.array,P=g.attributes.position.array; if(!mi) continue; const m={}; for(let i=0;i<mi.length;i++){ const k=mi[i]; (m[k]??=[0,9,-9,9,-9]); m[k][0]++; m[k][1]=Math.min(m[k][1],P[i*3+1]); m[k][2]=Math.max(m[k][2],P[i*3+1]); m[k][3]=Math.min(m[k][3],P[i*3]); m[k][4]=Math.max(m[k][4],P[i*3]); } o[nm]=m; } const bn={}; { const g=G.wear,bi=g.attributes.bi.array,bw=g.attributes.bw.array,P=g.attributes.position.array; for(let i=0;i<bi.length/4;i++){ let k=0; for(let j=1;j<4;j++) if(bw[i*4+j]>bw[i*4+k]) k=j; const n=C.M.names[bi[i*4+k]]; (bn[n]??=[0,9,-9]); bn[n][0]++; bn[n][1]=Math.min(bn[n][1],P[i*3+1]); bn[n][2]=Math.max(bn[n][2],P[i*3+1]); } } return JSON.stringify(o)+'\\n'+JSON.stringify(bn); }"""))
asyncio.run(main())
