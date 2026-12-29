import cairocffi as ca,numpy as np,math
from PIL import Image
from scipy.ndimage import gaussian_filter as G
rng=np.random.default_rng(12); S=2048
def leafpath(c,L,w,bend):   # 從葉柄往 +x 長，尖尾
    c.new_path(); c.move_to(0,0); c.curve_to(L*.12,-w*.62,L*.45,-w*.55+bend*.4,L,bend); c.curve_to(L*.45,w*.50+bend*.4,L*.14,w*.60,0,0); c.close_path()
class Lay:
    def __init__(s): s.f=[ca.ImageSurface(ca.FORMAT_ARGB32,S,S) for _ in range(1)]; s.c=ca.Context(s.f[0]); s.c.set_operator(ca.OPERATOR_OVER)
    def arr(s): a=np.frombuffer(s.f[0].get_data(),np.uint8).reshape(S,S,4).astype(float)/255; al=a[...,3]; r=np.where(al>0,a[...,2]/np.maximum(al,1e-3),0); g=np.where(al>0,a[...,1]/np.maximum(al,1e-3),0); return r,g,al
def spray(c,x0,y0,ln,ang,n,sc,droop):   # 一枝：細梗＋一簇一簇往下垂的長葉
    pts=[]; x,y,a=x0,y0,ang; m=26
    for i in range(m+1): pts.append((x,y,a)); x+=math.cos(a)*ln/m; y+=math.sin(a)*ln/m; a+=droop/m
    c.set_line_cap(1)
    for i in range(m): c.set_source_rgba(.42,.45,0,1); c.set_line_width(7*(1-i/m)+2.2); c.move_to(*pts[i][:2]); c.line_to(*pts[i+1][:2]); c.stroke()
    L=[]
    for q in range(n):
        t=rng.uniform(.06,1.)**.85; i=min(m,int(t*m)); px,py,pa=pts[i]; sd=rng.choice([-1,1]); ta=pa+sd*rng.uniform(.3,.9); tl=rng.uniform(30,190)*sc; ex,ey=px+math.cos(ta)*tl,py+math.sin(ta)*tl+tl*.18
        c.set_source_rgba(.40,.42,0,1); c.set_line_width(2.6); c.move_to(px,py); c.line_to(ex,ey); c.stroke(); k=rng.integers(3,6)
        for j in range(k): f=(j-(k-1)/2); L.append((ex-(ex-px)*rng.uniform(0,.45),ey-(ey-py)*rng.uniform(0,.45),ta*.35+(math.pi/2)*.65*(1 if math.cos(ta)>-.2 else 1)+f*.33+rng.normal(0,.20),rng.uniform(96,158)*sc,rng.uniform(10,15)*sc,rng.uniform(-22,22)*sc))
    rng.shuffle(L)
    for idx,(x,y,a,l,w,b) in enumerate(L):
        sh=rng.uniform(.42,.95)*(.58+.42*idx/len(L)); hu=rng.uniform(.25,.65) if rng.random()<.93 else rng.uniform(.75,1.)
        c.save(); c.translate(x,y); c.rotate(a); g=ca.LinearGradient(0,-w*.5,0,w*.5); g.add_color_stop_rgba(0,sh*.80,hu,0,1); g.add_color_stop_rgba(.49,sh,hu,0,1); g.add_color_stop_rgba(.51,sh*.72,hu,0,1); g.add_color_stop_rgba(1,sh*.92,hu,0,1); leafpath(c,l,w,b); c.set_source(g); c.fill(); c.set_source_rgba(min(1,sh*1.22),hu,0,.8); c.set_line_width(1.6); c.move_to(0,0); c.curve_to(l*.2,0,l*.5,b*.35,l,b); c.stroke(); c.restore()
l=Lay(); c=l.c
for k in range(4):
    c.save(); ox,oy=(k%2)*1024,(k//2)*1024; c.rectangle(ox+3,oy+3,1018,1018); c.clip(); c.translate(ox,oy)
    if k==0: spray(c,20,230,900,-.16,84,.92,.62)
    if k==1: spray(c,20,130,860,.18,66,.95,.50); spray(c,300,200,480,.85,26,.85,.4)
    if k==2: spray(c,500,20,760,1.42,80,.88,.25)
    if k==3: spray(c,20,420,900,-.34,62,1.0,.85); spray(c,240,350,520,.30,28,.85,.5)
    c.restore()
r,g,a=l.arr(); 
def bleed(v,a,n=6):
    v=v*(a>.4); w=(a>.4).astype(float)
    for s in (1,2,4,8): b=G(v*w,s); q=G(w,s); m=w<.5; v=np.where(m,b/np.maximum(q,1e-4),v); w=np.where(m&(q>.02),1,w)
    return v
im=np.stack([bleed(r,a),bleed(g,a),a],-1); Image.fromarray((np.clip(im,0,1)*255).astype(np.uint8)).save('web/assets/spray.webp',quality=86)
# 光斑：很多枝葉疊成的影子（四方連續）
C=1024; s=ca.ImageSurface(ca.FORMAT_A8,C,C); c=ca.Context(s)
for i in range(620):
    x,y,a,l_,w=rng.uniform(0,C),rng.uniform(0,C),rng.uniform(0,2*np.pi),rng.uniform(40,92),rng.uniform(8,14); k=rng.integers(2,6)
    for dx in(-C,0,C):
        for dy in(-C,0,C):
            for j in range(k): c.save(); c.translate(x+dx,y+dy); c.rotate(a+(j-k/2)*.38); c.set_source_rgba(1,1,1,.92); leafpath(c,l_,w,6); c.fill(); c.restore()
A=np.frombuffer(s.get_data(),np.uint8).reshape(C,s.get_stride())[:,:C].astype(float)/255; n=G(rng.standard_normal((C,C)),60,mode='wrap'); n/=n.std(); mix=np.clip(.5+n*.45,0,1); v=1-(G(A,3.2,mode='wrap')*(1-mix)+G(A,9,mode='wrap')*mix); hole=np.clip(.55+.5*G(rng.standard_normal((C,C)),34,mode='wrap')*34*3.3,0,1); v=np.clip((v-.18)*1.5,0,1)*(.45+.55*hole); print('光斑平均',v.mean()); Image.fromarray((np.clip(v,0,1)*255).astype(np.uint8)).resize((512,512),Image.LANCZOS).convert('RGB').save('web/assets/cookie.webp',quality=90)
# 雜訊：R 大塊 G 中 B 細
q=[]
for b in (40,11,2.2): n=G(rng.standard_normal((512,512)),b,mode='wrap'); q.append(np.clip(.5+n/n.std()*.21,0,1))
Image.fromarray((np.stack(q,-1)*255).astype(np.uint8)).save('web/assets/noise.webp',quality=94)
v=np.zeros((512,1536,3)); v[:,:512]=(np.asarray(Image.open('web/assets/spray.webp').resize((512,512)))/255.); v[:,512:1024]=np.asarray(Image.open('web/assets/cookie.webp'))/255.; v[:,1024:]=np.asarray(Image.open('web/assets/noise.webp'))/255.; Image.fromarray((v*255).astype(np.uint8)).save('r/lv.jpg')
