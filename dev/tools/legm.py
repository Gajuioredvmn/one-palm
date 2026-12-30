import numpy as np, mh, itertools
PM='macrodetails/'; UM=PM+'universal-male-young-'
def rep(name,mix,show=1):
    b=mh.build(mix,1.86); jp=b['jp']; J=lambda n:jp[mh.NAMES.index(n)]; V=b['V']; body=np.unique(np.concatenate([f for f,g in zip(b['F'],b['G']) if g=='body'])); X=V[body]
    def circ(y,xc,zc,r=.16):
        k=(np.abs(X[:,1]-y)<.012)&(np.hypot(X[:,0]-xc,X[:,2]-zc)<r)&(X[:,0]>0.005); q=X[k]; return (q[:,0].max()-q[:,0].min(), q[:,2].max()-q[:,2].min()) if len(q)>4 else (0,0)
    hip,kn,an=J('thighL'),J('shinL'),J('footL'); mid=lambda a,c,t:a+(c-a)*t; o=[]
    for lab,p in (('大腿上',mid(hip,kn,.35)),('大腿中',mid(hip,kn,.6)),('膝',kn),('小腿肚',mid(kn,an,.32)),('腳踝上',mid(kn,an,.85))): c=circ(p[1],p[0],p[2],.13); o.append(f'{lab} {c[0]*100:.1f}x{c[1]*100:.1f}')
    ch=X[(np.abs(X[:,0])<.012)&(X[:,1]>.6)&(X[:,1]<1.1)][:,1].min()
    print(f'{name:10s} 髖 {hip[1]/1.86:.3f} 膝 {kn[1]/1.86:.3f} 踝 {an[1]/1.86:.3f} 胯下 {ch/1.86:.3f} 肩 {J("uarmL")[1]/1.86:.3f} 大腿 {np.linalg.norm(kn-hip)/1.86:.3f} 小腿 {np.linalg.norm(an-kn)/1.86:.3f} 手臂 {(np.linalg.norm(J("larmL")-J("uarmL"))+np.linalg.norm(J("handL")-J("larmL")))/1.86:.3f} |',' '.join(o)); return b
A=[(PM+'asian-male-young',1),(UM+'averagemuscle-averageweight',.75),(UM+'averagemuscle-minweight',.25)]
B=A+[(PM+'proportions/male-young-averagemuscle-averageweight-idealproportions',.8),(PM+'height/male-young-averagemuscle-averageweight-maxheight',.35)]
if __name__=='__main__':
    rep('現在',B); rep('去掉理想',A+[(PM+'height/male-young-averagemuscle-averageweight-maxheight',.35)]); rep('都去掉',A)
    M='measure/measure-'
    for a in(.3,.6,1.): rep(f'理想.3腿短{a}',A+[(PM+'proportions/male-young-averagemuscle-averageweight-idealproportions',.3),(M+'upperleg-height-decr',a),(M+'lowerleg-height-decr',a)])
    for a in(.3,.6): rep(f'短{a}粗.5',A+[(M+'upperleg-height-decr',a),(M+'lowerleg-height-decr',a),(M+'calf-circ-incr',.5),(M+'thigh-circ-incr',.5),(M+'knee-circ-incr',.5),(M+'ankle-circ-incr',.5)])
