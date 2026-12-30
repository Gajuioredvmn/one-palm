import sys; from shot import *
async def main():
    async with B('game.html?test=1&st=5&pr=1',w=200,h=300) as b:
        r=await b.ev("""()=>{ const o=[]; for(const z of [-22,-20,-18,14,18,20,40,44,48,52,56,60,64,86,90,94,98]){ let s=z+': '; for(let x=-6;x<=6;x+=1){ const X=ST_.cx(z)+x; const sol=window.QQ.solidAt(X,z,.5)?'#':'.'; s+=sol+(window.QQ.groundH(X,z)).toFixed(1)+' '; } o.push(s); } return o.join('\\n'); }""")
        print(r)
asyncio.run(main())
