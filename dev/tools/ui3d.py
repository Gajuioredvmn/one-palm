"""介面用的木頭、青銅、布、墨：Blender 做的＋numpy 畫的。python3 ui3d.py [bar div tray cloth ink gold]"""
import sys; A=[a for a in sys.argv[1:]]; sys.argv=['x','__none']; from icons3d import *; from PIL import Image,ImageFilter; from scipy import ndimage as nd
def ortho(w,h,px,py,name,key=(-.5,.9,1.),exp=-.6,ze=6,kE=3.2):
    s=bpy.context.scene; cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.ortho_scale=max(w,h); o=bpy.data.objects.new('c',cam); bpy.context.collection.objects.link(o); o.location=(0,0,ze); s.camera=o
    for loc,e,col,ang in((key,kE,(1,.88,.72),.25),((.8,.2,1.),.8,(.70,.82,1),.8),((.2,-1,.5),.7,(1,.72,.45),.4)):
        l=bpy.data.lights.new('l','SUN'); l.energy=e; l.color=col; l.angle=ang; q=bpy.data.objects.new('l',l); bpy.context.collection.objects.link(q); q.rotation_euler=(-V(loc)).to_track_quat('-Z','Y').to_euler()
    s.view_settings.exposure=exp; s.render.resolution_x=px; s.render.resolution_y=py; s.render.filepath=f'/home/claude/wx/ic/ui_{name}.png'; bpy.ops.render.render(write_still=True); print('畫好',name)
bronze=lambda:mat((.44,.27,.10),.36,1,bump=(16,.18),var=.55,sc=7,col2=(.085,.085,.055))
jade=lambda:mat((.16,.42,.26),.22,bump=(5,.05),var=.35,sc=4,sss=.5,coat=.6)
def bar():
    m=bronze(); W=6.9
    for y in(.20,-.20): curve([(-W,y,0),(W,y,0)],.045,m); curve([(-W,y*1.38,-.02),(W,y*1.38,-.02)],.018,m)
    for sg in(1,-1):
        pr=[(0,0),(.12,0),(.30,.05),(.34,.12),(.30,.19),(.20,.24),(.20,.30),(.33,.36),(.36,.46),(.33,.56),(.20,.62),(.14,.68),(.15,.76),(.23,.86),(.24,.98),(.16,1.10),(.05,1.18),(0,1.20)]
        o=lathe(pr,m,48); o.rotation_euler=(0,sg*pi/2,0); o.location=(sg*W-.0,0,0); mod(o,'SUBSURF',levels=1,render_levels=1); [curve([(sg*(W+.46),.365*cos(a)*1.0,.365*sin(a)) for a in np.linspace(0,2*pi,40)],.022,m)]
        b=lathe([(0,-.17),(.10,-.14),(.165,-.06),(.175,.0),(.165,.06),(.10,.14),(0,.17)],jade(),32); b.rotation_euler=(0,pi/2,0); b.location=(sg*(W-.16),0,.05)
    ortho(16.4,1.17,1120,80,'bar',exp=-.35)
def div():
    m=bronze(); 
    for sg in(1,-1):
        n=60; pts=[(sg*(.95+q*6.6),0,0) for q in np.linspace(0,1,n)]; curve(pts,.040,m,radii=[1-.93*(i/(n-1))**2.2 for i in range(n)])
        # 雲頭捲
        sp=lambda cx,cy,r0,t0,t1,k,f:[(sg*(cx+r0*(1-k*u)*cos(t0+(t1-t0)*u)),cy+f*r0*(1-k*u)*sin(t0+(t1-t0)*u),.02) for u in np.linspace(0,1,48)]
        for f in(1,-1): curve(sp(.98,.17*f,.17,-pi*.5,pi*1.9,.80,f),.034,m,radii=[1-.45*i/47 for i in range(48)]); curve(sp(1.42,.11*f,.11,-pi*.5,pi*1.8,.80,f),.026,m,radii=[1-.45*i/47 for i in range(48)])
        curve([(sg*(.42+.52*u),.10*sin(u*pi)*1.2,.02) for u in np.linspace(0,1,24)],.030,m); curve([(sg*(.42+.52*u),-.10*sin(u*pi)*1.2,.02) for u in np.linspace(0,1,24)],.030,m)
    b=lathe([(0,-.10),(.16,-.09),(.24,-.04),(.26,.0),(.24,.05),(.16,.11),(0,.14)],jade(),6); b.location=(0,0,.05); mod(b,'BEVEL',width=.03,segments=3); curve([(.31*cos(a),.31*sin(a),0) for a in np.linspace(0,2*pi,49)],.034,m); curve([(.40*cos(a),.40*sin(a),0) for a in np.linspace(0,2*pi,49)],.014,m)
    ortho(15.6,.92,1120,66,'div',exp=-.3)
