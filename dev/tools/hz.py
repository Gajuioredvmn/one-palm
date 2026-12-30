"""手的大特寫：python3 hz.py NAME hero|foe clip t side cams(; 分隔 dx,dy,dz 方向) [dist]"""
import sys; from shot import *
async def main():
    nm,who,ex,t,sd,cams=sys.argv[1:7]; R=float(sys.argv[7]) if len(sys.argv)>7 else .42; C='H' if who=='hero' else 'F'
    async with B('t_mv.html') as b:
        await b.ev(f"go({int(who=='hero')},{int(who!='hero')})")
        await b.ev("""([ex,C,T1,sd,cams,R])=>{const c=window[C],T=(0,eval)('('+ex+')'),O={p:[0,0,0],yaw:0};U.uKey.value=[-.5,.4,.75,.9]; U.uSun.value.length&&(U.uSun.value=[-.75,.62,.22]);c.rig.push=0;c.rig.solve(T,0,O,{dt:-1});c.cloth.reset();let t=0;while(t<T1-1e-4){t+=1/60;c.rig.solve(T,t,O,{dt:1/60});c.cloth.step(1/60,wf,0);}
          const m=c.rig.get?c.rig.get('f31'+sd):null,p=m||c.rig.get('hand'+sd);window.sh=[];g.sunC=[0,1,0];for(const d of cams){const l=Math.hypot(...d);sh.push(view(560,560,[p[0]+d[0]/l*R,p[1]+d[1]/l*R,p[2]+d[2]/l*R],p,34));}}""",[ex,C,float(t),sd,[[float(x) for x in c.split(',')] for c in cams.split(';')],R])
        row([im(x) for x in await b.ev("sh")],f'r/{nm}.jpg',4)
asyncio.run(main())
