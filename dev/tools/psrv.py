"""擺姿勢用的常駐頁：python3 psrv.py &；丟 /tmp/ps/in.json（用 ps.py）"""
import os,json,time,asyncio; from shot import *
from play import AUTOJS
from PIL import ImageDraw,ImageFont
F=ImageFont.truetype('/home/claude/fonts/wk.ttf',14); D='/tmp/ps'; os.makedirs(D,exist_ok=True)
SHOT="""async(q)=>{ const p=E.pw[q.who]; if(!p) throw '沒有 '+q.who; if(q.js) (new Function('p','q',q.js))(p,q); for(const k in E.pw){ E.pw[k].show(k===q.who||(q.with||[]).includes(k)); } const X=ST_.cx(q.z??-24)+(q.x||0); const O=[X,0,q.z??-24];
 if(!q.stay){ p.look=null; p.put(O,q.yaw||0); if(q.set) q.set; if(q.v){ p.go(q.v,.2); } else if(q.idle){ p.idle=q.clip; p.rest(1); p.m.t=q.t||0; } else if(q.clip) p.play(q.clip,{t:Math.max(0,(q.t||0)-.6),k:0,rate:1,yaw:q.yaw||0,to:99}); }
 E.nor=1; const n=q.n??36; for(let i=0;i<n;i++){ if(q.v){ p.yaw=q.yaw||0; p.vel=[0,q.v]; p.v=p.vT=q.v; const f=[Math.sin((q.yaw||0)*Math.PI/180),Math.cos((q.yaw||0)*Math.PI/180)]; p.p=[p.p[0]+f[0]*q.v/60,0,p.p[2]+f[1]*q.v/60]; p.p[1]=QQ.surfH(p.p[0],p.p[2]); } if(q.each) (new Function('p','i',q.each))(p,i); tick(1/60); if(i%10===0) await new Promise(r=>setTimeout(r,0)); }
 const im=[]; for(const a of (q.ang||[25,-60])){ const s=p.bone(q.bone||'spine2'),y=(p.bodyYaw()+a)*Math.PI/180,d=(q.D||1.7)*p.s,c=E.cam.clone(); c.position.set(s[0]+Math.sin(y)*d,s[1]+(q.up??.12),s[2]+Math.cos(y)*d); c.lookAt(s[0],s[1]+(q.dy??-.08),s[2]); c.fov=q.f||50; c.aspect=innerWidth/innerHeight; c.updateProjectionMatrix(); c.updateMatrixWorld(true); c.matrixWorldInverse.copy(c.matrixWorld).invert(); E.gfx.dof.value.y=0; W.view(c.position.x,c.position.z,s[0],s[2]); E.gfx.render(E.sc,c); im.push(E.gfx.r.domElement.toDataURL('image/jpeg',.88)); }
 let cl=null; try{ cl=q.clp===0?null:CLIPX(p); }catch(e){ cl=String(e); } return {im,cl,n:(p.m?p.m.n+' '+p.m.t.toFixed(2):'走')}; }"""
async def boot(b):
    await b.p.add_script_tag(path='/tmp/t_bvh.js'); await b.ev(AUTOJS); await b.ev("async()=>{ for(let s=0;s<10;s++) await need(s); E.nor=1; E.auto=null; E.enc=null; E.upd=null; E.tasks.length=0; for(let i=0;i<30;i++) tick(1/30); E.tasks.length=0; E.upd=null; E.view0=1; document.querySelector('#ui').style.display='none'; const L=document.querySelector('#lb'); if(L) L.style.display='none'; G.black=0; H_.black(0,0); H_.sayEnd(); }")
async def main():
    while True:
        async with B(f"game.html?test=1&st={os.environ.get('ST','5')}&pr=1.2",w=300,h=400) as b:
            await boot(b); print('好了',await b.ev("()=>Object.keys(E.pw).join()"),flush=True); open(D+'/ready','w').write('1')
            while True:
                if not os.path.exists(D+'/in.json'): await asyncio.sleep(.15); continue
                await asyncio.sleep(.05); q=json.load(open(D+'/in.json')); os.remove(D+'/in.json'); out={}
                if q.get('reload'): os.remove(D+'/ready') if os.path.exists(D+'/ready') else 0; json.dump({'ok':1},open(D+'/out.tmp','w')); os.rename(D+'/out.tmp',D+'/out.json'); break
                try:
                    if q.get('size'): await b.p.set_viewport_size({'width':q['size'][0],'height':q['size'][1]}); await b.ev("()=>{dispatchEvent(new Event('resize'));}")
                    if q.get('js'): out['r']=await b.ev(q['js'])
                    L=[]; out['c']=[]
                    for s in q.get('shots',[]):
                        r=await b.ev(SHOT,s); t=(s.get('tag') or s['who'])+' '+r['n']; cl=r['cl']; out['c'].append([t,cl])
                        for i,u in enumerate(r['im']): m=im(u).convert('RGB'); ImageDraw.Draw(m).text((4,3),t if i==0 else ' '.join(f'{k}{v[0]}' for k,v in (cl or {}).items() if isinstance(v,list) and v[0]>.8) if isinstance(cl,dict) else '',fill=(255,240,90),font=F); L.append(m)
                    if L: row(L,q['out'],q.get('cols',8))
                    out['err']=b.err[-2:]
                except Exception as e: out['x']=str(e)[:900]
                json.dump(out,open(D+'/out.tmp','w'),ensure_ascii=False); os.rename(D+'/out.tmp',D+'/out.json')
asyncio.run(main())
