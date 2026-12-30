"""玩家看到的畫面，一段時間每隔幾秒一張：python3 film.py out st t0 t1 step [欄]  環境變數 CAP='字幕關鍵字' → 等到那句字幕才開始算"""
import sys,os; from shot import *
import shot
from play import AUTOJS
if os.environ.get('DIST'): _s=shot.serve; shot.serve=lambda port,d=None:_s(port,'/home/claude/wx/dist')
PG='index.html' if os.environ.get('DIST') else 'game.html'
async def main():
    out,st=sys.argv[1:3]; t0,t1,ds=(float(x) for x in sys.argv[3:6]); C=int(sys.argv[6]) if len(sys.argv)>6 else 8; L=[]; W=int(os.environ.get('W','390')); H=int(os.environ.get('H','644'))
    async with B(f'{PG}?test=1&st={st}&pr=1',w=W,h=H) as b:
        await b.ev(AUTOJS); await b.ev('()=>{E.skill=%s;}'%os.environ.get('SK','.7'))
        if os.environ.get('CAP'):
            print(await b.ev("""async(k)=>{ E.nor=1; for(let i=0;i<60*400;i++){ tick(1/60); if(i%20===0) await new Promise(r=>setTimeout(r,0)); if((document.querySelector('#cap').textContent+document.querySelector('#say p').textContent).includes(k)) return 'ok '+G.rt.toFixed(1); } return '沒等到'; }""",os.environ['CAP']))
        elif os.environ.get('WHEN'): print(await b.ev("async(c)=>{ const f=new Function('return ('+c+')'); E.nor=1; for(let i=0;i<60*500;i++){ tick(1/60); if(i%20===0) await new Promise(r=>setTimeout(r,0)); if(E.err) return String(E.err.stack); if(f()) return 'ok '+G.rt.toFixed(1); } return '沒等到'; }",os.environ['WHEN']))
        else: await b.ev("async(t)=>{ E.nor=1; while(G.rt<t){ for(let i=0;i<20;i++) tick(1/60); await new Promise(r=>setTimeout(r,0)); } }",t0)
        n=int((t1-t0)/ds)+1
        for i in range(n):
            await b.ev("()=>{ E.nor=0; tick(1e-5); }"); await b.p.wait_for_timeout(40); L.append(Image.open(io.BytesIO(await b.p.screenshot(type='jpeg',quality=88))).convert('RGB').resize((int(W*.75),int(H*.75)))); await b.ev("(d)=>{ E.nor=1; const e=G.rt+d; while(G.rt<e-1e-4) tick(1/60); }",ds)
        row(L,out,C); print(len(L),b.err[-3:]); print(await b.ev("()=>JSON.stringify((window.PK||[]).filter((x,i)=>i%5==0))"))
asyncio.run(main())
