"""壓進去的過程：python3 pr.py OUT strike|chain lv 't(壓住後的真實秒數)..' [after]   上排遊戲鏡頭、下排貼近"""
import asyncio,sys; from g import *; import ct_js
out,kind,lv=sys.argv[1],sys.argv[2],int(sys.argv[3]); ts=[float(x) for x in sys.argv[4].split(',')]; aft=[float(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else []
async def go():
    async with GG(844,390) as b:
        await b.ev(ct_js.JS2); L=[];M=[]
        await b.ev("()=>{G.joy=[0,1];until(()=>G.mode==='turn');G.joy=[0,0];T_(70);G.qi=6;}")
        if kind=='strike': await b.ev("(lv)=>{G.act='palm';G.want=lv;until(()=>G.mode==='strike',3000);until(()=>G.pr,900);}",lv); h='R'
        else: await b.ev("()=>{G.act='chain';until(()=>G.mode==='chain'&&h_.max<3&&h_.t>.2&&h_.t<.4,3000);for(const x of [.42,.82,1.42]){until(()=>h_.t>=x-.03||G.pr,900);G.inp='tap';T_(1);}until(()=>G.pr,900);}"); h='R'
        for t in ts:
            await b.ev("(t)=>until(()=>!G.pr||G.pr.t>=t-1e-4,400)",t); L.append(await b.shot()); M.append(im(await b.ev("(s)=>shotAt([-1,.25,-.55],.62,38,add_(G.pr?G.pr.c[0][1]:H.rig.get('f31'+s)),844,390)",h)))
            print(t,await b.ev("(s)=>(G.pr?'k'+G.pr.k.toFixed(2)+' b'+G.pr.b.toFixed(2)+' D'+(G.pr.D*100).toFixed(1):'')+' 腕'+(H.rig.info['pw'+s]||0).toFixed(0)+' 臂超'+(H.rig.info['a'+s]||0).toFixed(1)+' 腿超'+((H.rig.info.sL||0)*100).toFixed(1)+','+((H.rig.info.sR||0)*100).toFixed(1)+' '+gap(H,s)+(s==='R'&&G.pr&&G.pr.L.length>1?' | 左 '+gap(H,'L'):'')",h))
        for t in aft:
            await b.ev("(t)=>until(()=>!(G.pr&&G.pr.on)&&(window.q0??=h_.T===G.HS?h_.t:f_.t,(h_.T===G.HS?h_.t:f_.t)>=q0+t),600)",t); L.append(await b.shot()); M.append(im(await b.ev("(s)=>shotAt([-1,.25,-.55],1.1,40,H.rig.get('f31'+s),844,390)",h)))
        row(L+M,f'r/{out}.jpg',len(L))
asyncio.run(go())
