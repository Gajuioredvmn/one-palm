"""兩手拿扁擔：扁擔、兩隻手有沒有跑到背後；扁擔離身體骨頭多近"""
import sys,os; from shot import *
from play import AUTOJS
async def main():
    async with B(f"game.html?test=1&st={os.environ.get('ST','8')}&pr=.5",w=200,h=300) as b:
        await b.ev(AUTOJS); await b.ev('()=>{E.skill=.7;}')
        r=await b.ev("""async(T)=>{ E.nor=1; const K={}; let n=0; for(let i=0;i<60*T;i++){ tick(1/60); if(i%30===0) await new Promise(r=>setTimeout(r,0)); const p=E.pw.lai; if(!p||!p.on||!p.m||!B.on||!p.w||p.w.mode!=='two'||!p.w.p||!p.r.pole) continue; n++; const pv=p.pelvis(),ch=p.bone('spine3'),y=p.bodyYaw()*Math.PI/180,f=[Math.sin(y),Math.cos(y)],fr=q=>(q[0]-pv[0])*f[0]+(q[2]-pv[2])*f[1],rt=q=>(q[0]-pv[0])*f[1]-(q[2]-pv[2])*f[0]; const L=fr(p.bone('handL')),R=fr(p.bone('handR')),lx=rt(p.bone('handL')),rx=rt(p.bone('handR')); const a=p.tip(-1),c=p.tip(1); let bx=9,bf=0; for(let j=0;j<=40;j++){ const q=[0,1,2].map(k=>a[k]+(c[k]-a[k])*j/40); if(q[1]<pv[1]-.35||q[1]>ch[1]+.1) continue; const x=Math.abs(rt(q)); if(x<bx){bx=x;bf=fr(q);} } const add=(k,v)=>{ const o=K[k]||=[0,9,0]; o[0]++; if(v<o[1]){o[1]=+v.toFixed(3);o[2]=+p.m.t.toFixed(2);} }; if(bx<.12&&bf<0) add(p.m.n+' 扁擔在背後',bf); if(L<-.10&&Math.abs(lx)<.16) add(p.m.n+' 左手在背後',L); if(R<-.10&&Math.abs(rx)<.16) add(p.m.n+' 右手在背後',R); } return [n,K]; }""",float(os.environ.get('T','200'))); print(r[0]); [print('  ',k,v) for k,v in sorted(r[1].items(),key=lambda x:-x[1][0])]; print(b.err[-2:])
asyncio.run(main())
