import asyncio,sys; sys.path.insert(0,'/home/claude/wx'); from g import *
async def go():
    async with B('index.html?test=1&map=1&pr=1',200,430) as b:
        await b.ev(JS); print(await b.ev("""()=>{const b_=W_.board;T_(10);h_.O.p=[b_[0]-.9,h_.O.p[1],b_[1]-1.0];T_(20);G.inp='use';const o=[];for(let i=0;i<30;i++){let e='';try{T_(1);}catch(x){e=x.stack.slice(0,300)}o.push([G.mode,+G.d.toFixed(4),api.cam.position.toArray().map(v=>+v.toFixed(2)).join(','),e].join(' '));}return o.filter((v,i)=>i<4||i>26).join('\\n')}"""))
asyncio.run(go())
