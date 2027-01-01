import json,sys
for f in sys.argv[1:]:
    for l in open(f):
        if l.startswith('{'):
            o=json.loads(l); bad=[]
            if not 30<o['uh'][0]<330: bad.append('主角x')
            if not 30<o['Tp'][0]<335: bad.append('對手x')
            if o['Th'][1]<(200 if o['st']>7 else 180): bad.append('對手頭在血條後')
            print(o['st'],o['t'],o['u'],o['T'],'d',o['d'],'mv',o['dbg'][7],'頭',o['uh'][:2],'腳',o['uf'][:2],'對手',o['Th'][:2],o['Tp'][:2],o.get('fit'),bad)
        elif 'Error' in l: print(l[:300])
