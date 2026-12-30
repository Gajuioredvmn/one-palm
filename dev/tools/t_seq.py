"""動作連圖：python3 t_seq.py NAME hero|foe 'JS運算式→tracks' t0,t1.. 'x,y,z,tx,ty,tz,fov[;..]' cols"""
import sys; from shot import *
async def main():
    nm,who,ex,ts,cams=sys.argv[1:6]; cols=int(sys.argv[6]) if len(sys.argv)>6 else 6; C='H' if who=='hero' else 'F'
    async with B('t_mv.html') as b:
        await b.ev(f"go({int(who=='hero')},{int(who!='hero')})"); L=[]
        r=await b.ev("""([ex,C,ts,cams])=>{const c=window[C],T=(0,eval)('('+ex+')'),O={p:[0,0,0],yaw:0};c.rig.solve(T,0,O,{dt:-1});c.cloth.reset();for(let i=0;i<60;i++)c.cloth.step(1/60,wf,0);window.sh=[];let t=0,k=0,o=[],mx=[0,0,0,0];while(k<ts.length){while(t<ts[k]-1e-4){t+=1/60;c.rig.solve(T,t,O,{dt:1/60});c.cloth.step(1/60,wf,0);const q=c.rig.info;['w','a','s'].forEach((n,i)=>{for(const s of 'LR'){if(q[n+s]>mx[i]){mx[i]=q[n+s];o[i]=n+s+'='+q[n+s].toFixed(3)+'@'+t.toFixed(2);}}});}g.sunC=[0,1,c.rig.P[0][2]];for(const v of cams)sh.push(view(480,560,v.slice(0,3),v.slice(3,6),v[6]));k++;}return o.join('  ');}""",[ex,C,[float(x) for x in ts.split(',')],[[float(v) for v in x.split(',')] for x in cams.split(';')]]); print(r)
        L=[im(x) for x in await b.ev("sh")]; row(L,f'r/{nm}.jpg',cols)
asyncio.run(main())
