"""兩人套招連圖：python3 t_duo.py NAME 'hero軌' 'foe軌' d '時間,..' 'cam;..' cols ['額外JS(t)=>fx']"""
import sys; from shot import *
async def main():
    nm,ha,fa,d,ts,cams=sys.argv[1:7]; cols=int(sys.argv[7]) if len(sys.argv)>7 else 6; ex=sys.argv[8] if len(sys.argv)>8 else 't=>({})'
    async with B('t_mv.html') as b:
        await b.ev("go(1,1)")
        r=await b.ev("""([ha,fa,d,ts,cams,ex])=>{const A=(0,eval)('('+ha+')'),Bk=(0,eval)('('+fa+')'),X=(0,eval)('('+ex+')'),o={};window.sh=[];const FO={p:[0,0,d],yaw:180},HO={p:[0,0,0],yaw:0};H.rig.solve(A,0,HO,{dt:-1});F.rig.solve(Bk,0,FO,{dt:-1});H.cloth.reset();F.cloth.reset();for(let i=0;i<50;i++){H.cloth.step(1/60,wf,0);F.cloth.step(1/60,wf,0);}
          let t=0,k=0;while(k<ts.length){while(t<ts[k]-1e-4){t+=1/60;const fx=X(t)||{};if(fx.Hp)HO.p=fx.Hp;H.rig.solve(A,t,HO,{dt:1/60,...fx});F.rig.solve(Bk,t,FO,{dt:1/60});H.cloth.step(1/60,wf,0);F.cloth.step(1/60,wf,0);for(const [n,c] of [['H',H],['F',F]])for(const q of ['wL','wR','aL','aR','sL','sR']){const v=c.rig.info[q],l=q[0]==='w'?58:q[0]==='a'?5:.02;if(v>l&&!(o[n+q]&&o[n+q][0]>v))o[n+q]=[+v.toFixed(2),+t.toFixed(2)];}}
          g.sunC=[0,1,H.rig.P[0][2]+.6];const z=X.foc?X.foc(t):0;for(const v of cams)sh.push(view(440,480,[v[0],v[1],v[2]+(v[7]||0)*t],[v[3],v[4],v[5]+(v[7]||0)*t],v[6]));k++;}return JSON.stringify(o);}""",[ha,fa,float(d),[float(x) for x in ts.split(',')],[[float(v) for v in x.split(',')] for x in cams.split(';')],ex]); print(r)
        row([im(x) for x in await b.ev("sh")],f'r/{nm}.jpg',cols)
asyncio.run(main())
