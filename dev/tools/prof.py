"""身形量尺：python3 prof.py b/x.pkl ... → 每一段佔身高的比例，旁邊是真人（成年男性平均）加上衣服的鬆份"""
import pickle,sys,numpy as np
def prof(f):
    d=pickle.load(open(f,'rb')); N=d['names']; jp=np.array(d['jp'],float); J=lambda n:jp[N.index(n)]; PT={p['name']:p for p in d['parts']}
    grp=lambda p,pre,s=None:np.asarray(p['W'])[:,[i for i,n in enumerate(N) if n.startswith(pre) and (s is None or n.endswith(s))]].sum(1)
    hd=np.asarray(PT['head']['P'],float); top=hd[:,1].max(); chin=hd[(np.abs(hd[:,0])<.02)&(hd[:,2]>.05)][:,1].min(); H=top; o={}
    o['頭高(幾頭身)']=(H/(top-chin),7.5); o['頭寬']=((hd[:,0].max()-hd[:,0].min())/H,.087)
    o['肩關節距']=((J('uarmL')[0]-J('uarmR')[0])/H,.208); o['髖關節距']=((J('thighL')[0]-J('thighR')[0])/H,.105)
    o['髖高']=(J('thighL')[1]/H,.515); o['膝高']=(J('shinL')[1]/H,.276); o['肩高']=(J('uarmL')[1]/H,.815)
    o['上臂長']=(np.linalg.norm(J('larmL')-J('uarmL'))/H,.172); o['前臂長']=(np.linalg.norm(J('handL')-J('larmL'))/H,.146)
    W=[p for k,p in PT.items() if k.startswith('w_') or k in('robe','under','skin')]
    X=np.concatenate([np.asarray(p['P'],float) for p in W]); arm=np.concatenate([np.maximum(grp(p,('uarm','larm','hand','f'),'L'),grp(p,('uarm','larm','hand','f'),'R')) for p in W]); leg=np.concatenate([grp(p,('thigh','shin','foot','toe')) for p in W])
    def wd(y,sel,dy=.012):
        q=X[(np.abs(X[:,1]-y)<dy)&sel]; return ((q[:,0].max()-q[:,0].min())/H,(q[:,2].max()-q[:,2].min())/H) if len(q)>6 else (0,0)
    ys=J('uarmL')[1]; t=arm<.35
    for lab,y,rw,rd in (('胸(腋下)',ys-.09*H/1.8,.165+.03,.14+.03),('腰',J('spine1')[1] if 'spine1' in N else 1.08,.165+.025,.125+.03),('臀',J('thighL')[1]+.01,.195+.025,.14+.03)):
        w=wd(y,t); o[lab+'寬']=(w[0],rw); o[lab+'厚']=(w[1],rd)
    # 手臂：垂直手臂軸的粗細
    for s in 'L':
        a,e,h=J('uarm'+s),J('larm'+s),J('hand'+s)
        for lab,p0,p1,tt,r in (('上臂粗',a,e,.5,.060+.02),('手肘粗',a,e,1.,.050+.02),('前臂粗',e,h,.35,.052+.012),('手腕粗',e,h,.95,.034)):
            ax=(p1-p0)/np.linalg.norm(p1-p0); c=p0+(p1-p0)*tt; XX=np.concatenate([np.asarray(p['P'],float) for p in d['parts'] if p['name'] not in('head','hair')]); q=XX[(np.abs((XX-c)@ax)<.012)&(XX[:,0]>.05)]; q=q-c; q=q-np.outer(q@ax,ax); q=q[np.linalg.norm(q,axis=1)<.14]; rr=np.linalg.norm(q,axis=1); o[lab]=(2*np.percentile(rr,90)/H if len(q)>6 else 0,r)
    hip,kn,an=J('thighL'),J('shinL'),J('footL'); lgs=leg>.5; left=X[:,0]>0
    for lab,y,r in (('大腿上粗',hip[1]-.10*H/1.8,.113+.02),('大腿中粗',(hip[1]+kn[1])/2,.098+.02),('膝粗',kn[1],.068+.02),('小腿肚粗',kn[1]-(kn[1]-an[1])*.30,.071+.018),('小腿下粗',kn[1]-(kn[1]-an[1])*.65,.052+.016),('腳踝粗',kn[1]-(kn[1]-an[1])*.88,.0415+.014)):
        w=wd(y,lgs&left); o[lab]=((w[0]+w[1])/2,r)
    ft=X[(X[:,1]<.07)&left]; o['腳長']=((ft[:,2].max()-ft[:,2].min())/H,.154); o['腳寬']=((ft[:,0].max()-ft[:,0].min())/H,.058)
    for s in d['sheets']:
        if s['name'] in('hemF','hemB'):
            P=np.asarray(s['P']).reshape(-1,3); o.setdefault('衣擺',[]).append(P)
    if '衣擺' in o:
        P=np.concatenate(o.pop('衣擺')); y0,y1=P[:,1].min(),P[:,1].max(); b=P[P[:,1]<y0+.02]; t_=P[P[:,1]>y1-.02]; o['衣擺上緣寬']=((t_[:,0].max()-t_[:,0].min())/H,.19); o['衣擺下緣寬']=((b[:,0].max()-b[:,0].min())/H,.235); o['衣擺下緣高']=(y0/H,.44)
    return H,o
R=[prof(f) for f in sys.argv[1:]]
print(f'{"":12s}'+''.join(f'{f.split("/")[-1][:9]:>18s}' for f in sys.argv[1:]))
for k in R[0][1]:
    print(f'{k:12s}'+''.join((f'{o[k][0]:8.3f} 真人{o[k][1]:5.3f}{"  " if abs(o[k][0]/o[k][1]-1)<.08 else " !" if abs(o[k][0]/o[k][1]-1)<.16 else "!!"}' if k in o else ' '*18) for H,o in R))
print('身高',[round(H,3) for H,o in R])
