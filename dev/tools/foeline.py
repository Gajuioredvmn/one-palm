"""敵人儀態總表：python3 foeline.py out [idle|walk|run] [角度] [誰…]：每人一列：站／走 幾格"""
import sys,os; from shot import *; from inkcrowd import AUTOJS
async def main():
    out,mode,ang=sys.argv[1],sys.argv[2],float(sys.argv[3]); WHO=sys.argv[4:] or ['t1','t2','t3','g1','g2','g3','g4','f2','f3']; N=int(os.environ.get('N','8'))
    async with B("game.html?test=1&st=1&nat=1&pr=1.3",w=int(os.environ.get('W','200')),h=int(os.environ.get('HH','260'))) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ S_().fl.cutB=1; }"); await b.ev("async()=>{ E.nor=1; E.auto=null; for(let i=0;i<4000&&!(document.body.dataset.m==='roam'&&E.hotL().length>3);i++){ tick(1/30); E.next=1; if(i%8===0) await new Promise(r=>setTimeout(r,0)); } E.auto=()=>{}; E.autoRoam=p=>{ G.joy=[0,0]; }; for(const t of E.tasks) t.done=true; E.upd=null; for(const k in E.pw) E.pw[k].show(false); document.querySelector('#ui').style.display='none'; }"); S=[]
        for k in WHO:
            await b.ev("""async([k,mode,a])=>{ const f=await KIT_.mkFoe(k,k),p=f.pw,d=f.d,Z=-46,X=ST_.cx(Z)-1; for(const q of E.L) q.show(q===p); p.show(true); p.ghost=true; if(d.w) p.take(d.w==='pole'?'pole':'dao',d.w==='pole'?{mode:d.mode||'two'}:d.wo); else p.take(null); p.idle=d.idle; p.look=null; p.put([X,0,mode==='idle'?Z:Z-3],0); p.C.face.set('glare',1,99); if(d.hx) p.x={fL:d.hx,fR:d.hx}; if(mode==='idle') p.rest(1); else p.go(mode==='run'?4.2:1.3,.05); G.view=()=>{ const q=p.pelvis(),y=a*Math.PI/180; return {p:[q[0]+Math.sin(y)*3.1,1.15,q[2]+Math.cos(y)*3.1],t:[q[0],.92,q[2]],f:42,dof:0}; }; G.vo={k:0}; G.camS=null; window.PF=p; for(let i=0;i<40;i++){ tick(1/60); if(mode!=='idle') p.p[2]+=p.v/60; } }""",[k,mode,ang])
            for i in range(N):
                await b.ev("([mode,g])=>{ E.nor=1; const p=PF; for(let i=0;i<g;i++){ tick(1/60); if(mode!=='idle'){ p.p[2]+=p.v/60; } } E.nor=0; tick(1/480); E.nor=1; }",[mode,40 if mode=='idle' else 7]); im=Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB')
                from PIL import ImageDraw; ImageDraw.Draw(im).text((4,4),k,fill=(255,255,0)); S.append(im)
        row(S,out,N); print(b.err[:3])
asyncio.run(main())
