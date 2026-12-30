import sys,re
def L(p):
    D={}
    for l in open(p):
        m=re.match(r'(\d+)格 ([\d.]+)公分 (st\d+ .+?) @(.*)',l) or re.match(r'(\d+)格 ([\d.]+)公分 (st\d+ .+?)()$',l)
        if m: D[m[3]]=(int(m[1]),float(m[2]),m[4][:26])
    return D
for i in sys.argv[1:]:
    a,b=L(f'r/au_old/au{i}.txt'),L(f'r/au{i}.txt'); print('==',i,'舊',len(a),'新',len(b)); R=[(k,a.get(k),v) for k,v in b.items() if '滑' not in k and v[1]>=3 and v[1]>(a.get(k,(0,0))[1]+.6)]
    for k,x,y in sorted(R,key=lambda r:-r[2][0]*r[2][1])[:18]: print('  ',k,'| 舊',x and x[:2],'→ 新',y)
