"""演到哪拍到哪：每隔幾秒，把畫面上每個人單獨拍近（前左、前右兩個角度）。
python3 cast.py st 秒數 間隔 [只拍誰,誰] → r/cast_{st}_{誰}.jpg；ONLY=1 只拍有說話／有動作的
環境：DT 每格秒、W H、T0 從第幾秒開始"""
import sys,os,base64; from shot import *
from play import AUTOJS
from PIL import ImageDraw,ImageFont
F=ImageFont.truetype('/home/claude/fonts/wk.ttf',13)
async def main():
    st,dur,gap=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); who=sys.argv[4].split(',') if len(sys.argv)>4 else None; T0=float(os.environ.get('T0','0')); W,H=int(os.environ.get('W','250')),int(os.environ.get('H','330')); D={}
    async with B(f"game.html?test=1&st={st}&pr=1.3",w=W,h=H) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ document.querySelector('#ui').style.display='none'; E.sqN=6; E.trainN=3; const r0=E.autoRoam; E.autoRoam=p=>{ const s=S_(); E.goalTo=null; E.goalZ=null; if(s.st===1) E.goalTo='he'; r0(p); }; }")
        t=0; n0=0
        while t<dur:
            r=await b.ev("""async([gap,who,skip])=>{ E.nor=1; const N=Math.max(1,Math.round(gap*30)); for(let i=0;i<N;i++){ tick(1/30); if(i%5===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return {err:String(E.err.stack)}; } if(skip) return {o:[],st:S_().st};
              const o=[]; for(const p of E.L){ if(!p.on||!p.C.group.visible||who&&!who.includes(p.k)) continue; const q=p.bone('spine2'),c0=E.cam.position; const f=E.cam.getWorldDirection(new THREE.Vector3()); const v=[q[0]-c0.x,q[1]-c0.y,q[2]-c0.z],dd=v[0]*f.x+v[1]*f.y+v[2]*f.z; if(!who&&(dd<.2||dd>16)) continue; const im=[]; for(const a of [32,-38]){ const y=(p.bodyYaw()+a)*Math.PI/180,D=1.85*p.s,c=E.cam.clone(); c.position.set(q[0]+Math.sin(y)*D,q[1]+.12,q[2]+Math.cos(y)*D); c.lookAt(q[0],q[1]-.02,q[2]); c.fov=48; c.aspect=E.cam.aspect; c.updateProjectionMatrix(); c.updateMatrixWorld(true); c.matrixWorldInverse.copy(c.matrixWorld).invert(); const vis=E.L.map(x=>x.C.group.visible); E.L.forEach(x=>{ if(x!==p&&Math.hypot(x.pelvis()[0]-q[0],x.pelvis()[2]-q[2])<3) x.C.group.visible=false; }); E.gfx.dof.value.y=0; E.gfx.render(E.sc,c); im.push(E.gfx.r.domElement.toDataURL('image/jpeg',.82)); E.L.forEach((x,i)=>x.C.group.visible=vis[i]); } o.push([p.k,(p.m?p.m.n+' '+p.m.t.toFixed(2):'走')+(p.ovr?' 練':''),im]); } return {o,st:S_().st,t:G.t,say:document.querySelector('#say.on p')?.textContent||''}; }""",[gap,who,t<T0])
            t+=gap
            if r.get('err'): print(r['err'][:900]); break
            for k,n,ims in r['o']:
                for i,u in enumerate(ims):
                    m=im(u).convert('RGB'); ImageDraw.Draw(m).text((4,3),f'{t:.1f} {n}',fill=(255,240,90),font=F); D.setdefault(k,[]).append(m)
            if str(r['st'])!=st and os.environ.get('STOP','1')=='1': print('到 st',r['st'],'@',round(t,1)); break
        for k,L in D.items():
            c=10; nm=f'r/cast_{st}_{k}.jpg'; w,h=L[0].size; S=Image.new('RGB',(w*c,h*((len(L)+c-1)//c))); [S.paste(m,(i%c*w,i//c*h)) for i,m in enumerate(L)]; S.save(nm,quality=86); print(nm,len(L),S.size)
        print(b.err[-3:])
asyncio.run(main())
