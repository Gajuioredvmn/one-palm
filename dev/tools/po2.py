"""直立：他的回合＋連掌＋劍 → r/a.jpg"""
import asyncio,sys; from g import *; import ct_js
W_,H_=300,650
async def go():
    L=[]
    async with GG(W_,H_,1) as b:
        await b.ev(ct_js.JS2); S0="(fv)=>{api.reset(false);G.fv=fv;G.seen={walk:1,turn:1,foe:9,red:1,rip:9};G.co.next();G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(60);G.qi=6;}"
        for k,i in (('chop','tan'),('sweep','shan'),('rise','none')):
            await b.ev(S0,{'w':0}); await b.ev("(k)=>{G.force=[k];G.act='rest';until(()=>G.mode==='foe');until(()=>G.kind===k&&G.t0&&f_.t>0&&f_.t<G.t0-.3&&!h_.b,1500);}",k)
            await b.ev("()=>until(()=>f_.t>=G.t0-.25,300)"); L.append(await b.shot()); await b.ev("(i)=>{until(()=>f_.t>=G.t0-(i==='tan'?.08:.2),300);if(i!=='none')G.inp=i;}",i)
            for q in (6,5,6,8): await b.ev("(q)=>T_(q)",q); L.append(await b.shot())
            if len(L)%8: L+= [L[-1]]*(8-len(L)%8) if False else []
        await b.ev(S0,{'cam':0}); await b.ev("()=>{G.act='chain';until(()=>G.mode==='chain'&&h_.max<3&&h_.t>.3,3000)}")
        for q in (6,14,20,25): await b.ev("(q)=>T_(q)",q); L.append(await b.shot())
        await b.ev(S0,{'cam':0}); await b.ev("()=>{G.act='sword';until(()=>G.shot==='draw',3000);T_(20)}"); L.append(await b.shot())
        for w in ("G.shot==='cut'","G.shot==='after'","G.shot==='sheathe'","G.shot==='fall'"): await b.ev("(w)=>{const f=new Function('return '+w);until(f,600);T_(8)}",w); L.append(await b.shot())
    row(L,'r/po2.jpg',12); q=Image.open('r/po2.jpg'); q.resize((2000,int(q.height*2000/q.width))).save('r/a.jpg',quality=88)
asyncio.run(go())
