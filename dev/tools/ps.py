"""用法：python3 ps.py '<json>'  或 python3 ps.py @file"""
import sys,json,os,time; a=sys.argv[1]; q=json.loads(open(a[1:]).read() if a[0]=='@' else a); D='/tmp/ps'
for _ in range(1200):
    if os.path.exists(D+'/ready'): break
    time.sleep(.1)
if os.path.exists(D+'/out.json'): os.remove(D+'/out.json')
json.dump(q,open(D+'/in.tmp','w')); os.rename(D+'/in.tmp',D+'/in.json')
for _ in range(3000):
    if os.path.exists(D+'/out.json'): break
    time.sleep(.1)
o=json.load(open(D+'/out.json'))
for t,c in o.get('c',[]): print(t,{k:v for k,v in c.items() if v[0]>.8} if isinstance(c,dict) else c)
print({k:v for k,v in o.items() if k!='c'})
