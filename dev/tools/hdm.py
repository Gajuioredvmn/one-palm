import asyncio,sys; sys.path.insert(0,'/home/claude/wx'); from g import *
async def go():
    async with B('index.html?test=1&map=1&pr=1',200,430) as b:
        await b.ev(JS); print(await b.ev("""async()=>{await CF_('f2');await CF_('f3');await CF_('foe');const o={};
        for(const k of ['foe','f1','f2','f3']){ await CF_(k); const C=CC_[k].C,r={};const J=n=>C.rig.jp[C.rig.ix[n]].map(v=>+v.toFixed(3));r.head=J('head');r.neck=J('neck');
          const q=[];for(let y=1.60;y<1.96;y+=.03){const f=C.front(0,y);q.push(y.toFixed(2)+':'+(f?(()=>{const P=f.G.attributes.position.array;return f.id.reduce((s,i,j)=>s+P[i*3+2]*f.w[j],0).toFixed(3)})():'-'));} r.front=q.join(' ');
          for(const nm of ['skin','hair','solid']){const G=C.geos[nm];if(!G)continue;const P=G.attributes.position.array;let t=0,ty=0,tz=0,n=0,lo=9;const by={};for(let i=0;i<P.length;i+=3){if(P[i+1]>1.70&&Math.abs(P[i])<.12){n++;if(P[i+1]>t){t=P[i+1];tz=P[i+2];}}} r[nm]=[n,+t.toFixed(3),+tz.toFixed(3)];
            // 頂上輪廓：每個 z 的最高點
            const h={};for(let i=0;i<P.length;i+=3)if(P[i+1]>1.66&&Math.abs(P[i])<.035){const z=Math.round(P[i+2]*50)/50;h[z]=Math.max(h[z]||0,P[i+1]);} r[nm+'頂']=Object.entries(h).sort((a,b)=>a[0]-b[0]).map(([z,y])=>z+':'+y.toFixed(3)).join(' ');}
          o[k]=r;} return JSON.stringify(o,null,1)}"""))
asyncio.run(go())
