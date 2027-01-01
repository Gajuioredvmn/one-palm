"""看崩山：python3 inkq.py out 'px,py,pz tx,ty,tz f' t1 t2 …"""
import sys; from shot import *; from inkcrowd import boot
async def main():
    async with B("game.html?test=1&st=1&nat=1&pr=1.3",w=int(os.environ.get('W','240')),h=int(os.environ.get('H','430'))) as b:
        await boot(b); await b.ev("()=>{ const O=I_.O,o=E.pw.old; o.show(true); o.r.hat=1; o.take(null); o.put([O[0],0,O[2]],0); o.idle='i_back'; o.look=null; o.x=null; o.rest(1); for(let i=0;i<20;i++) tick(1/30); I_.U_.uPr.value=1; I_.quake(); window.TQ=0; }"); S=[]; p,t,f=sys.argv[2].split(' ')
        await b.ev("([p,t,f])=>{ const O=I_.O; G.view=()=>({p:[O[0]+p[0],p[1],O[2]+p[2]],t:[O[0]+t[0],t[1],O[2]+t[2]],f}); G.vo={k:0}; G.camS=null; }",[[float(x) for x in p.split(',')],[float(x) for x in t.split(',')],float(f)])
        for T in sys.argv[3:]: await b.ev("(T)=>{ E.nor=1; while(TQ<T){ tick(1/40); TQ+=1/40; } E.nor=0; tick(1/480); E.nor=1; }",float(T)); S.append(Image.open(io.BytesIO(await b.p.screenshot())).convert('RGB'))
        print(b.err[:4]); row(S,sys.argv[1],int(os.environ.get('C','8')))
asyncio.run(main())
