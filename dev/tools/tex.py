import cairocffi as ca,numpy as np,math
from PIL import Image
from scipy.ndimage import gaussian_filter as G
S=512; rng=np.random.default_rng(5)
def cv(f,w=S,h=S,ss=2):
    s=ca.ImageSurface(ca.FORMAT_A8,w*ss,h*ss); c=ca.Context(s); c.scale(ss,ss); c.set_line_cap(1); c.set_line_join(1); f(c); a=np.frombuffer(s.get_data(),np.uint8).reshape(h*ss,s.get_stride())[:,:w*ss].astype(float)/255; return a.reshape(h,ss,w,ss).mean((1,3))
def tile(f):   # 四方連續：九宮格重畫
    def g(c):
        for dx in(-S,0,S):
            for dy in(-S,0,S): c.save(); c.translate(dx,dy); f(c); c.restore()
    return cv(g)
def spiral(c,x,y,r,a0,turn,dr=1,end=.12):
    n=60
    for i in range(n+1):
        t=i/n; a=a0+dr*turn*2*math.pi*t; q=r*(1-t*(1-end)); X,Y=x+math.cos(a)*q,y+math.sin(a)*q; (c.move_to if i==0 else c.line_to)(X,Y)
    c.stroke()
def cloud(c,x,y,s,flip=1,rot=0.):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(flip*s,s); c.set_line_width(5.2)
    spiral(c,0,-16,30,math.pi*.5,1.35,1); spiral(c,-36,10,24,0,1.25,-1); spiral(c,36,10,24,math.pi,1.25,1)
    c.move_to(-60,14); c.curve_to(-92,20,-104,44,-150,36); c.stroke(); c.move_to(-54,30); c.curve_to(-84,44,-96,60,-128,58); c.stroke(); c.move_to(58,18); c.curve_to(84,16,92,34,118,26); c.stroke(); c.move_to(-20,36); c.curve_to(0,46,16,46,30,34); c.stroke(); c.restore()
def nrm(h,k): dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; l=np.sqrt(dx*dx+dy*dy+1); return -dx/l,dy/l
def save(i,h,mask,k): nx,ny=nrm(h,k); a=np.stack([nx*.5+.5,ny*.5+.5,mask],-1); Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(f'web/assets/t{i}.webp',quality=93)
y,x=np.mgrid[0:S,0:S]/S; tau=2*np.pi
def noise(b,sd=0): r=np.random.default_rng(sd).standard_normal((S,S)); n=G(r,b,mode='wrap'); return n/n.std()
def twill(n): a=(x*n+y*n)%1; b=(x*n*2)%1; return np.abs(np.sin(np.pi*a))*.7+np.abs(np.sin(np.pi*(y*n*2-x*n*0)))*.3
W=twill(64)
save(0,W+.25*noise(1.2,1)*.5,np.zeros((S,S)),1.0)
def dm(c): cloud(c,170,150,.92); cloud(c,170+256,150+256,.92,-1)
m=tile(dm); save(1,W*.5*(1-m)+m*(.55+.45*np.abs(np.sin(np.pi*(x*128)))) ,m,.9)
def tr(c):
    c.set_line_width(9); [ (c.move_to(-10,q),c.line_to(S+10,q),c.stroke()) for q in (52,S-52)]
    c.set_line_width(4); [ (c.move_to(-10,q),c.line_to(S+10,q),c.stroke()) for q in (72,S-72)]
    for k in(-1,0,1):
        c.save(); c.translate(k*S,0); c.set_line_width(13)
        for i in range(120): t=i/119; X=t*S; Y=S/2+78*math.sin(t*tau); (c.move_to if i==0 else c.line_to)(X,Y)
        c.stroke(); c.set_line_width(12)
        spiral(c,128,222,72,math.pi*.5,1.5,-1); spiral(c,128+256,S-222,72,-math.pi*.5,1.5,-1); spiral(c,256+8,140,40,math.pi*.75,1.3,1); spiral(c,8,S-140,40,-math.pi*.25,1.3,1)
        for q in range(8): a=q/8*tau; c.save(); c.translate(256,372); c.rotate(a); c.scale(1,.42); c.arc(26,0,15,0,tau); c.restore(); c.fill()
        for q in range(8): a=q/8*tau; c.save(); c.translate(0,140); c.rotate(a); c.scale(1,.42); c.arc(26,0,15,0,tau); c.restore(); c.fill()
        c.restore()
