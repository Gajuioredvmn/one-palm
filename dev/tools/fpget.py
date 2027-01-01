import json
from shot import *
async def main():
    async with B('index.html') as b:
        b.p.set_default_timeout(0); r=await b.ev("L=>go(L)",[[0,0,0,0,0,0],[1,1,1,1,1,-.8],[.5,.5,.5,.5,.5,-.3],[.75,.75,.75,.75,.75,-.5]]); json.dump(r,open('/home/claude/wx/b/ready.json','w')); print([(m['name'],m['n'],m['mat']) for m in r['meshes']],len(r['out'])); print(b.err[:3])
asyncio.run(main())
