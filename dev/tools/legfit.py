"""把腿調回真人比例：fit(mix, 目標) → 多加的 MakeHuman 目標與份量（存在 legfit.json）"""
import numpy as np, mh, json, sys
from scipy.optimize import minimize
from scipy.spatial import ConvexHull
M='measure/measure-'
KS=[M+'upperleg-height-decr',M+'lowerleg-height-decr',M+'napetowaist-dist-incr',M+'neck-height-decr',M+'waisttohip-dist-incr',M+'calf-circ-incr',M+'ankle-circ-incr',M+'knee-circ-incr',M+'thigh-circ-incr']
S=json.load(open(mh.D+'rigs/default.mhskel')); _o=mh.obj(); _F,_G=_o[1],_o[2]; BD=np.unique(np.concatenate([f for f,g in zip(_F,_G) if g=='body'])); SRC={r[0]:r[2] for r in mh.RIG}
def verts(mix):
    V=_o[0].copy()
    for n,w in mix: I,X=mh.target(n); V[I]+=X*w
    return V
def meas(V):
    B=V[BD]; y0=B[:,1].min(); h=B[:,1].max()-y0; V=(V-[0,y0,0])/h; B=V[BD]; J=lambda k:V[S['joints'][SRC[k]+'____head']].mean(0); hip,kn,an,sh,nk=J('thighL'),J('shinL'),J('footL'),J('uarmL'),J('head')
    def cir(a,c,t):
        p=a+(c-a)*t; k=(np.abs(B[:,1]-p[1])<.0085)&(np.hypot(B[:,0]-p[0],B[:,2]-p[2])<.085)&(B[:,0]*np.sign(p[0])>.002); q=B[k][:,[0,2]]
        if len(q)<6: return 0
        H=ConvexHull(q); return H.area
    return dict(hip=hip[1],knee=kn[1],ank=an[1],sh=sh[1],head=nk[1],crotch=B[(np.abs(B[:,0])<.007)&(B[:,1]>.33)&(B[:,1]<.6)][:,1].min(),thigh=max(cir(hip,kn,t) for t in(.5,.55,.6)),kneeC=max(cir(kn,an,t) for t in(-.03,0,.03)),calf=max(cir(kn,an,t) for t in(.22,.27,.32,.37)),ankC=min(q for q in[cir(kn,an,t) for t in(.80,.84,.88)] if q>0))
if __name__=='__main__':
    import re
    src=open('wear.py').read(); i=src.index("WHO=os.environ"); j=src.index(")[WHO]"); g={'os':__import__('os')}; exec(src[i:j].replace("CFG=dict(","CFG=dict(")+")",g); C=g['CFG']
    for w,c in C.items():
        c['body']=[m for m in c['body'] if 'measure' not in m[0]]; m=meas(verts(c['body'])); print(w,c['s'],' '.join(f'{k} {v:.3f}' for k,v in m.items()))
    TG=dict(boy=(.506,.806,.228,.140,.212,.297),lai=(.501,.803,.234,.142,.218,.310),t1=(.508,.803,.216,.133,.203,.277),t2=(.501,.801,.252,.146,.238,.350),t3=(.508,.806,.220,.137,.206,.285),g1=(.516,.809,.214,.134,.202,.275),g2=(.501,.803,.234,.140,.218,.310),g3=(.505,.801,.219,.132,.206,.282),g4=(.497,.801,.250,.146,.236,.335))
    out={}
    for w,c in C.items():
        base=verts(c['body']); D=[]
        for k in KS:
            Z=np.zeros_like(base); I,X=mh.target(k); Z[I]=X; D.append(Z)
        t=dict(zip(('hip','sh','calf','ankC','kneeC','thigh'),TG[w])); t['knee']=.0415+(t['hip']-.0415)*.497; W=dict(knee=30,hip=40,sh=22,calf=6,ankC=6,kneeC=5,thigh=4)
        def cost(x):
            m=meas(base+sum(a*d for a,d in zip(x,D))); return sum((W[k]*(m[k]-v)*10)**2 for k,v in t.items())+.0025*float((x**2).sum())+30*max(0,m['head']-.914)**2*1e3
        x=np.full(len(KS),.25); best=minimize(cost,x,method='Powell',bounds=[(0,1.25)]*len(KS),options=dict(maxiter=14,xtol=1e-2,ftol=1e-3)); x=best.x; m=meas(base+sum(a*d for a,d in zip(x,D))); out[w]=[[k,round(float(a),3)] for k,a in zip(KS,x) if a>.01]
        print(w,' '.join(f'{k} {v:.3f}' for k,v in m.items()),'|',np.round(x,2),flush=True)
    json.dump(out,open('legfit.json','w'),indent=0)
