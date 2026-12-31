import json,subprocess,sys,io,base64
from PIL import Image,ImageDraw
q={'js':open('/tmp/survey.js').read()}
if len(sys.argv)>1: q['js']=q['js'].replace('window.SVW ||',json.dumps(sys.argv[1].split(','))+' ||')
json.dump(q,open('/tmp/sv.json','w')); o=subprocess.run(['python3','ps.py','@/tmp/sv.json'],capture_output=True,text=True).stdout; r=eval(o.strip().splitlines()[-1]); P=(r.get('r') or {}).pop('__',[])
if 'x' in r: print(r['x'])
for k,v in (r.get('r') or {}).items(): print(k.ljust(6),v if isinstance(v,str) else '  '.join(f'{n} L{a[0]} R{a[1]} {a[2]}' for n,a in v.items()))

if P:
    L=[]
    for n,I in P:
        for i,u in enumerate(I): m=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB'); m.thumbnail((330,440)); ImageDraw.Draw(m).text((4,3),n if i==0 else '',fill=(255,240,90)); L.append(m)
    c=12; w,h=L[0].size; S=Image.new('RGB',(w*c,h*((len(L)+c-1)//c))); [S.paste(m,(i%c*w,i//c*h)) for i,m in enumerate(L)]; S.save('r/survey.jpg',quality=88); print('r/survey.jpg',len(P))
