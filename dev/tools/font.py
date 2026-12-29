"""字型子集：掃描程式裡所有會顯示的字"""
import re,subprocess
from fontTools.ttLib import TTFont
s=''.join(open(f'/home/claude/wx/{p}').read() for p in('js/main.js','js/ui.js','web/index.html')); L=re.findall(r"'([^'\n]*[\u4e00-\u9fff][^'\n]*)'|>([^<>\n]*[\u4e00-\u9fff][^<>\n]*)<",s); t=''.join(a+b for a,b in L)+'零一二三四五六七八九十百，。「」！'
f=TTFont('/home/claude/wx/src/YujiBoku-Regular.ttf')
for tb in f['cmap'].tables:
    if tb.isUnicode() and 0x5185 in tb.cmap: tb.cmap[0x5167]=tb.cmap[0x5185]
c=f.getBestCmap(); need=sorted({x for x in t if ord(x)>0x2fff}); print('缺字',[x for x in need if ord(x) not in c]); f.save('/tmp/yb.ttf')
subprocess.run(['pyftsubset','/tmp/yb.ttf','--text='+''.join(need)+'0123456789','--flavor=woff2','--output-file=/home/claude/wx/web/assets/boku.woff2'],check=True)
