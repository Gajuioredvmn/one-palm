import sys; from shot import *
async def main():
    async with B('game.html?test=1&st=5&pr=1',w=200,h=300) as b:
        r=await b.ev("""()=>{ const o=[]; for(const z of Array.from({length:62},(_,i)=>-14+i*2)){ let s=z+': '; for(let x=-8;x<=8;x+=1){ const X=ST_.cx(z)+x; const sol=window.QQ.solidAt(X,z,.5)?'#':'.'; s+=sol; } o.push(s); } return o.join('\\n'); }""")
        print(r)
asyncio.run(main())
