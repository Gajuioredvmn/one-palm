from shot import *; import base64
async def main():
    async with B('game.html?test=1&st=1&pr=.3',w=200,h=300) as b:
        d=await b.ev("()=>{ const m=QQ.prop('page'); let c=null; m.traverse(o=>{ if(o.material){ const t=o.material.map||Object.values(o.material.uniforms||{}).map(u=>u.value).find(v=>v&&v.image&&v.image.toDataURL); if(t&&t.image.toDataURL) c=t.image.toDataURL('image/png'); } }); return c; }")
        print(bool(d)); open('/tmp/page.png','wb').write(base64.b64decode(d.split(',')[1])) if d else None
asyncio.run(main())
