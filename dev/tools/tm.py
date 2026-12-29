"""按早按晚各會怎樣：以「外圈收到裡圈」那一格為 0，單位毫秒"""
import asyncio,sys; from g import *
async def go():
    async with GG(240,140) as b:
        for kind in ('chop','sweep','rise','thrust','smash'):
            o=[]
            for how in (['tan','shan'] if kind!='smash' else ['hold','tap','shan']):
                row_=[]
                for ms in (-600,-450,-300,-200,-120,-60,0,60,120,170,220,260):
                    r=await b.ev("""([kind,how,ms])=>{api.reset(false);G.seen={walk:1,turn:1,foe:9,red:1};G.co.next();G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(50);G.force=[kind];G.act='rest';until(()=>G.mode==='foe');G.hp=100;const w=how==='shan'?'shan':'tan'; let n=0,cl=null,pr=0,T0=null;
                      // 先跑一次找出收圈的真實時間
                      const tgt=()=>{ if(kind==='smash') return G.t0-.055-.022-.035; return G.t0-.022-.035; };
                      let est=null; while(n++<900){ T_(1); if(G.mode!=='foe')break; if(G.kind===kind&&G.t0&&f_.t>0&&f_.max<9){ const d=(tgt()-f_.t)/(f_.rate||1); if(cl===null){ if(ms<0){ if(!pr&&d*1000<=-ms){ pr=1; G.inp=w; if(w==='tan'){G.dnT=1;G.dnAt=G.rt;} if(how==='tap'){ T_(3); G.dnT=0;G.upT=1;} } if(d<=0) cl=G.rt; } else if(d<=0) cl=G.rt; } if(cl!==null&&!pr&&(G.rt-cl)*1000>=ms){ pr=1; G.inp=w; if(w==='tan'){G.dnT=1;G.dnAt=G.rt;} if(how==='tap'){T_(3);G.dnT=0;G.upT=1;} } } if(G.ps>0||G.hp<100||G.stuck) break; } T_(4); const r=G.hp<80?'砍':G.hp<100?'架':G.ps>=18?'彈':'閃'; G.dnT=0; return r; }""",[kind,how,ms]); row_.append(r)
                o.append(how+' '+' '.join(row_))
            print(kind,' | '.join(o))
asyncio.run(go())