def tray():
    wd=mat((.085,.038,.020),.38,bump=(5,.25),var=.6,sc=3,coat=.35); m=bronze(); S=1.0
    def rr(s,r=.10,n=8): return [(sx*(s-r)+r*cos(a),sy*(s-r)+r*sin(a)) for sx,sy,a0 in((1,1,0),(-1,1,pi/2),(-1,-1,pi),(1,-1,1.5*pi)) for a in np.linspace(a0,a0+pi/2,n)]
    L=[(S,-.10),(S,.14),(S-.045,.19),(S-.10,.17),(S-.135,.02),(S-.20,-.03)]; P=[rr(s) for s,_ in L]; n=len(P[0]); vs=[(x,y,z) for p,(s,z) in zip(P,L) for x,y in p]; fs=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(L)-1) for i in range(n)]+[tuple((len(L)-1)*n+i for i in range(n))]; o=obj(vs,fs,wd); mod(o,'EDGE_SPLIT',split_angle=.7)
    for sx in(1,-1):
        for sy in(1,-1):
            curve([(sx*(S-.42),sy*(S-.045),.20),(sx*(S-.13),sy*(S-.045),.20),(sx*(S-.05),sy*(S-.05),.20),(sx*(S-.045),sy*(S-.13),.20),(sx*(S-.045),sy*(S-.42),.20)],.040,m)
            for q in((S-.42,S-.045),(S-.045,S-.42)): bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8,radius=.062,location=(sx*q[0],sy*q[1],.20)); bpy.context.object.data.materials.append(m); bpy.ops.object.shade_smooth()
    ortho(2.12,2.12,212,212,'tray',exp=-.35)
def cloth_():
    # 攤開的藍布包袱：四邊有皺、有十字繡
    W,Hh=3.9,3.7; n,mv=230,218; rs=np.random.default_rng(4); x=np.linspace(-W/2-.15,W/2+.15,n); y=np.linspace(-Hh/2-.3,Hh/2,mv); X,Y=np.meshgrid(x,y); Z=np.zeros_like(X)
    for _ in range(16): a=rs.uniform(-.55,.55)+(pi/2 if rs.random()<.42 else 0); d=X*cos(a)+Y*sin(a); c=rs.uniform(-1.9,1.9); w=rs.uniform(.045,.13); u=-X*sin(a)+Y*cos(a); f=np.clip((u-rs.uniform(-1.6,.6))/.6,0,1)*np.clip((rs.uniform(.4,2.6)-u)/.6,0,1); Z+=rs.uniform(.03,.085)*np.exp(-((d-c-.10*np.sin(u*2+_))/w)**2)*f
    Z+=nd.gaussian_filter(rs.normal(size=X.shape),12)*1.1+nd.gaussian_filter(rs.normal(size=X.shape),4)*.10; e=np.clip((Hh/2-Y)/.30,0,1); top=Hh/2-.10-.05*np.sin(X*3.1+.6)-.045*np.sin(X*7.3)-.03*np.sin(X*13); Y=np.where(Y>top-.0,top+(Y-top)*.15,Y); Z+=.07*np.exp(-((Y-top)/.09)**2)
    vs=np.c_[X.ravel(),Y.ravel(),Z.ravel()]; fs=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(mv-1) for i in range(n-1)]; m=mat((.040,.092,.165),.94,wave=(150,.22,'Y'),bump=(40,.2),var=.16,sc=1.3,sheen=.30); obj(vs,fs,m); th=mat((.36,.42,.46),.85,var=.1); from scipy.interpolate import RegularGridInterpolator as RG; g=RG((y,x),Z,bounds_error=False,fill_value=0)
    P=[]; F=[]
    def st(a,b):   # 一針
        q=[]; 
        for u in np.linspace(0,1,5): xx,yy=a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u; q.append((xx,yy,float(g((yy,xx)))+.010+.012*sin(u*pi)))
        d=np.array([b[0]-a[0],b[1]-a[1]]); d=d/np.linalg.norm(d); s=np.array([-d[1],d[0]])*.0065; k=len(P)
        for i,(xx,yy,zz) in enumerate(q): w=1-.45*abs(i/2-1); P.extend([(xx-s[0]*w,yy-s[1]*w,zz-.006),(xx,yy,zz+.004),(xx+s[0]*w,yy+s[1]*w,zz-.006)])
        for i in range(4): F.extend([(k+i*3,k+i*3+1,k+i*3+4,k+i*3+3),(k+i*3+1,k+i*3+2,k+i*3+5,k+i*3+4)])
    for xx in np.arange(-W/2,W/2,.235):
        for yy in np.arange(-Hh/2,Hh/2-.30,.235): 
            jx,jy=rs.normal(0,.006,2); st((xx-.042+jx,yy+jy),(xx+.042+jx,yy+jy)); st((xx+jx,yy-.042+jy),(xx+jx,yy+.042+jy))
    for xx in np.arange(-W/2-.1,W/2+.1,.11): t=lambda q:Hh/2-.10-.05*sin(q*3.1+.6)-.045*sin(q*7.3)-.03*sin(q*13)-.085; st((xx,t(xx)),(xx+.066,t(xx+.066)))
    obj(P,F,th,0); bpy.context.scene.cycles.samples=48; ortho(W,Hh,1080,1024,'cloth',key=(-.75,.75,.62),exp=-.35,kE=3.6)
