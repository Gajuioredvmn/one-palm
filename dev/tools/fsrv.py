"""拍片用的常駐頁：(WEB=… ST=7 python3 fsrv.py &)；丟 /tmp/fs/in.json（用 fs.py）
{js:'先跑的',cam:[px,py,pz,tx,ty,tz,fov]|'game',n:張數,gap:每張隔幾秒,dt:1/30,each:'每步跑 (t)',out:'x.jpg',cols:10,size:[w,h]}"""
import os,json,time,asyncio,sys; from shot import *
from play import AUTOJS
from PIL import ImageDraw,ImageFont
F=ImageFont.truetype('/home/claude/fonts/wk.ttf',14); D=os.environ.get('FD','/tmp/fs'); os.makedirs(D,exist_ok=True)
RUN="""async(q)=>{ const im=[]; if(q.js) await (new (Object.getPrototypeOf(async function(){}).constructor)(q.js))(); const dt=q.dt||1/60, N=Math.max(1,Math.round(((q.gapjs?(0,eval)(q.gapjs):q.gap)||.1)/dt)); let t=0; const ea=q.each?new Function('t',q.each):null, cf=typeof q.cam==='string'&&q.cam!=='game'?new Function('t','return '+q.cam):null;
 if(q.cam&&q.cam!=='game'){ const vv=()=>{ const a=cf?cf(t):q.cam; return {p:[a[0],a[1],a[2]],t:[a[3],a[4],a[5]],f:a[6]||50,dof:0}; }; G.view=vv; G.vo={k:0}; G.camS=null; G.cutT=0; E.nor=1; tick(1/2000); }
 for(let k=0;k<(q.n??1);k++){ if(k||q.pre){ const M=k?N:Math.round(q.pre/dt); E.nor=1; for(let i=0;i<M;i++){ if(ea) ea(t); tick(dt); t+=dt; if(i%6===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return {im,e:String(E.err.stack).slice(0,900)}; } }
  E.nor=0; tick(1/2000); E.nor=1; im.push([t.toFixed(2),q.ui?await window.SHOT_():document.querySelector('#c').toDataURL('image/jpeg',.9)]); }
 return {im}; }"""
async def shot64(b): import_=__import__('base64'); return 'data:image/jpeg;base64,'+import_.b64encode(await b.p.screenshot(type='jpeg',quality=88)).decode()
async def main():
    while True:
        async with B(f"game.html?test=1&st={os.environ.get('ST','7')}&pr=1",w=300,h=600) as b:
            await b.p.add_script_tag(path='/tmp/t_bvh.js'); import base64; await b.p.expose_function('SHOT_',lambda: shot64(b)); await b.ev(AUTOJS); await b.ev("async()=>{ for(let s=0;s<10;s++) await need(s); window.AU_=E.auto; E.auto=null; E.nor=1; E.tasks.length=0; for(let i=0;i<20;i++) tick(1/30); E.tasks.length=0; E.upd=null; E.enc=null; H_.black(0,0); H_.sayEnd(); }"); print('好了',flush=True); open(D+'/ready','w').write('1')
            while True:
                if not os.path.exists(D+'/in.json'): await asyncio.sleep(.1); continue
                await asyncio.sleep(.05); q=json.load(open(D+'/in.json')); os.remove(D+'/in.json'); out={}
                if q.get('reload'): os.path.exists(D+'/ready') and os.remove(D+'/ready'); json.dump({'ok':1},open(D+'/out.tmp','w')); os.rename(D+'/out.tmp',D+'/out.json'); break
                try:
                    if q.get('size'): await b.p.set_viewport_size({'width':q['size'][0],'height':q['size'][1]}); await b.ev("()=>{dispatchEvent(new Event('resize'));}")
                    if q.get('ev'): out['r']=await b.ev(q['ev'])
                    if q.get('out'):
                        r=await b.ev(RUN,q); L=[]
                        for t,u in r['im']: m=im(u).convert('RGB'); ImageDraw.Draw(m).text((4,3),t,fill=(255,240,90),font=F); L.append(m)
                        if L: row(L,q['out'],q.get('cols',8))
                        out['e']=r.get('e')
                    out['err']=b.err[-3:]
                except Exception as e: out['x']=str(e)[:900]
                json.dump(out,open(D+'/out.tmp','w'),ensure_ascii=False); os.rename(D+'/out.tmp',D+'/out.json')
asyncio.run(main())
