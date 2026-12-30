import sys; from shot import *
async def main():
    async with B('game.html?test=1&st=3&pr=.55',w=390,h=844) as b:
        r=await b.ev("""async()=>{ E.nor=1; E.auto=()=>{}; go(1); for(let i=0;i<60;i++) tick(1/30); const v=W.vil; const bb=f=>{ const P=v.mesh.geometry.attributes.position.array; let a=[9e9,9e9,9e9],c=[-9e9,-9e9,-9e9]; for(let i=f.a;i<f.b;i++) for(let k=0;k<3;k++){ a[k]=Math.min(a[k],P[i*3+k]); c[k]=Math.max(c[k],P[i*3+k]); } return a.map((x,i)=>((x+c[i])/2).toFixed(2)+'±'+((c[i]-x)/2).toFixed(2)).join(' '); };
          const o=[]; o.push('mesh '+v.mesh.geometry.attributes.position.count+' '+v.fur.length); v.fur.forEach((f,i)=>{ if(f.k==='table'||f.k==='stool') o.push(i+f.k+f.g+' '+bb(f)+' c '+f.c.map(x=>x.toFixed(2))); }); ST_.stallAfter(); v.fur.forEach((f,i)=>{ o.push('後 '+i+f.k+f.g+' '+bb(f)+' so '+(f.so||[]).map(x=>x.toFixed(2))); }); return o.join('\\n'); }""")
        print(r); 
asyncio.run(main())
