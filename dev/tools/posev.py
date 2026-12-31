"""python3 posev.py out POSE,POSE… 'x,h,z,tx,th,tz,f' [who] [extra js]：在斷橋邊擺姿勢"""
import sys,json,subprocess,os
from PIL import Image
o,ps,c=sys.argv[1:4]; who=sys.argv[4] if len(sys.argv)>4 else 'boy'; ex=sys.argv[5] if len(sys.argv)>5 else ''; sz=os.environ.get('SZ','300,440'); L=[]
for i,k in enumerate(ps.split(',')):
    js=("for(const k in E.pw) E.pw[k].show(k==='%s'); const s=W.span; if(!window.brk_){ s.reset(); s.tree(1); s.gone(78,BZ.edge,'plro'); s.gone(95,95.6,'b'); window.brk_=1; } const p=E.pw['%s']; p.look=null; p.palm=null; p.lbT=p.lb=0; if(p.w&&'%s'==='lai') p.take(null); const A=[ST_.cx(BZ.edge)+.1,QQ.surfH(ST_.cx(85),85),BE()]; BP.rig(p,A,0,%s); %s"%(who,who,who,k if '.' in k or '(' in k else 'BP.'+k,ex))
    r=subprocess.run(['python3','cam.py','_p',js,c,'1','.1','',sz],capture_output=True,text=True).stdout
    if "'e': None" not in r: print(r)
    L.append(Image.open('r/_p.jpg').copy())
w=sum(i.width for i in L); im=Image.new('RGB',(w,L[0].height)); x=0
for i in L: im.paste(i,(x,0)); x+=i.width
im.save(f'r/{o}.jpg',quality=90)
