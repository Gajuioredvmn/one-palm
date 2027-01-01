"""一座山：輪廓、脊線、斧劈皴、苔點、小松樹，底下化進雲裡"""
from brush import *
def profile(r,w,h,steps,sharp,lean):
    """從山頂往下：每一階往外走一點、往下走很多；回傳左右兩邊的輪廓"""
    def side(sg):
        P=[(0,0)]; x=0; y=0; n=steps+r.integers(-1,2)
        for i in range(n):
            t=(i+1)/n; dy=h/n*r.uniform(.6,1.4); dx=w*(t**sharp-(i/n)**sharp)*r.uniform(.5,1.6); ld=r.random()<.5
            if ld: P+= [(sg*(x+dx*.9),y+dy*.12),(sg*(x+dx*.95),y+dy*.9)]
            else: P+= [(sg*(x+dx*.25),y+dy*.55),(sg*(x+dx),y+dy)]
            x+=dx; y+=dy
        P=np.array(P); P[:,1]*=h/P[-1,1]; P[:,0]*=1; P[:,0]+=lean*P[:,1]/h*w; return P
    return side(-1),side(1)
def jag(P,r,w,sc):
    """岩石的邊：大塊的折角＋小崩口，不要圓滑"""
    Q=[P[0]]
    for a,b in zip(P[:-1],P[1:]):
        L=np.linalg.norm(b-a); k=max(2,int(L/(15*sc))); d=(b-a)/max(L,1e-6); n=np.array([-d[1],d[0]])
        for i in range(1,k+1): Q.append(a+(b-a)*i/k+n*r.normal(0,1)*min(w*.045,5.5*sc)*(1 if i<k else .3)*(2.2 if r.random()<.12 else 1))
    return np.array(Q)
def tiny_pine(I,x,y,s,ink=.9,clip=None,lean=0):
    r=I.r; h=s*r.uniform(.8,1.3); tx=x+lean*h*.5; I.stroke([(x,y),(x+lean*h*.2+r.normal(0,h*.05),y-h*.5),(tx,y-h)],max(1.6,s*.07),ink,.15,(.05,.3),step=3,hair=3)
    for k in range(r.integers(3,6)): t=.35+.65*k/4; cx=x+(tx-x)*t+r.normal(0,h*.07); cy=y-h*t; L=h*r.uniform(.22,.42)*(1.25-t*.7); [I.stroke([(cx-L*r.uniform(.5,1),cy+j*s*.035+r.normal(0,1)),(cx+L*r.uniform(.5,1),cy+j*s*.035-r.random()*2)],max(2,s*.075),ink*r.uniform(.6,1),.25,(.25,.3),step=3,hair=4) for j in range(2)]
