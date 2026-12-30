from bl import *; import mh
reset(sp=8,rx=450,ry=850); studio()
for k,(n,f) in enumerate((('hero',mh.hero),('foe',mh.foe))):
    b=f(); 
    for g,c,dx in (('body',(.7,.5,.42),0),('helper-tights',(.3,.5,.6),.0),('helper-skirt',(.6,.5,.3),0)):
        F=[q for q,h in zip(b['F'],b['G']) if h==g]; u=np.unique(np.concatenate(F)); mp={v:i for i,v in enumerate(u)}; X=b['V'][u]+[0,0,0]; o=mesh(g,X,[[mp[v] for v in q] for q in F],mat=mat(g,c)); print(n,g,len(u),len(F),X.min(0).round(3),X.max(0).round(3)); o.hide_render=False; o['g']=g
    for g in ('body','helper-tights','helper-skirt'):
        for o in bpy.data.objects:
            if 'g' in o: o.hide_render=o['g']!=g
        views(f'r/{n}_{g}',[0,90] if g=='body' else [20])
    for o in list(bpy.data.objects):
        if 'g' in o: bpy.data.objects.remove(o)
from PIL import Image
L=[f'r/{n}_{g}.jpg' for n in ('hero','foe') for g in ('body','helper-tights','helper-skirt')]; I=[Image.open(l) for l in L]; s=Image.new('RGB',(sum(i.width for i in I),850)); x=0
for i in I: s.paste(i,(x,0)); x+=i.width
s.resize((s.width//2,425)).save('r/t1.jpg')
