"""握姿特寫：python3 hand.py NAME hero|foe 'clip' 't,..' ['fx JS']  每個時間拍四個角度（手的前後左右）＋全身"""
import sys; from shot import *
async def main():
    nm,who,ex,ts=sys.argv[1:5]; fx=sys.argv[5] if len(sys.argv)>5 else 't=>({})'; C='H' if who=='hero' else 'F'
    async with B('t_mv.html') as b:
        await b.ev(f"go({int(who=='hero')},{int(who!='hero')})")
        r=await b.ev("""([ex,C,ts,fx])=>{const c=window[C],T=(0,eval)('('+ex+')'),X=(0,eval)('('+fx+')'),O={p:[0,0,0],yaw:0};U.uKey.value=[.2,.5,.8,1.3];c.rig.solve(T,0,O,{dt:-1,...X(0)});c.cloth.reset();window.sh=[];let t=0,o=[];for(const T1 of ts){while(t<T1-1e-4){t+=1/60;c.rig.solve(T,t,O,{dt:1/60,...X(t)});c.cloth.step(1/60,wf,0);}
          const p=c.rig.get('handR'),i=c.rig.info;o.push(T1+': 腕'+i.wR.toFixed(0)+' 扭'+i.tR.toFixed(0)+(i.gR?' 刀柄 '+i.gR:''));const q=c.rig.Q[c.rig.ix.handR];g.sunC=[0,1,0];for(const d of [[.0,.15,1],[-1,.12,.1],[.75,.25,-.75],[.25,1,.35]]){const l=Math.hypot(...d);sh.push(view(330,330,[p[0]+d[0]/l*.62,p[1]+d[1]/l*.62,p[2]+d[2]/l*.62],[p[0],p[1],p[2]],34));}sh.push(view(330,330,[-1.9,1.35,2.3],[0,1.0,.15],38));}return o.join('\\n');}""",[ex,C,[float(x) for x in ts.split(',')],fx]); print(r)
        row([im(x) for x in await b.ev("sh")],f'r/{nm}.jpg',5)
asyncio.run(main())
