"""字型子集：掃描程式裡所有會顯示的字"""
import re,subprocess
from fontTools.ttLib import TTFont
s=''.join(open(f'/home/claude/wx/{p}').read() for p in('js/story.js','js/hud.js','js/battle.js','js/data.js','js/game.js','js/village.js','js/ridge.js','js/strike.js','web/game.html')); L=re.findall(r"'([^'\n]*[\u4e00-\u9fff][^'\n]*)'|>([^<>\n]*[\u4e00-\u9fff][^<>\n]*)<",s); t=''.join(a+b for a,b in L)+'零一二三四五六七八九十百，。「」！'
f=TTFont('/home/claude/wx/src/YujiBoku-Regular.ttf')
for tb in f['cmap'].tables:
    if tb.isUnicode() and 0x5185 in tb.cmap: tb.cmap[0x5167]=tb.cmap[0x5185]
c=f.getBestCmap(); import glob; t+=''.join(chr(c) for c in range(0)); need=sorted({x for x in t+''.join(re.findall(r'[\u3000-\u9fff\uff00-\uffef]',s)) if ord(x)>0x2fff}); print('缺字',[x for x in need if ord(x) not in c]); f.save('/tmp/yb.ttf')
subprocess.run(['pyftsubset','/tmp/yb.ttf','--text='+''.join(need)+'0123456789','--flavor=woff2','--output-file=/home/claude/wx/web/assets/boku.woff2'],check=True)

kt=['—','…','·','×','／','　','！','？','，','。','「','」','＋']; subprocess.run(['pyftsubset','/home/claude/fonts/wk.ttf','--text='+''.join(need)+''.join(kt)+''.join(chr(c) for c in range(32,127)),'--flavor=woff2','--layout-features=*','--output-file=/home/claude/wx/web/assets/kai.woff2'],check=True); import os; print('楷體',os.path.getsize('/home/claude/wx/web/assets/kai.woff2')//1024,'KB')