def ink():
    # 乾筆掃過去的一道墨：左濃右枯
    rs=np.random.default_rng(9); W,Hh=1024,256; y=np.linspace(-1,1,Hh)[:,None]; x=np.linspace(0,1,W)[None,:]; br=nd.gaussian_filter1d(rs.normal(size=Hh),1.3)*1.6; br=(br-br.min())/(br.max()-br.min()); n1=nd.gaussian_filter(rs.normal(size=(Hh,W)),(1.1,46)); n1/=n1.std(); n2=nd.gaussian_filter(rs.normal(size=(Hh,W)),(9,30)); n2/=n2.std()
    ed=.86+.05*np.sin(x*9+.7)+.03*np.sin(x*23); body=1/(1+np.exp((np.abs(y+.03*np.sin(x*5))-ed+.030*n1)/.022)); dry=np.clip((x-.40)/.60,0,1)**1.35; lim=dry*1.25+.10*n1*dry**.5; a=body*np.clip((br[:,None]-lim+.28)/.20,0,1); a*=np.clip((x+.0)/.004,0,1); dens=.80+.10*n2-.18*dry; al=np.clip(a*dens,0,1)*np.clip((1.0-x)/.06,0,1); rgb=np.zeros((Hh,W,3))+np.array([13,10,9])+4*n2[...,None]; Image.fromarray(np.dstack([np.clip(rgb,0,255),al*255]).astype('u1'),'RGBA').save('ic/ui_ink.png')
    # 大字背後的一團潑墨
    S=512; yy,xx=np.mgrid[0:S,0:S]/S*2-1; r=np.hypot(xx,yy*1.25); an=np.arctan2(yy,xx); nn=nd.gaussian_filter(rs.normal(size=(S,S)),22); nn/=nn.std(); k=rs.normal(size=7); rim=.62+sum(.045*k[i]*np.cos((i+2)*an+i) for i in range(7))+.06*nn; a=1/(1+np.exp((r-rim)/.035)); a*=.62+.22*np.clip((r-rim+.20)/.16,0,1)+.10*nn; 
    for _ in range(46): t=rs.uniform(0,2*pi); d=rs.uniform(.68,.97); s=rs.uniform(.004,.022); a=np.maximum(a,.85/(1+np.exp((np.hypot(xx-d*cos(t),yy-d*sin(t)*.8)-s)/.004)))
    Image.fromarray(np.dstack([np.zeros((S,S,3))+[13,10,9],np.clip(a,0,1)*255]).astype('u1'),'RGBA').save('ic/ui_blot.png')
def gold():
    rs=np.random.default_rng(2); W,Hh=512,256; n=nd.gaussian_filter(rs.normal(size=(Hh,W)),(3,26)); n/=n.std(); m=nd.gaussian_filter(rs.normal(size=(Hh,W)),1.0); m/=m.std(); y=np.linspace(0,1,Hh)[:,None]; g=np.interp(y,[0,.30,.46,.56,.72,1],[.98,.80,.62,.90,.66,.42])+.055*n+.022*m; c0,c1,c2=np.array([92,50,16]),np.array([214,158,72]),np.array([255,240,196]); g=np.clip(g,0,1)[...,None]; c=np.where(g<.6,c0+(c1-c0)*(g/.6),c1+(c2-c1)*((g-.6)/.4)); Image.fromarray(np.clip(c,0,255).astype('u1')).save('ic/ui_gold.png')
    j=np.interp(y,[0,.12,.32,.55,.85,1],[.95,1,.72,.50,.38,.55])+.05*n+.02*m; j=np.clip(j,0,1)[...,None]; a0,a1,a2=np.array([14,58,46]),np.array([58,150,112]),np.array([206,246,214]); c=np.where(j<.6,a0+(a1-a0)*(j/.6),a1+(a2-a1)*((j-.6)/.4)); Image.fromarray(np.clip(c,0,255).astype('u1')).save('ic/ui_jade.png')
R=dict(bar=bar,div=div,tray=tray,cloth=cloth_,ink=ink,gold=gold)
for k,f in R.items():
    if A and k not in A: continue
    if k not in('ink','gold'): reset()
    f()
