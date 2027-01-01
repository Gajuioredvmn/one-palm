"""輪到我選招時的鏡頭：每一次輪到都停 2.4 秒，量主角和對手在畫面哪裡、有沒有被擋；python3 cmdq.py st 次數 out"""
import sys,os,json; from shot import *
from play import AUTOJS
async def main():
    st,n,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]; L=[]
    async with B(f"game.html?test=1&st={st}&nat=1&pr=1.4",w=360,h=650) as b:
        await b.ev(AUTOJS); await b.ev("()=>{ const S=S_(); S.wk={g1:[\"belly\"],g2:[\"chest\"],g3:[\"chest\"],g4:[\"face\"],t1:[\"face\"],t2:[\"belly\"],t3:[\"chest\"]}; }")
        await b.ev("()=>{ const r0=E.autoRoam; E.autoRoam=p=>{ const s=S_(), X=(x,z)=>[ST_.cx(z)+x,0,z]; E.goalTo=null; E.goalZ=null; if(s.st===1) E.goalTo='he'; r0(p); }; const a0=E.auto; let w=0,c=0; E.auto=(B,u)=>{ if(B.ovn!==c){ c=B.ovn; w=0; E.shotN=0; } w+=E.d; if(w>2.4&&!E.shotN){ E.shotN=1; E.want=1; } if(w>2.5) a0(B,u); }; }")
        await b.ev("()=>{ window.proj=q=>{ const v=E.cam.position.clone().set(...q).project(E.cam); return [+((v.x*.5+.5)*360).toFixed(0),+((.5-v.y*.5)*650).toFixed(0),+v.z.toFixed(3)]; }; }")
        for _ in range(n):
            r=await b.ev("""async()=>{ E.nor=1; for(let i=0;i<9000&&!E.want;i++){ tick(1/30); if(i%5===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return String(E.err.stack).slice(0,500); if(document.querySelector('#end.on')) return null; } if(!E.want) return null; E.want=0; const u=B.cur,T=B.sel; const o={dbg:[u.pw.pelvis().map(v=>+v.toFixed(1)),T.pw.pelvis().map(v=>+v.toFixed(1)),'cy',+(G.cy).toFixed(0),'cs',B.cs,'mv',B.mv,'drag',G.drag,'dy',G.dy,'zm',G.zm,'fov',+E.cam.fov.toFixed(0),'asp',+E.cam.aspect.toFixed(2)],st:S_().st,t:+G.t.toFixed(0),u:u.n,T:T&&T.n,cam:[E.cam.position.x,E.cam.position.y,E.cam.position.z].map(v=>+v.toFixed(1)),uh:proj(u.pw.head()),uf:proj([u.pw.pelvis()[0],QQ.groundH(u.pw.pelvis()[0],u.pw.pelvis()[2]),u.pw.pelvis()[2]]),Th:T&&proj(T.pw.head()),Tp:T&&proj(T.pw.pelvis()),d:T&&+Math.hypot(u.pw.pelvis()[0]-T.pw.pelvis()[0],u.pw.pelvis()[2]-T.pw.pelvis()[2]).toFixed(1)}; o.fit=[B.fb,B.fh,B.fa,B.fx].map(v=>+v.toFixed(2)); o.near=B.U.filter(v=>v!==u&&v!==T&&v.pw.C.group.visible).map(v=>[v.n,+Math.hypot(v.pw.pelvis()[0]-E.cam.position.x,v.pw.pelvis()[1]-E.cam.position.y,v.pw.pelvis()[2]-E.cam.position.z).toFixed(1),proj(v.pw.pelvis())]).filter(q=>q[1]<2.6); return o; }""")
            if not r or isinstance(r,str): print(r); break
            print(json.dumps(r,ensure_ascii=False),flush=True)
            await b.ev("()=>{ E.nor=0; tick(1/480); E.nor=1; }"); await b.p.wait_for_timeout(40); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=86))).convert('RGB'))
        if L: row(L,out,10)
        print(len(L),b.err[-2:])
asyncio.run(main())
