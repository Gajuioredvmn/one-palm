"""MakeHuman 素體：套身材、縮成我要的骨架，輸出 npz（y 向上、面向 +z、公尺）"""
import numpy as np,json,sys
D='/home/claude/wx/src/makehuman/makehuman/data/'
def obj():
    V=[];F=[];G=[];UV=[];FT=[];g=''
    for l in open(D+'3dobjs/base.obj'):
        a=l.split()
        if not a: continue
        if a[0]=='v': V.append([float(x) for x in a[1:4]])
        elif a[0]=='vt': UV.append([float(x) for x in a[1:3]])
        elif a[0]=='g': g=a[1]
        elif a[0]=='f': q=[x.split('/') for x in a[1:]]; F.append([int(x[0])-1 for x in q]); FT.append([int(x[1])-1 for x in q]); G.append(g)
    return np.array(V),F,G,np.array(UV),FT
def target(n):
    I=[];X=[]
    for l in open(D+'targets/'+n+'.target'):
        if l[0]=='#' or not l.strip(): continue
        a=l.split(); I.append(int(a[0])); X.append([float(x) for x in a[1:4]])
    return np.array(I,int),np.array(X,float).reshape(-1,3)
RIG=[('pelvis',None,'root'),('spine1','pelvis','spine04'),('spine2','spine1','spine02'),('spine3','spine2','spine01'),('neck','spine3','neck01'),('head','neck','head')]
for s in 'LR':
    RIG+=[(f'clav{s}','spine3',f'clavicle.{s}'),(f'uarm{s}',f'clav{s}',f'upperarm01.{s}'),(f'uarmT{s}',f'uarm{s}',f'upperarm02.{s}'),(f'larm{s}',f'uarmT{s}',f'lowerarm01.{s}'),(f'larmT{s}',f'larm{s}',f'lowerarm02.{s}'),(f'hand{s}',f'larmT{s}',f'wrist.{s}')]
    for f in range(1,6):
        for k in range(1,4): RIG.append((f'f{f}{k}{s}',f'hand{s}' if k==1 else f'f{f}{k-1}{s}',f'finger{f}-{k}.{s}'))
for s in 'LR': RIG+=[(f'thigh{s}','pelvis',f'upperleg01.{s}'),(f'thighT{s}',f'thigh{s}',f'upperleg02.{s}'),(f'shin{s}',f'thighT{s}',f'lowerleg01.{s}'),(f'foot{s}',f'shin{s}',f'foot.{s}'),(f'toe{s}',f'foot{s}',f'toe1-1.{s}')]
NAMES=[r[0] for r in RIG]
def owner(b,bones):
    src={r[2]:r[0] for r in RIG}; src.update({'spine05':'pelvis','spine03':'spine1','neck02':'neck','neck03':'neck','pelvis.L':'pelvis','pelvis.R':'pelvis','shoulder01.L':'clavL','shoulder01.R':'clavR','lowerleg02.L':'shinL','lowerleg02.R':'shinR'})
    for s in 'LR':
        for k in range(1,5): src[f'metacarpal{k}.{s}']=f'hand{s}'
        for t in range(1,6):
            for k in range(1,4): src[f'toe{t}-{k}.{s}']=f'toe{s}'
    while b not in src: b=bones[b]['parent']
    return src[b]
def build(mix,H):
    V,F,G,UV,FT=obj()
    for n,w in mix: I,X=target(n); V[I]+=X*w
    S=json.load(open(D+'rigs/default.mhskel')); W=json.load(open(D+'rigs/default_weights.mhw'))['weights']
    body=np.unique(np.concatenate([f for f,g in zip(F,G) if g=='body'])); y0=V[body][:,1].min(); h=V[body][:,1].max()-y0; s=H/h; V=(V-[0,y0,0])*s
    J=lambda n:V[S['joints'][n]].mean(0)
    jp=np.array([J(r[2]+'____head') for r in RIG]); tail=np.array([J(r[2]+'____tail') for r in RIG]); w=np.zeros((len(V),len(RIG)))
    jp[0]=J('spine05____head'); 
    for b,l in W.items():
        k=NAMES.index(owner(b,S['bones'])); a=np.array(l); w[a[:,0].astype(int),k]+=a[:,1]
    w/=w.sum(1,keepdims=True)+1e-9
    par=[-1 if r[1] is None else NAMES.index(r[1]) for r in RIG]
    return dict(V=V,F=F,G=G,UV=UV,FT=FT,jp=jp,tail=tail,W=w,par=np.array(par),s=s)
P='macrodetails/'
def hero(H=1.80): return build([(P+'asian-male-young',1),(P+'universal-male-young-averagemuscle-averageweight',.75),(P+'universal-male-young-averagemuscle-minweight',.25),(P+'proportions/male-young-averagemuscle-averageweight-idealproportions',.8),(P+'height/male-young-averagemuscle-averageweight-maxheight',.35)],H)
def foe(H=1.86): return build([(P+'asian-male-young',1),(P+'universal-male-young-maxmuscle-averageweight',.6),(P+'universal-male-young-maxmuscle-maxweight',.4),(P+'proportions/male-young-maxmuscle-averageweight-idealproportions',.5),(P+'height/male-young-maxmuscle-averageweight-maxheight',.2)],H)
if __name__=='__main__':
    for n,f in (('hero',hero),('foe',foe)):
        b=f(); print(n,{k:b['jp'][NAMES.index(k)].round(3).tolist() for k in ('pelvis','spine1','spine2','spine3','neck','head','clavL','uarmL','larmL','handL','thighL','shinL','footL','toeL')})
