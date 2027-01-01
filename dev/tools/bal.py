"""平衡：不同練功程度 × 對手 × 手感，勝率、剩多少血、打幾秒。python3 bal.py 對手 程度 手感 場數"""
import sys,json; from shot import *; from play import AUTOJS
PF={'劇情':(6,0,0),'練過':(10,60,1),'很練':(15,220,1),'狂練':(25,800,1)}
async def main():
    foes=sys.argv[1].split('/'); pf=sys.argv[2].split(','); sk=[float(x) for x in sys.argv[3].split(',')]; N=int(sys.argv[4])
    async with B("game.html?test=1&st=7&nat=1&pr=.3",w=120,h=200) as b:
        await b.ev(AUTOJS); await b.ev("async()=>{ window.AU0=E.auto; E.autoRoam=()=>{}; E.nor=1; let k=0; for(let i=0;i<40000&&k<30;i++){ tick(1/30); k=document.body.dataset.m==='roam'?k+1:0; if(i%6===0) await new Promise(r=>setTimeout(r,0)); } E.upd=null; if(E.enc) E.enc.clearAll(); E.enc=null; E.tasks.length=0; window.S0=JSON.stringify(S_()); window.BOY=E.pw.boy; window.LAI=E.pw.lai; }")
        for fo in foes:
            for p in pf:
                for s in sk:
                    R=[]
                    for n in range(N):
                        r=await b.ev("""async([fo,pf,sk,n])=>{ const S=S_(), o=JSON.parse(S0); for(const k in S) delete S[k]; Object.assign(S,o); const [lv,mv,gear]=pf; const [nm,lai]=fo.split(':'); while(S.lv<lv) ADDX(40+S.lv*22); { let p=S.pt||0; const A=['atk','def','hpM','spd','eye']; if(gear) while(p-->0) S.atk+=1; S.pt=0; } S.mv={}; for(const k of S.known) S.mv[k]=mv; S.lai.in=lai?1:0; S.hp=S.hpM; S.qi=S.qiM; S.lai.hp=S.lai.hpM; const BT=BATTLE; E.auto=AU0; E.skill=sk; E.noQ=0; E.tasks.length=0; B.on=0; H_.battle(null); for(const q of E.L) q.show(false); const c=[ST_.cx(74)-1,74]; BOY.show(true); BOY.put([c[0],0,c[1]],0); BOY.rest(1); const U=[BT.mkHero(BOY)]; if(lai){ LAI.show(true); LAI.put([c[0]-1.3,0,c[1]-.5],0); LAI.rest(1); U.push(BT.mkLai(LAI)); } const ks=nm.split(','), F=[]; for(let i=0;i<ks.length;i++){ const u=await QQ.mkFoe('z_'+ks[i]+i,ks[i]); u.pw.show(true); u.pw.put([c[0]+(i-(ks.length-1)/2)*1.6,0,c[1]+3],180); F.push(u); U.push(u); } let res=null, t=0, done=0, lo=1, dmg=0, ph=null; const look=()=>{ if(!B.on) return; const h=Math.max(0,U[0].hp); lo=Math.min(lo,h/S.hpM); if(ph!==null&&h<ph) dmg+=ph-h; ph=h; }; RUN_((function*(){ res=yield* BT.battle({U,c:[c[0],c[1]+1],r:5.4,first:'boy',noTally:1}); done=1; })()); const hp0=S.hpM; for(let i=0;i<30*400&&!done;i++){ tick(1/30); t+=1/30; look(); if(i%20===0) await new Promise(r=>setTimeout(r,0)); if(E.err){ const e=E.err; E.err=null; return ['錯',String(e).slice(0,200)]; } if(!B.on&&i>60&&F.every(u=>u.hp<=0)) break; if(U[0].hp<=0&&!B.on) break; } const r=[F.every(u=>u.hp<=0)?1:0, +lo.toFixed(2), Math.round(t), F.map(u=>Math.round(Math.max(0,u.hp)/u.hpM*100)).join('/'), +(dmg/S.hpM).toFixed(2), S.atk, hp0]; for(const u of F) u.pw.show(false); return r; }""",[fo,PF[p],s,n]); R.append(r)
                    ok=[r for r in R if r[0]!='錯']; 
                    print(fo,p,'手感',s,'勝',sum(r[0] for r in ok),'/',len(R),'最低血',[r[1] for r in ok],'秒',[r[2] for r in ok],'挨打共',[r[4] for r in ok],'敵',[r[3] for r in ok],R if len(ok)<len(R) else '',flush=True)
if __name__=="__main__": asyncio.run(main())
