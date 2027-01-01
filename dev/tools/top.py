import re,sys
def key(l):
    m=re.match(r'(\d+)格 ([\d.]+)公分',l); return int(m[1])*float(m[2]) if m else 0
for f in sys.argv[1]:
    L=[l for l in open(f'/home/claude/wx/r/au{f}.txt').read().split('\n') if l]; n=0; print('##',f)
    for l in sorted(L,key=key,reverse=True):
        if '腳滑' in l or '自碰' in l: continue
        print(l[:120]); n+=1
        if n>7: break
