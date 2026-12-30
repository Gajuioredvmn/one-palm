"""遊戲測試工具：在測試模式下一格一格推進並拍照"""
import sys; from shot import *
JS="""()=>{ window.T_=(n,dt=1/60)=>{for(let i=0;i<n;i++){api.step(dt);api.camera(dt);}}; window.until=(f,max=1500,dt=1/60)=>{let i=0;while(!f()&&i++<max){api.step(dt);api.camera(dt);}return i;}; window.snapit=(q=.9)=>{api.render();return document.getElementById('c').toDataURL('image/jpeg',q)}; }"""
class GG(B):
    def __init__(s,w=844,h=390,pr=1): super().__init__(f'index.html?test=1&pr={pr}',w,h)
    async def __aenter__(s): await super().__aenter__(); await s.ev(JS); f=await s.ev("()=>window.fail||''"); f and print('FAIL',f); return s
    async def shot(s): return im(await s.ev("()=>snapit()"))
    async def full(s,path): await s.ev("()=>api.render()"); await s.p.screenshot(path=path)
