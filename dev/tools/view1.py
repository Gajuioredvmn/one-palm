"""從任一個位置看世界：python3 view1.py st out x,y,z tx,ty,tz fov  （x 是相對村子路中心 X(...)，y 離地）"""
import sys; from shot import *
async def main():
    st,outp=sys.argv[1:3]; p=[float(v) for v in sys.argv[3].split(',')]; t=[float(v) for v in sys.argv[4].split(',')]; f=float(sys.argv[5]) if len(sys.argv)>5 else 50
    async with B(f'game.html?test=1&st={st}&pr=1',w=390,h=600) as b:
        await b.ev("(s)=>{window.stq=s}",st); await b.ev("""([p,t,f])=>{ E.nor=1; for(let i=0;i<60;i++) tick(1/30); const c=ST_.cx, g=W.gh||((x,z)=>0); document.querySelector('#load').className=''; document.body.dataset.m='cine'; if(window.stq) go(+window.stq); for(let i=0;i<30;i++) tick(1/30); H_.black(0,0); const P=[c(p[2])+p[0],0,p[2]],T=[c(t[2])+t[0],0,t[2]]; const gh=QQ.groundH; P[1]=gh(P[0],P[2])+p[1]; T[1]=gh(T[0],T[2])+t[1]; W.view(P[0],P[2]); G.view=()=>({p:P,t:T,f}); G.vo={k:0}; for(let i=0;i<40;i++){ G.view=()=>({p:P,t:T,f}); tick(1/30);} E.nor=0; tick(1/60); }""",[p,t,f]); Image.open(io.BytesIO(await b.p.screenshot())).save(outp); print(b.err[:2])
asyncio.run(main())
