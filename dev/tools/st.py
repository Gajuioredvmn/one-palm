import sys,json; from shot import *
async def main():
    a,d,tab,outp=sys.argv[1:5]; ids=sys.argv[5].split(','); ts=[float(x) for x in sys.argv[6].split(',')]; o=json.loads(sys.argv[7]) if len(sys.argv)>7 else {}
    async with B('t_st.html') as b:
        await b.ev("L=>go(L)",[a,d]); L=[]
        for q in ids:
            i,z=(q.split(':')+[None])[:2]; r=await b.ev("([a,d,t,i,z,ts,o])=>strike(a,d,t,i,z,ts,o)",[a,d,tab,i,z,ts,o]); L+=[im(x) for x in r['im']]; print(i,z,'向%.0f 差%.3f 伸%.2f'%(r['th'],r['er'],r['r']),r['inf'])
        row(L,outp,len(ts))
asyncio.run(main())
