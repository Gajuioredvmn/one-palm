"""分段下載（代理會切斷大檔）"""
import urllib.request,os,sys,time,ssl
B='https://huggingface.co/openbmb/VoxCPM2/resolve/main/'; D='/home/claude/tts/m/voxcpm2/'; os.makedirs(D,exist_ok=True)
F={'config.json':4336,'special_tokens_map.json':1632,'tokenization_voxcpm2.py':2895,'tokenizer.json':3676772,'tokenizer_config.json':5059,'audiovae.pth':376951122,'model.safetensors':4580080592}
C=160<<20; ctx=ssl.create_default_context(cafile=os.path.expanduser('~/.ccr/ca-bundle.crt')) if os.path.exists(os.path.expanduser('~/.ccr/ca-bundle.crt')) else None
op=urllib.request.build_opener(urllib.request.ProxyHandler(),urllib.request.HTTPSHandler(context=ctx)) if ctx else urllib.request.build_opener()
for n,sz in F.items():
    p=D+n; have=os.path.getsize(p) if os.path.exists(p) else 0; t=time.time()
    with open(p,'ab') as f:
        while have<sz:
            e=min(sz,have+C)-1
            for k in range(40):
                try:
                    r=op.open(urllib.request.Request(B+n,headers={'Range':f'bytes={have}-{e}','User-Agent':'curl/8'}),timeout=300); d=r.read()
                    if len(d)==e-have+1: break
                    raise IOError(f'短 {len(d)}')
                except Exception as x: print(n,have,k,str(x)[:120],flush=True); time.sleep(min(90,10+k*10))
            else: sys.exit('放棄 '+n)
            f.write(d); have+=len(d)
    print(n,have,round(time.time()-t),'秒',flush=True)
print('完成')
