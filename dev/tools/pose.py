"""量影片裡真人的身體：每一格的膝、腰、肘、手高、步寬（公尺/度）。只看只量，不存影片
python3 pose.py BV號 起 迄 張數 out.json [圖] ；python3 pose.py img 圖檔…"""
import sys,asyncio,io,json,base64,threading,http.server,functools,math
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
class Hd(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
def serve():
    h=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Hd,directory='/home/claude/ref/posejs/package')); threading.Thread(target=h.serve_forever,daemon=True).start(); return h.server_port
async def model(b):
    p=serve(); g=await b.new_page(); await g.goto(f'http://127.0.0.1:{p}/package.json'); await g.set_content('<canvas id=c></canvas>'); await g.add_script_tag(url=f'http://127.0.0.1:{p}/pose.js')
    await g.evaluate("""async(p)=>{ const P=window.PO=new Pose({locateFile:f=>`http://127.0.0.1:${p}/${f}`}); P.setOptions({modelComplexity:1,smoothLandmarks:false,staticImageMode:true,minDetectionConfidence:.4}); P.onResults(r=>{window.RS=r;}); await P.initialize(); }""",p); return g
async def run(g,im):
    f=io.BytesIO(); im.save(f,'JPEG',quality=90)
    return await g.evaluate("""async(s)=>{ const im=new Image(); im.src='data:image/jpeg;base64,'+s; await im.decode(); window.RS=null; await PO.send({image:im}); const r=window.RS; return r&&r.poseWorldLandmarks?{w:r.poseWorldLandmarks.map(q=>[q.x,q.y,q.z,q.visibility]),i:r.poseLandmarks.map(q=>[q.x,q.y])}:null; }""",base64.b64encode(f.getvalue()).decode())
def ang(a,b,c):
    u=[a[i]-b[i] for i in range(3)]; v=[c[i]-b[i] for i in range(3)]; d=sum(x*y for x,y in zip(u,v))/(math.hypot(*u)*math.hypot(*v)+1e-9); return math.degrees(math.acos(max(-1,min(1,d))))
def meas(r):
    w=r['w']; P=lambda i:w[i]; mid=lambda a,b:[(P(a)[k]+P(b)[k])/2 for k in range(3)]; hip,sh=mid(23,24),mid(11,12); up=[hip[k]-sh[k] for k in range(3)]
    legs=(math.dist(P(23)[:3],P(25)[:3])+math.dist(P(25)[:3],P(27)[:3])+math.dist(P(24)[:3],P(26)[:3])+math.dist(P(26)[:3],P(28)[:3]))/2
    yaw=lambda a,b:math.degrees(math.atan2(P(b)[2]-P(a)[2],P(b)[0]-P(a)[0])); tw=(yaw(11,12)-yaw(23,24)+180)%360-180
    low=max(P(27)[1],P(28)[1],P(31)[1],P(32)[1])
    return dict(膝L=round(ang(P(23),P(25),P(27))),膝R=round(ang(P(24),P(26),P(28))),肘L=round(ang(P(11),P(13),P(15))),肘R=round(ang(P(12),P(14),P(16))),傾=round(math.degrees(math.acos(max(-1,min(1,up[1]/(math.hypot(*up)+1e-9)))))),轉=round(tw),步=round(math.dist(P(27)[:3],P(28)[:3])/legs,2),腰高=round((low-hip[1])/legs,2),手高L=round((low-P(15)[1])/(low-sh[1]),2),手高R=round((low-P(16)[1])/(low-sh[1]),2),伸L=round(math.dist(P(15)[:3],P(11)[:3])/legs,2),伸R=round(math.dist(P(16)[:3],P(12)[:3])/legs,2),信=round(sum(x[3] for x in w)/33,2))
BONE=[(11,12),(23,24),(11,23),(12,24),(11,13),(13,15),(12,14),(14,16),(23,25),(25,27),(24,26),(26,28),(27,31),(28,32)]
def draw(im,r):
    d=ImageDraw.Draw(im)
    if r: [d.line([(r['i'][a][0]*im.width,r['i'][a][1]*im.height),(r['i'][b][0]*im.width,r['i'][b][1]*im.height)],fill=(255,60,40) if a%2 else (60,220,255),width=2) for a,b in BONE]
    return im
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required','--mute-audio','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await model(b)
        if sys.argv[1]=='img':
            for f in sys.argv[2:]:
                im=Image.open(f).convert('RGB'); r=await run(g,im); print(f,json.dumps(meas(r),ensure_ascii=False) if r else '沒看到人')
        else:
            bv,t0,t1,n,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; c=await b.new_context(viewport={'width':1280,'height':760},locale='zh-CN',user_agent=UA); v=await c.new_page()
            await v.goto(f'https://www.bilibili.com/video/{bv}/',wait_until='domcontentloaded',timeout=60000); await v.wait_for_timeout(9000); await v.wait_for_load_state('domcontentloaded'); await v.wait_for_timeout(2500); await v.add_style_tag(content='.bpx-player-row-dm-wrap,.bpx-player-toast-wrap,.bpx-player-state-wrap,.bpx-player-top-wrap,.bpx-player-control-wrap,.bpx-player-dialog-wrap,.bpx-player-cmd-dm-wrap,.bili-mini-mask,.bili-mini-login-right-wp{display:none!important}')
            R=[];L=[]
            for i in range(n):
                t=t0+(t1-t0)*i/max(1,n-1); await v.evaluate("(t)=>new Promise(r=>{const v=document.querySelector('video'); v.pause(); let d=0; const f=()=>{ if(!d){d=1;setTimeout(r,120);} }; v.addEventListener('seeked',f,{once:true}); v.currentTime=t; setTimeout(f,5000); })",t)
                e=await v.query_selector('video'); im=Image.open(io.BytesIO(await e.screenshot(type='jpeg',quality=88))).convert('RGB'); ar=await v.evaluate("()=>{const v=document.querySelector('video');return v.videoWidth/v.videoHeight}"); cw=int(im.height*ar); im=im.crop(((im.width-cw)//2,0,(im.width+cw)//2,im.height)) if cw<im.width-8 else im; r=await run(g,im); m=meas(r) if r else None; R.append(dict(t=round(t,2),m=m)); print(round(t,2),json.dumps(m,ensure_ascii=False)); q=draw(im,r); W=200 if q.width>q.height else 110; q=q.resize((W,int(W*q.height/q.width))); ImageDraw.Draw(q).text((4,4),f'{t:.2f}',fill=(255,255,0)); L.append(q)
            json.dump(R,open(out,'w'),ensure_ascii=False)
            if len(sys.argv)>6: w,h=L[0].size; k=10 if h>w else 7; S=Image.new('RGB',(w*k,h*((len(L)+k-1)//k))); [S.paste(x,((i%k)*w,(i//k)*h)) for i,x in enumerate(L)]; S.save(sys.argv[6],quality=85)
        await b.close()
asyncio.run(main())
