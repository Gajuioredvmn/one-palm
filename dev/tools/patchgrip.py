import json,re
O=json.load(open('r/opt_foe.json')); OH=json.load(open('r/opt_hero.json'))
fm=lambda a:'['+', '.join((f'{x:.3f}'.rstrip('0').rstrip('.') or '0').replace('-0.','-.').replace('0.','.',1) if abs(x)<1 else f'{x:.2f}' for x in a)+']'
fm=lambda a:'['+', '.join(('%.3f'%x) for x in a)+']'
an=open('js/anim.js').read(); mv=open('js/moves.js').read(); ht=open('js/hit.js').read()
# WI
for k in ('chop','sweep','thrust','rise','smash'):
    i=an.index(f"  {k}: {{"); 
    for n,ph in enumerate(('W','I','F')):
        j=an.index(f"    {ph}: {{",i); m=re.compile(r"R: \[(\[[^\]]*\]), (\[[^\]]*\]), (\[[^\]]*\]), (\[[^\]]*\])\]").search(an,j); q=O[f'{k}#{n}']; an=an[:m.start()]+f"R: [{fm(q['p'])}, {m[2]}, {fm(q['b'])}, {fm(q['e'])}]"+an[m.end():]
G=re.compile(r"(?<![\w])grip\(([^\[]*?), (\[[^\]]*\]), (\[[^\]]*\]), (\[[^\]]*\]), (\[[^\]]*\])(, 1)?\)")
def patch(src,start,end,names,OO):
    a=src.index(start); b=src.index(end,a+5); blk=src[a:b]; it=iter(names); n=[0]
    def rp(m):
        try: nm=next(it)
        except StopIteration: return m[0]
        if nm is None: return m[0]
        n[0]+=1; q=OO[nm]; p=q['p']; ps=m[2]
        if m[6] and 'zh' in ps: ps='[%.3f, %.3f, zh + .83]'%(p[0],p[1])
        else: ps=fm(p)
        return f"grip({m[1]}, {ps}, {m[3]}, {fm(q['b'])}, {fm(q['e'])}{m[6] or ''})"
    blk=G.sub(rp,blk); print(start[:28],n[0]); return src[:a]+blk+src[b:]
kn=O['COLLAPSE#3']; 
for k in ('COLLAPSE#2','RISE#0','hit2#8','hit2#9'): O[k]=dict(kn)
an=patch(an,"idle: {\n    root: [K(0, 0, .905","fR:",['idle#0',None,'idle#0'],O)
an=patch(an,"const atk = {","fR: [fk(0, 'grip')]",['hit1#1','hit1#2','hit1#3'],O)
an=patch(an,"export function recoil(","T.fR",['recoil#1','recoil#2','recoil#3','idle#0'],O)
an=patch(an,"export function settle(","T.hL",['settle#1'],O)
an=patch(an,"export const RISE = {","fR:",['RISE#0','RISE#1','RISE#2'],O)
an=patch(an,"export const PULL = {","fR:",['PULL#0','PULL#1','PULL#2'],O)
an=patch(an,"export const RAGE = {","ftL:",['RAGE#1','RAGE#2','RAGE#3'],O)
mv=patch(mv,"export const GUARDS = {","fR:",[f'GUARDS#{i}' for i in range(1,10)],O)
mv=patch(mv,"export const STUN = {","fR:",[f'STUN#{i}' for i in range(1,5)],O)
mv=patch(mv,"export const COLLAPSE = {","fR:",[f'COLLAPSE#{i}' for i in range(0,4)],O)
mv=patch(mv,"export const CUTS = {","fR:",[f'CUTS#{i}' for i in range(1,7)],OH)
mv=patch(mv,"export const SHEATHE = {","fR:",[f'SHEATHE#{i}' for i in range(0,3)],OH)
i=ht.index("  if (lv === 1)"); j=ht.index("  if (lv === 2)")
ht=patch(ht,"  if (lv === 1)","  if (lv === 2)",[f'hit1#{i}' for i in range(4,9)],O)
ht=patch(ht,"  if (lv === 2)","  // 十成",[f'hit2#{i}' for i in range(4,10)],O)
open('js/anim.js','w').write(an); open('js/moves.js','w').write(mv); open('js/hit.js','w').write(ht)
