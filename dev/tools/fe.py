"""敵人用環境：python3 fe.py vault|fell 輸入(none|shan|tan) 秒列表 [外側]"""
import asyncio,sys; from g import *; import ct_js
W_,H_=300,650
async def go():
    L=[]
    async with GG(W_,H_,1) as b:
        await b.ev(ct_js.JS2)
        for a in sys.argv[1].split(','):
            k,inp=a.split(':'); await b.ev("()=>{api.reset(false);G.fv={};G.seen={walk:1,turn:1,foe:9,red:1,rip:9,fell:1};G.co.next();G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(60);G.qi=6;}")
            await b.ev("(k)=>{G.force=[k];G.act='rest';until(()=>G.mode==='foe',3000);T_(+(new URLSearchParams(location.search).get('w')||6))}",k); w=int(sys.argv[4]) if len(sys.argv)>4 else 0; await b.ev('(w)=>T_(w)',w); n=int(sys.argv[2]); st=float(sys.argv[3]); hp=await b.ev("()=>G.hp")
            for i in range(n):
                await b.ev("([n,inp])=>{for(let i=0;i<n;i++){if(inp!=='none'&&G.aim&&!G.dn_){if(inp==='tan'&&G.aim.k==='hold'){if(G.aim.u>.62){G.inp='tan';G.dnT=1;G.dn_=1;}}else if(G.aim.u>.86){G.inp=inp;G.dn_=1;}}if(G.dn_&&G.dnT&&G.aim&&G.aim.u>=.99){G.dnT=0;}T_(1);}}",[round(st*60),inp]); L.append(await b.shot())
            print(a,await b.ev("()=>[G.mode,G.hp,G.cut,G.br.length]"),hp); await b.ev("()=>{G.dn_=0;G.dnT=0}")
    row(L,'r/fe.jpg',n); q=Image.open('r/fe.jpg'); q.resize((2000,int(q.height*2000/q.width))).save('r/a.jpg',quality=88)
asyncio.run(go())
