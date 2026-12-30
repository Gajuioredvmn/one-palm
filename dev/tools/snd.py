import asyncio,sys; from g import *
async def go():
    async with GG(200,200) as b:
        print(await b.ev("""()=>{const s=snd;s.prep();const o={};for(const n of ['pak1','pak2','pak3','fw1','fw2','fw3','tok1','bone1','slap']){const B_=s.B[n];if(!B_){o[n]='無';continue;}const a=B_.getChannelData(0),sr=B_.sampleRate;let e=0,h=0,p=0,l=0,m=0,q=0;for(let i=0;i<a.length;i++){p=Math.max(p,Math.abs(a[i]));e+=a[i]*a[i];l+=(a[i]-l)*(1-Math.exp(-6.283*1000/sr));const d=a[i]-l;h+=d*d;q+=(a[i]-q)*(1-Math.exp(-6.283*250/sr));const w=l-q;m+=w*w;}o[n]=[+(a.length/sr).toFixed(2),'峰'+p.toFixed(2),' 中頻'+(m/e*100).toFixed(0)+'% 高頻佔'+(h/e*100).toFixed(0)+'%'].join(' ');}return o}"""))
asyncio.run(go())
