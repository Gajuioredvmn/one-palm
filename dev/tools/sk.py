"""騰空一掌連圖：python3 sk.py kind[:m] [n] [外側視角=1]"""
import asyncio,sys; from g import *; import ct_js
W_,H_=300,650
async def go():
    L=[]; n=int(sys.argv[2]) if len(sys.argv)>2 else 12; side=len(sys.argv)>3
    async with GG(W_,H_,1) as b:
        await b.ev(ct_js.JS2)
        import os
        if os.environ.get('AT'): await b.ev('(a)=>{window.AT=a}',[float(x) for x in os.environ['AT'].split(',')])
        for a in sys.argv[1].split(','):
            k,_,m=a.partition(':')
            await b.ev("([k,m])=>{api.reset(false);G.fv={palm:m?7:3,sky:k,cam:0};G.seen={walk:1,turn:1,foe:9,red:1,rip:9};G.co.next();G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(60);G.qi=6;if(window.AT){h_.O.p=[AT[0],0,AT[1]];f_.O.p=[AT[0]+AT[2]*3,0,AT[1]+AT[3]*3];h_.play(h_.T,{k:0,loop:2.8});T_(30);} G.act='palm';G.want=2;until(()=>G.mode==='sky',3000);}",[k,bool(m)])
            r=await b.ev("()=>({k:G.sk.kind,ta:G.sk.ta,te:G.sk.te,kc:G.sk.kicks.map(q=>[q.t,q.s,q.y])})"); print(a,r)
            t0=await b.ev("()=>G.rt"); frames=0
            for i in range(n):
                t=.05+(r['te']-.10-.05)*i/(n-1); await b.ev("(t)=>until(()=>G.mode!=='sky'||h_.t>=t,300)",t)
                L.append(im(await b.ev("()=>{const p=H.rig.get('pelvis');api.A.yaw=G.sk.y1??=api.A.yaw;return shotAt([1,.12,.25],4.2,44,[p[0],p[1],p[2]],300,650)}")) if side else await b.shot())
            print(' 秒',await b.ev("(t)=>G.rt-t",t0))
            for q in (3,8,16): await b.ev("(q)=>T_(q)",q); L.append(await b.shot())
            print(await b.ev("()=>{const s=G.hd;return s+' 腕'+(H.rig.info['pw'+s]||0).toFixed(0)+' 臂超'+(H.rig.info['a'+s]||0).toFixed(1)+' '+gap(H,s)}"))
    row(L,'r/sk.jpg',n+3); q=Image.open('r/sk.jpg'); q.resize((2000,int(q.height*2000/q.width))).save('r/a.jpg',quality=88)
asyncio.run(go())