m=cv(tr); st=.5+.5*np.sin(tau*(x*70+y*40)); save(2,W*.35*(1-m)+G(m,1.6)*(1.6+.35*st),m,1.0)
def br(c):
    c.set_line_width(7)
    for a in range(-1,3):
        for b in range(-1,5):
            X=a*256+(b%2)*128; Y=b*128; 
            for r in(74,56): c.new_path(); [ (c.move_to if q==0 else c.line_to)(X+r*1.0*math.cos(q/6*tau+math.pi/6)*1.0,Y+r*math.sin(q/6*tau+math.pi/6)) for q in range(6)]; c.close_path(); c.stroke()
            for q in range(6): t=q/6*tau; c.save(); c.translate(X,Y); c.rotate(t); c.scale(1,.5); c.new_path(); c.arc(20,0,13,0,tau); c.restore(); c.fill()
m=tile(br); save(3,W*.4*(1-m)+G(m,1.2)*1.1,m,1.0)
v=noise(3,2)*.5+noise(7,3)*.5; c_=np.abs(noise(5,4)); save(4,-np.exp(-(c_*6)**2)*1.3+noise(1.4,5)*.18+v*.25,np.clip(.5+.25*noise(18,6),0,1),1.2)
m=tile(lambda c:[cloud(c,150,140,.8),cloud(c,406,396,.8,-1)]); save(5,noise(9,7)*1.0-G(m,1.5)*2.2+noise(1.5,8)*.06,m,.9)
a,b=(x*6+y*6)%1,(x*6-y*6)%1; h=np.maximum(np.sin(np.pi*a)**.5*((np.floor(x*6+y*6)+np.floor(x*6-y*6))%2==0),np.sin(np.pi*b)**.5*((np.floor(x*6+y*6)+np.floor(x*6-y*6))%2==1)); save(6,h*4+W*.3,h,1.0)
ln=np.abs(np.sin(np.pi*x*40+.35*noise(12,9)))**.7*((np.floor(x*40)+np.floor(y*40))%2)+np.abs(np.sin(np.pi*y*40+.35*noise(12,10)))**.7*((np.floor(x*40)+np.floor(y*40)+1)%2); save(7,ln*1.6+noise(2,11)*.3,np.clip(.5+.22*noise(20,12)+.1*noise(3,13),0,1),1.0)
# ---- 髮絲貼圖：四種髮片，R＝明暗 G＝深淺 A＝透明 ----
w,hh=256,512; out=np.zeros((hh,w*4,4))
for k in range(4):
    r=np.random.default_rng(20+k); a=np.zeros((hh,w)); l=np.zeros((hh,w)); vv=np.arange(hh)/hh; X=np.arange(w)
    for s in range(150 if k<3 else 60):
        u0=r.beta(1.6,1.6) if k<3 else r.uniform(.08,.92); amp=r.uniform(-.05,.05); ph=r.uniform(0,6); wd=r.uniform(.9,2.4)*(1 if k<3 else .7); en=r.uniform(.72,1.0) if r.random()<.65 else r.uniform(.45,.85); st=r.uniform(-.1,.02); br_=r.uniform(.45,1.)
        cx=(.5+(u0-.5)*(.92-.30*np.clip((vv-.55)/.45,0,1)**1.5)+amp*np.sin(vv*4+ph)*.35)*w; t=np.clip((en-vv)/.16,0,1)*np.clip((vv-st)/.02,0,1); wdv=wd*(.35+.65*np.clip((en-vv)/.3,0,1)); d=np.abs(X[None]-cx[:,None]); g=np.clip(wdv[:,None]+.5-d,0,1)*t[:,None]; l=l*(1-g)+br_*g; a=np.maximum(a,g)
    ed=np.clip(np.minimum(X,w-1-X)/6,0,1); out[:,k*w:(k+1)*w,0]=l; out[:,k*w:(k+1)*w,1]=G(l,(6,1.5)); out[:,k*w:(k+1)*w,2]=a*ed[None]
Image.fromarray((np.clip(out[...,:3],0,1)*255).astype(np.uint8)).save('web/assets/hair.webp',quality=92)
s=Image.new('RGB',(2048,1024)); [s.paste(Image.open(f'web/assets/t{i}.webp').split()[2].convert('RGB') if 0 else Image.open(f'web/assets/t{i}.webp'),((i%4)*512,(i//4)*512)) for i in range(8)]; s.resize((1400,700)).save('r/tex.jpg')
