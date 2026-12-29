import sys,json
for l in sys.stdin:
  if not l[:1].isdigit() or '{' not in l:
    if 'ERR' in l or 'CON' in l: print(l[:300])
    continue
  d=json.loads(l[l.index('{'):]); print(d['end'],'hp',d['hp'],'fp',d['fp'],'s',d['sec'],'nan',d['nan'],'stuck',d['stuck'],'maxT',d['maxT'],'acts',d['acts'],{k:v for k,v in d['worst'].items() if '刀進' in k or '太近' in k or '超伸' in k and v[0]>.2})
