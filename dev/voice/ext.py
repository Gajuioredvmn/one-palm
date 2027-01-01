"""把遊戲裡所有會出現的話抓出來"""
import re,json
S=open('/home/claude/wx/js/story.js').read(); D=open('/home/claude/wx/js/data.js').read(); T=open('/home/claude/wx/js/train.js').read(); B=open('/home/claude/wx/js/battle.js').read(); N=open('/home/claude/wx/js/enc.js').read()
NM=dict(ME='阿掌',LAI='老賴',HE='何嫂',CH='村長',OLD='老人'); L=[]
def add(w,t,src): 
    t=t.strip()
    if t and re.search('[\u4e00-\u9fff]',t) and (w,t) not in [(a,b) for a,b,_ in L]: L.append((w,t,src))
for m in re.finditer(r"say\((ME|LAI|HE|CH|OLD|'[^']*'),\s*",S+T):
    s=(S+T)[m.end():]; w=m[1]; w=NM.get(w,w.strip("'")) or '旁白'
    if s[0]=="'": add(w,s[1:s.index("'",1)],'say')
    elif s[0]=='[' or s[0]=='`':
        e=s.index(']') if s[0]=='[' else 200
        for q in re.findall(r"'([^']*)'|`([^`]*)`",s[:e]): add(w,q[0] or q[1],'say*')
for m in re.finditer(r"caps\(",S+T):
    s=(S+T)[m.end():]; e=s.index(');'); [add('旁白',q,'cap') for q in re.findall(r"\['([^']*)'",s[:e])]
for m in re.finditer(r"(?<![\w.])cap\('([^']+)'\)|cap\(i === 0 \? '([^']*)' : '([^']*)'\)",S): [add('旁白',q,'cap') for q in m.groups() if q]
for m in re.finditer(r"H\.word\('([^']*)',\s*([\w.]+)\.head\(\),\s*'say'",S+T): add('?'+m[2],m[1],'word')
for m in re.finditer(r"  (\w+): \{ key: '\w+'.*?n: '([^']*)'",D):
    ln=D[m.start():D.index('\n',m.start())]
    for k in('taunt','awe'):
        q=re.search(k+r": \[([^\]]*)\]",ln)
        if q: [add('敵:'+m[2],x,k) for x in re.findall(r"'([^']*)'",q[1])]
q=re.search(r"const SAY = \{(.*?)\};",T); [add('老賴',x,'train') for x in re.findall(r"'([^']*)'",q[1])]
json.dump(L,open('lines.json','w'),ensure_ascii=False,indent=0); print(len(L),sum(len(t) for _,t,_ in L))
import collections; print(collections.Counter(w for w,_,_ in L))
for x in L: 
    if x[0][0]=='?' or x[2]=='say*': print(x)
