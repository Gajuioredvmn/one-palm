"""敵人出刀連圖：每 .07 秒一格"""
import asyncio,sys; from g import *; import ct_js
START="""(fv)=>{api.reset(false);G.fv=fv;G.seen={walk:1,turn:1,foe:9,red:1,rip:9};G.co.next();G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(60);G.qi=6;}"""
async def go():
    L=[]
    async with GG(380,420) as b:
        await b.ev(ct_js.JS2)
        for k,fv in [(x.split(':')[0],dict(w=int(x.split(':')[1]),wr=int(x.split(':')[1]),wt=int(x.split(':')[1]))) for x in sys.argv[1].split(',')]:
            await b.ev(START,fv); await b.ev("(k)=>{G.force=[k];G.act='rest';until(()=>G.mode==='foe');until(()=>G.kind===k&&G.t0&&f_.t>0&&f_.t<.05,1500);}",k); T0=await b.ev("()=>G.t0"); n=10
            for i in range(n):
                t=.06+(T0+.14-.06)*i/(n-1); await b.ev("(t)=>until(()=>f_.t>=t||G.mode!=='foe',300)",t); await b.ev("()=>{G.ink=null}"); L.append(im(await b.ev("()=>{api.A.yaw=f_.O.yaw;const p=[f_.O.p[0]+Math.sin(f_.O.yaw/57.3)*.5,f_.O.p[1]+1.02,f_.O.p[2]+Math.cos(f_.O.yaw/57.3)*.5];return shotAt([%s],2.9,42,p,380,420)}"%(sys.argv[2] if len(sys.argv)>2 else '-1,.2,.75'))))
    row(L,'r/fm.jpg',10); from PIL import Image as I; q=I.open('r/fm.jpg'); q.resize((2000,int(q.height*2000/q.width))).save('r/a.jpg',quality=88)
asyncio.run(go())
