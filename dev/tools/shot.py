"""開測試頁拍照"""
import asyncio,base64,io,sys,os,http.server,threading,functools
from playwright.async_api import async_playwright
from PIL import Image
def serve(port,d=os.environ.get('WEB') or '/home/claude/wx/web3'):
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(s,*a): pass
        def end_headers(s): s.send_header('Cache-Control','no-store'); super().end_headers()
    s=http.server.ThreadingHTTPServer(('127.0.0.1',port),functools.partial(H,directory=d)); threading.Thread(target=s.serve_forever,daemon=True).start()
class B:
    def __init__(s,page,w=900,h=700,port=8300): s.page,s.w,s.h,s.port=page,w,h,port
    async def __aenter__(s):
        for _ in range(60):
            try: serve(s.port); break
            except OSError: s.port+=1
        s.pw=await async_playwright().start(); s.b=await s.pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--use-gl=angle','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-dev-shm-usage']); s.p=await s.b.new_page(viewport=dict(width=s.w,height=s.h),device_scale_factor=float(os.environ.get('DSF','1'))); s.err=[]
        s.p.on('console',lambda m:(m.type in('error','warning') and 'GPU stall' not in m.text and 'swiftshader' not in m.text.lower()) and (s.err.append(m.text),print('CON',m.text[:1500]))); s.p.on('pageerror',lambda e:(s.err.append(str(e)),print('ERR',str(e)[:1500]))); await s.p.goto(f'http://127.0.0.1:{s.port}/{s.page}'); await s.p.wait_for_function('window.ready',timeout=60000); return s
    async def __aexit__(s,*a): await s.b.close(); await s.pw.stop()
    async def ev(s,js,*a): return await s.p.evaluate(js,*a)
def im(u): return Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB')
def row(L,path=None,cols=None):
    cols=cols or len(L); w,h=L[0].size; r=(len(L)+cols-1)//cols; s=Image.new('RGB',(w*cols,h*r)); [s.paste(i,((k%cols)*w,(k//cols)*h)) for k,i in enumerate(L)]
    if path: s.save(path,quality=92)
    return s
