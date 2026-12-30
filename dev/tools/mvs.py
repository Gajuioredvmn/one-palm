"""動作連圖：python3 mvs.py 角色 loco|act 名稱,名稱 out [角度] [格數] [a:b秒] ；act 會照時間"""
import sys,json; from shot import *
CAP=dict(boy=[1.0,[.128,.108,.104,.070]],t1=[1.0,[.128,.108,.104,.070]],t2=[1.05,[.150,.130,.120,.074]],t3=[1.0,[.132,.112,.108,.070]],hero=[1,[.118,.096,.098,.068]],foe=[1.06,[.150,.142,.142,.080]],f1=[1.0,[.136,.126,.128,.072]],f2=[1.12,[.158,.156,.160,.082]],f3=[1.10,[.162,.152,.152,.088]],lai=[1.02,[.140,.130,.132,.074]])
async def main():
    who,st,nm,outp=sys.argv[1:5]; ang=[float(x) for x in (sys.argv[5] if len(sys.argv)>5 else '90').split(',')]; N=int(sys.argv[6]) if len(sys.argv)>6 else 8; rg=sys.argv[7] if len(sys.argv)>7 else None; ox=json.loads(sys.argv[8]) if len(sys.argv)>8 else {}
    async with B('t_mv.html') as b:
        await b.ev("([k,c])=>load1(k,c)",[who,CAP.get(who,CAP['foe'])]); L=[]
        for n in nm.split(','):
            dur=await b.ev("(n)=>CLP.CL[n].n/CLP.CL[n].fps",n); a,e=(0,dur) if not rg else [float(x) for x in rg.split(':')]
            for an in ang:
                for i in range(N): t=i/N if st=='loco' else a+(e-a)*i/max(1,N-1); L.append(im(await b.ev("([k,st,n,t,o])=>film(k,st,n,t,o)",[who,st,n,t,{**dict(a=an,first=int(i==0),n=30 if i==0 else 10,ctr=int(st=='act')),**ox}])))
        row(L,outp,N)
asyncio.run(main())
