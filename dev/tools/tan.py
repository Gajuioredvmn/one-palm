import asyncio,sys; from g import *; import ct_js
async def go():
    L=[]
    for nm in sys.argv[1].split(','):
        async with GG(700,394) as b:
            await b.ev(ct_js.JS2)
            await b.ev("(seq)=>{G.joy=[0,1];until(()=>G.mode==='turn',4000);G.joy=[0,0];T_(60);G.seen.foe=9;G.seen.red=1;G.force=seq;G.act='rest';until(()=>G.mode==='foe');}",[nm])
            await b.ev("(nm)=>until(()=>G.kind===nm&&G.sw1&&f_.t>0&&f_.max<9,1500)",nm); await b.ev("()=>{until(()=>f_.t>=G.sw1-.20,200);G.inp='tan';}")
            r=await b.ev("""()=>{const o=[],S=(a,b)=>a.map((v,i)=>v-b[i]);let st=0;window.sh=[];for(let j=0;j<26;j++){T_(1);const g=[];for(const [s,p] of [['R',api.palm()],['L',api.palmL()]]){let m=9,uu=0;for(let u=0;u<=1;u+=.02){const l=Math.hypot(...S(api.blade(u),p));if(l<m){m=l;uu=u;}}g.push(s+(m*100).toFixed(0)+'@'+uu.toFixed(1));}o.push(f_.t.toFixed(3)+(G.stop>0?'停':'')+(h_.T===AN_P()?' P'+h_.t.toFixed(2):'')+' '+g.join(' '));if(G.stop>0&&sh.length<2){const c=api.palm();sh.push(shotAt([-.6,.35,-.8],1.0,38,c,560,394));sh.push(shotAt([1,.3,-.1],1.0,38,c,560,394));}}return o.join(' | ');}""".replace("h_.T===AN_P()?' P'+h_.t.toFixed(2):''","' h'+h_.t.toFixed(2)"))
            print(nm,r); L+=[im(x) for x in await b.ev("sh")]
    if L: row(L,'r/tan.jpg',4)
asyncio.run(go())
