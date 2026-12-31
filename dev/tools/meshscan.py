"""演一遍，用模型真正的表面量每個人手臂穿進身體多深：python3 meshscan.py st 秒數 [每幾格量一次] [誰,誰]
→ 印表＋r/ms_{st}.jpg（最嚴重的，正面、側面各一張）"""
import sys,os,json; from shot import *
from play import AUTOJS
from PIL import ImageDraw,ImageFont
F=ImageFont.truetype('/home/claude/fonts/wk.ttf',14)
async def main():
    st,dur=sys.argv[1],float(sys.argv[2]); ev=int(sys.argv[3]) if len(sys.argv)>3 else 5; who=sys.argv[4].split(',') if len(sys.argv)>4 else None
    async with B(f"game.html?test=1&st={st}&pr=1.2",w=300,h=400) as b:
        await b.p.add_script_tag(path='/tmp/t_bvh.js'); await b.ev(AUTOJS); await b.ev("()=>{ document.querySelector('#ui').style.display='none'; E.sqN=6; E.trainN=3; const r0=E.autoRoam; E.autoRoam=p=>{ const s=S_(); E.goalTo=null; E.goalZ=null; if(s.st===1) E.goalTo='he'; r0(p); }; window.MS={}; }")
        t=0
        while t<dur:
            r=await b.ev("""async([ev,who,st0])=>{ E.nor=1; const N=60; for(let i=0;i<N;i++){ tick(1/30); if(i%5===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return {err:String(E.err.stack)}; if(i%ev) continue; const c=E.cam.position;
              for(const p of E.L){ if(!p.on||!p.C.group.visible||who&&!who.includes(p.k)) continue; const q=p.pelvis(); if(Math.hypot(q[0]-c.x,q[2]-c.z)>14) continue; const o=CLIPX(p),n=(p.m?p.m.n:'走')+(p.ovr?'練':''); for(const k in o){ const d=o[k][0]; if(d<1.2||o[k][1]<3) continue; const key=p.k+'|'+n+'|'+k, m=MS[key]||=[0,0,0,'','','']; m[0]++; if(d>m[1]){ m[1]=d; m[2]=o[k][1]; m[3]=o[k][2]; m[4]=(p.m?p.m.t.toFixed(2):'')+'@'+G.t.toFixed(1); if(d>2.2&&(m[6]||0)<d-.8){ m[6]=d; const im=[]; for(const a of [25,-60]){ const y=(p.bodyYaw()+a)*Math.PI/180,D=1.6*p.s,s=p.bone('spine2'),cc=E.cam.clone(); cc.position.set(s[0]+Math.sin(y)*D,s[1]+.15,s[2]+Math.cos(y)*D); cc.lookAt(s[0],s[1]-.05,s[2]); cc.fov=50; cc.updateProjectionMatrix(); cc.updateMatrixWorld(true); cc.matrixWorldInverse.copy(cc.matrixWorld).invert(); const vis=E.L.map(x=>x.C.group.visible); E.L.forEach(x=>{ if(x!==p) x.C.group.visible=false; }); E.gfx.dof.value.y=0; E.gfx.render(E.sc,cc); im.push(E.gfx.r.domElement.toDataURL('image/jpeg',.82)); E.L.forEach((x,i)=>x.C.group.visible=vis[i]); } m[5]=im; } } } } } return {st:S_().st}; }""",[ev,who,st])
            t+=2
            if r.get('err'): print(r['err'][:900]); break
            if str(r['st'])!=st: print('到 st',r['st'],'@',t); break
        M=await b.ev("()=>MS"); json.dump({k:v[:5] for k,v in M.items()},open(f'r/ms_{st}.json','w'),ensure_ascii=False); L=sorted(M.items(),key=lambda x:-x[1][1]); ims=[]
        for k,v in L[:45]: print(f'{v[1]:5.1f}公分 {v[0]:3d}次 {v[2]:4d}點 {v[3]:7s} {k}  {v[4]}')
        for k,v in L[:24]:
            if v[5]:
                for u in v[5]: m=im(u).convert('RGB'); ImageDraw.Draw(m).text((4,3),f'{k} {v[1]}',fill=(255,240,90),font=F); ims.append(m)
        if ims:
            w,h=ims[0].size; c=8; S=Image.new('RGB',(w*c,h*((len(ims)+c-1)//c))); [S.paste(m,(i%c*w,i//c*h)) for i,m in enumerate(ims)]; S.save(f'r/ms_{st}.jpg',quality=85); print(S.size)
        print(b.err[-3:])
if __name__=='__main__': asyncio.run(main())
