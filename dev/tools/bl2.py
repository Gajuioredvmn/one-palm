"""打鬥中，兵器有沒有插在別人身體裡：python3 bladeclip.py st 秒 → 每一種情況幾格、最深幾公分"""
import sys,json; from shot import *
from play import AUTOJS
async def main():
    st,T=sys.argv[1],float(sys.argv[2])
    async with B(f'game.html?test=1&st={st}&pr=.7',w=300,h=520) as b:
        await b.ev("()=>{E.skill=.85;}"); await b.ev(AUTOJS)
        r=await b.ev("""async(T)=>{ window.shots=[]; window.SEPLOG=[]; E.nor=1; for(let i=0;i<9000&&!B.on;i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); }
          const o={}; let n=0,ln=-99; const CP=[['pelvis','spine2',.125],['spine2','spine3',.135],['spine3','head',.09],['head','head',.10],['uarmL','larmL',.05],['larmL','handL',.042],['thighL','shinL',.075],['thighR','shinR',.075],['shinL','footL',.055],['shinR','footR',.055],['uarmR','larmR',.05],['larmR','handR',.042]];
          const segd=(a,b,c,d)=>{ let m=9; for(let i=0;i<=20;i++){ const u=i/20,q=[a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,a[2]+(b[2]-a[2])*u]; const v=[d[0]-c[0],d[1]-c[1],d[2]-c[2]],l=v[0]*v[0]+v[1]*v[1]+v[2]*v[2]; const t=l<1e-9?0:Math.max(0,Math.min(1,((q[0]-c[0])*v[0]+(q[1]-c[1])*v[1]+(q[2]-c[2])*v[2])/l)); m=Math.min(m,Math.hypot(q[0]-c[0]-v[0]*t,q[1]-c[1]-v[1]*t,q[2]-c[2]-v[2]*t)); } return m; };
          for(let i=0;i<T*30&&(B.on||i<30);i++){ tick(1/30); if(i%6===0) await new Promise(r=>setTimeout(r,0)); n++; const U=(B.U||[]).filter(u=>u.pw.on&&u.pw.C.group.visible);
            for(const a of U){ const w=a.pw.w; if(!w||!w.p||w.mode==='drop'||!w.m.visible) continue; const p0=w.k==='pole'?a.pw.tip(-1):a.pw.tip(0), p1=a.pw.tip(1); for(const c of U){ if(c===a) continue; let m=0,k=''; for(const [x,y,R] of CP){ const d=R*c.pw.s-segd(p0,p1,c.pw.bone(x),c.pw.bone(y)); if(d>m){ m=d; k=x; } } if(m>.05){ const nm=x=>x.pw.name; const info=[nm(a),a.pw.m?.n,nm(c),c.pw.m?.n,(m*100).toFixed(1),'d',E.d.toFixed(4),'near',Math.hypot(a.pw.pelvis()[0]-c.pw.pelvis()[0],a.pw.pelvis()[2]-c.pw.pelvis()[2]).toFixed(2),'sky',a.pw.stepSky,c.pw.stepSky,'busy',a.busy,c.busy,'at',a.at===c,'B',B.on,'rate',a.pw.rate,c.pw.rate,'mode',w.mode]; E.sepAll(1/60); const p0b=w.k==='pole'?a.pw.tip(-1):a.pw.tip(0),p1b=a.pw.tip(1); let m2=0; for(const [x,y,R] of CP){ const d=R*c.pw.s-segd(p0b,p1b,c.pw.bone(x),c.pw.bone(y)); if(d>m2) m2=d; } SEPLOG.push([...info,'再推一次剩',(m2*100).toFixed(1)]); } if(m>.025){ const key=[a.d?.n||'老賴',a.pw.m?.n||'走',(a.pw.m?.t||0).toFixed(1),'→',c.d?.n||(c.lai?'老賴':'阿掌'),c.pw.m?.n||'走',k].join(' '), kk=key.replace(/ [\\d.]+ →/,' →'); const q=o[kk]||=[0,0,'']; q[0]++; if(m>q[1]){ q[1]=m; q[2]=(a.pw.m?.t||0).toFixed(2)+'/'+(c.pw.m?.t||0).toFixed(2); } if(m>.05&&n-ln>12&&window.shots.length<16){ ln=n; E.nor=0; tick(1e-5); window.shots.push([kk+' '+(m*100|0),document.querySelector('canvas').toDataURL('image/jpeg',.8)]); E.nor=1; } } } } }
          console.warn('LOG '+JSON.stringify(SEPLOG.slice(0,14))); return JSON.stringify([n,Object.entries(o).sort((a,b)=>b[1][0]-a[1][0]).slice(0,26)]); }""",T)
        n,L=json.loads(r); print('st',st,n,'格'); [print(f'{v[0]}格 深{v[1]*100:.0f}cm {k} @{v[2]}') for k,v in L]
        S=await b.ev("()=>window.shots"); import base64; from PIL import ImageDraw,ImageFont; ims=[]
        for k,d in S: im=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB').resize((300,520)); ImageDraw.Draw(im).text((4,4),k,fill=(255,255,0),font=ImageFont.truetype('/home/claude/fonts/wk.ttf',13)); ims.append(im)
        if ims: row(ims,f'r/bc{st}.png',8)
asyncio.run(main())
