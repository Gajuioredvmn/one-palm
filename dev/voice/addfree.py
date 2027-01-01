import sys,json,hashlib,opencc
sys.path.insert(0,'/home/claude/wx'); import lore_src as Z
T=opencc.OpenCC('t2s'); s=json.load(open('/home/claude/tts/script.json')); have={x['id'] for x in s}
STY={'說書的':'抑扬顿挫，说书人，卖关子','':'低沉平稳，慢慢讲故事','阿掌':'平静老实，话不多','阿桃':'直爽，嘴硬心软','阿土':'爱笑人，嘴快','村長':'年纪大，欲言又止','何嫂':'温暖干脆','老賴':'轻松热闹，爱开玩笑'}
n=0
for w,t in Z.lines():
    w2=w or '旁白'; i=hashlib.md5((w2+'|'+t).encode()).hexdigest()[:10]; i0=hashlib.md5((w+'|'+t).encode()).hexdigest()[:10]
    ex=[x for x in s if x['w']==w2 and x['t']==t]
    if ex: continue
    s.append({'id':i,'w':w2,'t':t,'say':T.convert(t).lstrip('…'),'sty':STY[w]}); n+=1
json.dump(s,open('/home/claude/tts/script.json','w'),ensure_ascii=False); print('加',n,'共',len(s))
