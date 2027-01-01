"""Run from the repo root after rebuilding game.js. No third-party modules required.
Embed the local assets for a self-contained WebGL2 / DecompressionStream capable browser.
"""
import pathlib as pl, gzip,base64, re,json,mimetypes,sys
P=pl.Path
html=P('index.html').read_text(encoding='utf-8').replace('<link rel="manifest" href="app.json">','')
def b64(v):return base64.b64encode(v).decode()
def typ(p):return mimetypes.guess_type(str(p))[0] or 'application/octet-stream'
def uri(m):
 p=P(m[0])
 return 'data:'+typ(p)+';base64,'+b64(p.read_bytes())
html=re.sub(r'assets/[\w_/.]+\.(?:png|webp|woff2)',uri,html)
js=P('game.js').read_text(encoding='utf-8')
js,n=re.subn(r'(\.loadAsync\()([\w$]+\+"ink/"\+[\w$]+\+"\.webp")',r'\1assetURL(\2)',js); assert n==1
js,n=re.subn(r'(\.src=)(\(window\.__base\|\|"assets/"\)\+"ui/"\+[\w$]+\+"\.webp")',r'\1assetURL(\2)',js);assert n==1
assert '</script' not in js.lower()
data={}
for p in sorted(P('assets').glob('**/*')):
 if not p.is_file() or p.suffix=='.woff2':continue
 b=p.read_bytes()
 z=p.suffix=='.json' and len(b)>10000
 data[str(p)]=[typ(p),int(z),b64(gzip.compress(b,compresslevel=4) if z else b)]
script='''<script>
(()=>{
 const files='''+json.dumps(data,separators=(',',':'))+''';
 const bytes=v=>{const str=atob(v),arr=new Uint8Array(str.length);for(let i=0;i<str.length;i++)arr[i]=str.charCodeAt(i);return arr};
 const urls={};
 function assetURL(path){
  if(!files[path])return path;
  if(!urls[path]){const [mime,zip,data]=files[path];urls[path]=URL.createObjectURL(new Blob([bytes(data)],{type:mime}))}
  return urls[path]
 }
 const request=async(path,opt)=>{
  if(!files[path])return window.fetch(path,opt);
  const [mime,zip,data]=files[path];
  const body=zip?new Blob([bytes(data)]).stream().pipeThrough(new DecompressionStream("gzip")):bytes(data);
  return new Response(body,{headers:{'Content-Type':mime}})
 };
 window.__ui={};
 for(const key in files)if(key.startsWith('assets/ui/'))window.__ui[key.slice(10,-5)]=assetURL(key);
 (function(fetch){\n'''+js+'''\n})(request);
})();
</script>'''
credits='\n'.join([P('CREDITS.md').read_text(encoding='utf-8')]+[p.read_text(encoding='utf-8') for p in sorted(P('dev/licenses/').iterdir())])
html=html.replace('<script src="game.js"></script>',script).replace('</html>','</html>\n<!--\n'+credits.replace('--','—')+'\n-->')
assert '<script src' not in html
P(sys.argv[1] if len(sys.argv)>1 else 'OnePalm-Prologue.html').write_text(html,encoding='utf-8')
