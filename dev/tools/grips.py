"""所有握兵器的動作：每 0.05 秒量一次，列出刃向誤差、手腕、前臂扭轉超標的時刻"""
from shot import *
CL={'foe':[('架式','AN.FOE.idle',2.5,''),('直劈',"AN.swing('chop').T",1.05,''),('橫掃',"AN.swing('sweep').T",.95,''),('突刺',"AN.swing('thrust').T",1.25,''),('上撩',"AN.swing('rise').T",.8,''),('躍劈',"AN.swing('smash').T",1.,'two'),('卡刀','AN.STUCK',1.5,'two'),('發狠','AN.RAGE',1.7,''),('彈開','AN.recoil("chop")',1.5,''),('收刀','AN.settle("chop").T',.7,''),('站起','AN.RISE',.95,''),('拔刀','AN.PULL',1.2,''),('擋掌','MS.GUARDS',1.42,''),('僵住','MS.STUN',1,''),('跪倒','MS.COLLAPSE',1.4,''),('一成','HT.foeHit(1)',3,''),('五成','HT.foeHit(2)',3,''),('走','MV.gait({ph:PH},{v:1.4,foe:1})',1,'g'),('跑','MV.gait({ph:PH},{v:4.6,foe:1})',1,'g'),('拖刀跑','MV.gait({ph:PH},{v:6,foe:1,drag:1})',1,'g')],
'hero':[('按劍','MS.DRAW0',1.2,'hilt'),('拔劍','MS.CUTS',1.2,'cut'),('收劍','MS.SHEATHE',1.0,'sheathe')]}
async def main():
    async with B('t_mv.html') as b:
        await b.ev("go(1,1)")
        for who,L in CL.items():
            for nm,ex,T,md in L:
                r=await b.ev("""([who,ex,T,md])=>{const nm_=ex;const c=who==='hero'?H:F,r=c.rig,o={},O={p:[0,0,0],yaw:0};let m=[0,0,0,999,-999],w=[];window.PH=0;const tk=md==='g'?null:(0,eval)('('+ex+')');r.two=md==='two'?1:0;r.sv={};for(let t=0;t<T;t+=1/60){let K=tk,fx={dt:t?1/60:-1};if(md==='g'){window.PH=t;K=(0,eval)('('+ex+')');}if(who==='hero')r.push=md==='hilt'?Math.min(1,t/.3):md==='cut'?Math.max(0,1-Math.max(0,t-.08)/.2):Math.min(1,t/.28);if(md==='hilt'){fx.hold=fx.hilt=null;fx.hold=Math.min(1,t/.35);fx.hilt={k:Math.min(1,t/.36),s:0};r.B={m:0,w:1,s:0};r.hw=0;}if(md==='cut'){r.B={m:1,w:Math.max(0,1-t/.05),s:.03};r.hw=1;}if(md==='sheathe'){const S=(a,b,x)=>{const u=Math.max(0,Math.min(1,(x-a)/(b-a)));return u*u*(3-2*u)},a=S(.36,.54,t),s=.70*(1-S(.56,1.02,t));r.B={m:1,w:a,s};r.hw=1;fx.hold=S(.1,.35,t);fx.hilt={k:a,s};}
                  r.solve(K,md==='g'?0:t,O,fx);const i=r.info,tw=Number.isFinite(i.qR)?i.qR:0; window.TT=(window.TT||[]);TT.push([nm_,t.toFixed(2),(i.qR||0).toFixed(0),(i.tR||0).toFixed(0)].join(' '));m[0]=Math.max(m[0],Math.abs(i.er||0));m[1]=Math.max(m[1],i.wR);m[2]=Math.max(m[2],i.aR);m[3]=Math.min(m[3],tw);m[4]=Math.max(m[4],tw);if(Math.abs(i.er||0)>12||i.wR>41||Math.abs(tw)>85)w.push(t.toFixed(2)+(Math.abs(i.er)>12?'刃'+i.er.toFixed(0):'')+(i.wR>41?'腕'+i.wR.toFixed(0):'')+(Math.abs(tw)>85?'扭'+tw.toFixed(0):''));}r.two=0;return '刃誤差'+m[0].toFixed(0)+' 腕'+m[1].toFixed(0)+' 臂超'+m[2].toFixed(0)+' 前臂扭 '+m[3].toFixed(0)+'~'+m[4].toFixed(0)+'  '+w.filter((x,i)=>i%5===0).join(' ');}""",[who,ex,T,md]); print(who,nm,r)
        import sys
        if len(sys.argv)>1: print(await b.ev("k=>TT.filter(x=>x.includes(k)).join('\\n')",sys.argv[1]))
asyncio.run(main())