def peak(I,cx,top,w,h,tone=1.,steps=6,sharp=1.1,lean=0.,fade=(.50,.98),cun=1.,trees=6,contour=1.,seed=0,warm=.0,cool=.0,scale=1.):
    r=I.r=np.random.default_rng(seed); L,R=profile(r,w,h,steps,sharp,lean); L=jag(L,r,w,scale)+[cx,top]; R=jag(R,r,w,scale)+[cx,top]; m=I.poly(np.vstack([L,R[::-1]])); yy=(np.arange(I.h)[:,None]-top)/h; n1=fbm(I.h,I.w,w*.9,4,seed+3); ft=np.clip((fade[1]+(n1-.5)*.42-yy)/(fade[1]-fade[0]),0,1); ft=ft*ft*(3-2*ft); a=m*ft
    I.K*=1-a; I.C=I.C*(1-a[...,None])+a[...,None]; I.A=np.maximum(I.A,a)   # 後面的山被蓋住
    K0=I.K.copy(); clip=np.clip(a*1.15,0,1)
    # 染：背光那一面深，越往下越淡
    sl=np.clip(((np.arange(I.w)[None]-cx-lean*w*np.clip(yy,0,1))/(w*(.25+.9*np.clip(yy,0,1)))),-1,1); nn=fbm(I.h,I.w,w*.30,5,seed+7); shade=np.clip(.30+.45*sl+(nn-.5)*1.5,0,1)*(1.08-.75*np.clip(yy,0,1)); I.wash(shade*m,.50*tone,.15,4*scale,clip); I.wash((np.clip(shade*1.5-.55,0,1)**1.3)*m*(nn>.42),.62*tone,.25,2.2*scale,clip); I.wash(np.clip(1-yy*2.6,0,1)*m,.26*tone,.0,10*scale,clip)
    if warm or cool: I.C=I.C*(1-clip[...,None]*np.array([0,.10,.24])*warm*shade[...,None]-clip[...,None]*np.array([.22,.10,0])*cool)
    # 脊線：從山頂、山肩往下，每一條的背光側用側鋒劈
    sp=[]; ns=max(3,int(w/(52*scale)))
    for k in range(ns):
        side=R if r.random()<.55 else L; i0=int(len(side)*max(0,(k-1)/ns)*r.uniform(.5,.95)); p=side[i0].copy(); 
        if k==0: p=np.array([cx,top+2.])
        sg=-1 if side is R else 1; Q=[p.copy()]; dl=h*r.uniform(.30,.62); m_=r.integers(5,8); dr=sg*r.uniform(.05,.55)*w*.35
        for j in range(m_): p=p+[dr/m_+r.normal(0,w*.030),dl/m_]; Q.append(p.copy())
        sp.append(np.array(Q)); I.stroke(Q,[9*scale,7*scale,4*scale,2*scale],.72*tone,.45,(.03,.5),clip=clip)
    for Q in sp:
        S=spl(Q,step=9*scale); ln=len(S)
        for i in range(0,ln,1):
            t=i/ln; 
            if r.random()>cun*(.95-.55*t): continue
            sd=1 if r.random()<.78 else -1; a_=np.radians(r.uniform(58,80)); le=r.uniform(26,74)*scale*(1.1-.5*t); o=S[i]+[sd*r.uniform(0,20)*scale,r.uniform(-6,8)*scale]; e=o+np.array([sd*np.cos(a_),np.sin(a_)])*le; mid=(o+e)/2+r.normal(0,3*scale,2); I.stroke([o,mid,e],[r.uniform(9,19)*scale,r.uniform(5,11)*scale,2*scale],r.uniform(.35,.95)*tone*(1.05-.5*t),r.uniform(.45,.95),(.05,.5),step=6,clip=clip)
    # 散的披麻皴補滿面
    for _ in range(int(cun*w*h/(5200*scale*scale))):
        t=r.beta(1.2,2.0); y=top+h*t; x=cx+lean*w*t+r.uniform(-1,1)*w*(.15+.9*t); 
        if not(0<=int(y)<I.h and 0<=int(x)<I.w) or clip[int(y),int(x)]<.2 or (shade[int(y),int(x)]<.34 and r.random()<.75): continue
        sd=np.sign(x-cx-lean*w*t) or 1; le=r.uniform(30,95)*scale; e=(x+sd*le*r.uniform(.05,.45),y+le); I.stroke([(x,y),((x+e[0])/2+r.normal(0,4),(y+e[1])/2),e],r.uniform(2.5,7)*scale,r.uniform(.25,.75)*tone*(1.05-.6*t),r.uniform(.4,.8),(.1,.5),step=8,clip=clip)
    # 輪廓：粗細不一、有斷筆
    for side in (L,R):
        i=0
        while i<len(side)-4:
            j=min(len(side),i+r.integers(7,20)); t=i/len(side); I.stroke(side[i:j]+r.normal(0,.8*scale,2),[r.uniform(2,5)*scale,r.uniform(4,15)*scale*contour,r.uniform(1,5)*scale],r.uniform(.45,1)*tone*(1.08-.62*t),r.uniform(.3,.8),(.08,.3),step=7,clip=np.clip(cv2.GaussianBlur(clip,(0,0),5*scale)*1.8,0,1)); i=j+r.integers(-2,4)
    # 苔點、小松
    for _ in range(int(trees*4)): side=R if r.random()<.5 else L; i=int(len(side)*r.uniform(.02,.62)); I.dots(side[i][0]-np.sign(side[i][0]-cx)*r.uniform(0,16)*scale,side[i][1]+4*scale,r.integers(3,8),7*scale,4.2*scale,.85*tone)
    for _ in range(trees): side=R if r.random()<.5 else L; i=int(len(side)*r.uniform(.0,.50)); tiny_pine(I,side[i][0]-np.sign(side[i][0]-cx)*3*scale,side[i][1]+3*scale,r.uniform(26,52)*scale,.95*tone,lean=np.sign(side[i][0]-cx)*r.uniform(0,.5))
    I.A=np.maximum(I.A,np.clip((I.K-K0*0)*1.3,0,1)*(yy<fade[1]))
    return L,R

def massif(I,cx,top,w,h,seed,tone=1.,scale=1.,n=5,trees=5,warm=.4,cool=0,fade=(.5,.98),cun=1.,lean=0.,sharp=1.1):
    """一座大山：主峰＋前面一塊塊比較矮的岩峰疊上去"""
    r=np.random.default_rng(seed); peak(I,cx,top,w,h,tone*.92,7,sharp,lean,fade,cun,trees,1.,seed,warm,cool,scale); S=[]
    for k in range(n):
        sg=(-1)**k*(1 if r.random()<.85 else -1); q=(k+1)/n; S.append((top+h*(.10+.52*q*r.uniform(.75,1.1)),cx+lean*w*q*.6+sg*w*r.uniform(.25,.85)*(.35+.75*q),w*r.uniform(.28,.52)*(1-.12*q)))
    for t,x,ww in sorted(S): hh=(top+h-t)*r.uniform(.72,1.0); peak(I,x,t,ww,hh,tone*r.uniform(.9,1.08),r.integers(4,7),r.uniform(.8,1.3),r.uniform(-.2,.2),(fade[0]*.92,fade[1]),cun*1.15,max(1,trees-2),1.,int(r.integers(1e6)),warm,cool,scale*.92)
