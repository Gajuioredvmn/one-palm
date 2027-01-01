"""看水墨舞台：python3 inkview.py out 'JS 先做的事' 'px,py,pz tx,ty,tz f' …（以台子中心為原點）"""
import sys; from shot import *; from inkcrowd import boot
async def main():
    async with B("game.html?test=1&st=1&nat=1&pr=1.3",w=int(os.environ.get('W','300')),h=int(os.environ.get('H','540'))) as b:
        await boot(b); await b.ev("()=>{ const O=I_.O,o=E.pw.old; o.show(true); o.r.hat=1; o.take(null); o.put([O[0],0,O[2]],0); o.idle='i_back'; o.look=null; o.x=null; o.rest(1); const P=[[-2.3,2.6,'t1'],[2.2,3.0,'t2'],[-.9,4.6,'t3'],[1.5,5.0,'g1']]; for(const [x,z,k] of P){ const p=F_[k]; p.show(true); p.idle='f_guard2'; p.put([O[0]+x,0,O[2]+z],180-x*12); p.rest(1); } I_.set().cu.uK.value.x=1; for(let i=0;i<20;i++) tick(1/30); }"); S=[]
        await b.ev("async()=>{ %s }"%sys.argv[2])
        for v in sys.argv[3:]:
            p,t,f=v.split(' '); await b.ev("([p,t,f])=>{ const O=I_.O; G.view=()=>({p:[O[0]+p[0],p[1],O[2]+p[2]],t:[O[0]+t[0],t[1],O[2]+t[2]],f}); G.vo={k:0}; G.camS=null; E.nor=1; tick(1/480); E.nor=0; tick(1/480); E.nor=1; }",[[float(x) for x in p.split(',')],[float(x) for x in t.split(',')],float(f)]); S.append(Image.open(io.BytesIO(await b.p.screenshot())).convert('RGB'))
        print(b.err[:4]); row(S,sys.argv[1],int(os.environ.get('C','6')))
asyncio.run(main())
