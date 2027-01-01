import json,re,difflib; from pypinyin import lazy_pinyin
O=json.load(open('script.json')); R=json.load(open('heard.json')); py=lambda t: lazy_pinyin(re.sub(r'[^\u4e00-\u9fff]','',t))
L=[]
for o in O:
    h=R.get(o['id']); A,B=py(o['say']),py(h['t']); r=difflib.SequenceMatcher(None,A,B).ratio() if A else 1; L.append((r,o['w'],o['say'].replace('\n','/'),h['t'],round(h['d'],1),round(h['p'])))
for x in sorted(L,key=lambda x:x[0]):
    if x[0]<.88: print('%.2f %s｜%s → %s %s秒 %sHz'%x)
