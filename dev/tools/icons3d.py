"""東西的圖：用 Blender 做成立體的再拍（Cycles）。python3 icons3d.py [哪幾樣]  → ic/*.png，再壓成 web/assets/ui/*.webp"""
import bpy,sys,math,random,pickle,numpy as np,os; from mathutils import Vector as V, Matrix, Quaternion as Q
from math import pi,sin,cos
ONLY=[a for a in sys.argv[1:] if not a.startswith('-')]; KAI='/home/claude/fonts/wk.ttf'; BOKU='/home/claude/wx/src/YujiBoku-Regular.ttf'; RES=320; rnd=random.Random(5)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=72; s.cycles.use_denoising=True; s.render.film_transparent=True; s.render.resolution_x=s.render.resolution_y=RES; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - High Contrast'; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'
    try: s.cycles.denoiser='OPENIMAGEDENOISE'
    except Exception: pass
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.60,.62,.68,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55
def mat(col,rough=.7,metal=0,bump=None,var=.25,sc=14,sss=0,col2=None,wave=None,sheen=0,spec=.5,coat=0):
    m=bpy.data.materials.new('m'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']; b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Specular IOR Level'].default_value=spec
    tc=n.new('ShaderNodeTexCoord'); nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=sc; nz.inputs['Detail'].default_value=8; l.new(tc.outputs['Object'],nz.inputs['Vector']); r=n.new('ShaderNodeValToRGB'); c2=col2 or tuple(max(0,c*(1-var*1.6)) for c in col); c1=tuple(min(1,c*(1+var*.7)) for c in col); r.color_ramp.elements[0].color=(*c2,1); r.color_ramp.elements[1].color=(*c1,1); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[1].position=.68; l.new(nz.outputs['Fac'],r.inputs['Fac']); l.new(r.outputs['Color'],b.inputs['Base Color'])
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(.06,.035,.02)
    if sheen: b.inputs['Sheen Weight'].default_value=sheen
    if coat: b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.12
    h=None
    if bump: nb=n.new('ShaderNodeTexNoise'); nb.inputs['Scale'].default_value=bump[0]; nb.inputs['Detail'].default_value=6; l.new(tc.outputs['Object'],nb.inputs['Vector']); h=nb.outputs['Fac']; bs=bump[1]
    if wave: # 布紋：兩個方向的細波
        w1=n.new('ShaderNodeTexWave'); w2=n.new('ShaderNodeTexWave'); w1.bands_direction='X'; w2.bands_direction=wave[2] if len(wave)>2 else 'Z'
        for w in(w1,w2): w.inputs['Scale'].default_value=wave[0]; w.inputs['Distortion'].default_value=1.2; w.inputs['Detail'].default_value=1; l.new(tc.outputs['Object'],w.inputs['Vector'])
        mx=n.new('ShaderNodeMath'); mx.operation='MAXIMUM'; l.new(w1.outputs['Fac'],mx.inputs[0]); l.new(w2.outputs['Fac'],mx.inputs[1])
        if h: ad=n.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.6; l.new(h,ad.inputs[0]); l.new(mx.outputs[0],ad.inputs[2]); h=ad.outputs[0]
        else: h=mx.outputs[0]
        bs=wave[1]
    if h: bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bs; bp.inputs['Distance'].default_value=.02; l.new(h,bp.inputs['Height']); l.new(bp.outputs['Normal'],b.inputs['Normal'])
    return m
def tex_mat(img,nrm=None,rough=.85,tint=(1,1,1),sheen=.2,bright=1.):
    m=bpy.data.materials.new('t'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']; b.inputs['Roughness'].default_value=rough; b.inputs['Sheen Weight'].default_value=sheen; t=n.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; l.new(t.outputs['Color'],mx.inputs[6]); mx.inputs[7].default_value=(*[c*bright for c in tint],1); l.new(mx.outputs[2],b.inputs['Base Color'])
    if nrm: t2=n.new('ShaderNodeTexImage'); t2.image=bpy.data.images.load(nrm); t2.image.colorspace_settings.name='Non-Color'; nm=n.new('ShaderNodeNormalMap'); l.new(t2.outputs['Color'],nm.inputs['Color']); l.new(nm.outputs['Normal'],b.inputs['Normal'])
    return m
def obj(P,F,m=None,smooth=1,uv=None,name='o'):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,p)) for p in P],[],[tuple(int(i) for i in f) for f in F]); me.update(); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if uv is not None: u=me.uv_layers.new(); u.data.foreach_set('uv',np.asarray(uv)[[i for f in F for i in f]].ravel().astype(float))
    if m: me.materials.append(m)
    return o
def mod(o,t,**k):
    q=o.modifiers.new(t,t); 
    for a,b in k.items(): setattr(q,a,b)
    return q
def curve(pts,r,m,cyc=False,radii=None,res=6):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=res; s=c.splines.new('NURBS' if 0 else 'POLY'); s.points.add(len(pts)-1); s.use_cyclic_u=cyc
    for i,p in enumerate(pts): s.points[i].co=(*p,1); s.points[i].radius=radii[i] if radii else 1
    s.use_smooth=True; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); c.materials.append(m); c.use_fill_caps=True; return o
def cr(pts,k=8):
    P=[V(p) for p in pts]; o=[]
    for i in range(len(P)-1):
        a,b,c,d=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)]
        for q in range(k): u=q/k; o.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return o+[P[-1]]
def rope(pts,r,m,twist=9.,strands=3,cyc=False,fray=0):
    if len(pts)<22 and not cyc: pts=cr(pts,9)
    P=[V(p) for p in pts]; n=len(P); T=[(P[(i+1)%n if cyc else min(i+1,n-1)]-P[i-1 if cyc or i else 0]).normalized() for i in range(n)]; N=[]; up=V((0,0,1)) if abs(T[0].z)<.9 else V((1,0,0)); a=(up-T[0]*up.dot(T[0])).normalized()
    for i in range(n): a=(a-T[i]*a.dot(T[i])).normalized(); N.append(a.copy())
    d=0; D=[0]
    for i in range(1,n): d+=(P[i]-P[i-1]).length; D.append(d)
    for s in range(strands):
        pp=[]
        for i in range(n): th=D[i]*twist/r*.12+s*2*pi/strands; B=T[i].cross(N[i]); f=1+(fray*max(0,(i-n*.9)/(n*.1)) if fray else 0); pp.append(P[i]+(N[i]*cos(th)+B*sin(th))*r*.56*f)
        curve(pp,r*.60,m,cyc)
def ribbon(pts,w,m,th=.012,side=(0,1,0),tw=None):
    if len(pts)<16: pts=cr(pts,6)
    P=[V(p) for p in pts]; n=len(P); vs=[];fs=[];uv=[]; d=0
    for i in range(n):
        t=(P[min(i+1,n-1)]-P[max(i-1,0)]).normalized(); s=V(side); s=(s-t*s.dot(t)).normalized(); 
        if tw: s=Quaternion_(t,tw*i/(n-1))@s
        if i: d+=(P[i]-P[i-1]).length
        for k in range(5): u=k/4-.5; vs.append(P[i]+s*u*w); uv.append((u*w,d))
    for i in range(n-1):
        for k in range(4): a=i*5+k; fs.append((a,a+1,a+6,a+5))
    o=obj(vs,fs,m,uv=uv); mod(o,'SOLIDIFY',thickness=th,offset=0); mod(o,'SUBSURF',levels=1,render_levels=2); return o
def Quaternion_(ax,a): return Q(ax,a)
def lathe(prof,m,seg=64):
    vs=[(r*cos(a),r*sin(a),z) for r,z in prof for a in np.arange(seg)/seg*2*pi]; fs=[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(len(prof)-1) for j in range(seg)]; return obj(vs,fs,m)
def text(s,size,m,font=KAI,ext=.01,loc=(0,0,0),rot=(0,0,0),bev=.0):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.font=bpy.data.fonts.load(font); c.size=size; c.extrude=ext; c.bevel_depth=bev; c.align_x='CENTER'; c.align_y='CENTER'; o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); c.materials.append(m); o.location=loc; o.rotation_euler=rot; return o
def group(f,loc=(0,0,0),rot=(0,0,0),sc=1):
    b=set(bpy.data.objects); f(); e=bpy.data.objects.new('g',None); bpy.context.collection.objects.link(e)
    for o in set(bpy.data.objects)-b-{e}:
        if o.parent is None: o.parent=e
    e.location=loc; e.rotation_euler=rot; e.scale=(sc,)*3; return e
def light(kind,loc,e,col,size=1.6):
    l=bpy.data.lights.new('l',kind); l.energy=e; l.color=col; 
    if kind=='AREA': l.size=size
    o=bpy.data.objects.new('l',l); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(V((0,0,0))-V(loc)).to_track_quat('-Z','Y').to_euler(); return o
def shoot(name,dr=(0.25,-1,.62),fill=.90,res=RES,exp=0,asp=1.):
    s=bpy.context.scene; dg=bpy.context.evaluated_depsgraph_get(); pts=[]
    for i in dg.object_instances:
        o=i.object
        if o.type in('MESH','CURVE','FONT'):
            me=o.to_mesh(); 
            if me and len(me.vertices): c=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',c); c=c.reshape(-1,3); Mx=np.array(i.matrix_world); pts.append(c@Mx[:3,:3].T+Mx[:3,3])
            o.to_mesh_clear()
    A=np.concatenate(pts); ce=(A.min(0)+A.max(0))/2; d=V(dr).normalized(); cam=bpy.data.cameras.new('c'); cam.lens=85; co=bpy.data.objects.new('c',cam); bpy.context.collection.objects.link(co); s.camera=co; q=d.to_track_quat('Z','Y'); Rm=np.array(q.to_matrix()); rad=np.linalg.norm(A-ce,axis=1).max(); dist=rad*5.2; f=2*math.tan(cam.angle/2)
    L=(A-ce)@Rm; zz=dist-L[:,2]; x=L[:,0]/zz; y=L[:,1]/zz; cx,cy=(x.max()+x.min())/2,(y.max()+y.min())/2; sp=max((x.max()-x.min())/asp,(y.max()-y.min())) if asp>=1 else max(x.max()-x.min(),(y.max()-y.min()));
    co.location=V(ce)+q@V((0,0,dist)); co.rotation_euler=q.to_euler(); 
    if asp>=1: cam.sensor_fit='HORIZONTAL'; cam.angle=2*math.atan(sp*asp/fill/2)
    else: cam.angle=2*math.atan(sp/fill/2)
    w=sp/fill*(asp if asp>=1 else 1); cam.shift_x=cx/w; cam.shift_y=cy/w; k=rad
    r=q@V((1,0,0)); u=q@V((0,1,0)); lg=lambda a,b,c:V(ce)+(r*a+u*b+d*c)*k
    for loc,e,col,sz in((lg(-2.2,2.6,2.4),260,(1,.90,.76),1.5),(lg(2.8,.4,1.8),70,(.72,.82,1),2.4),(lg(1.8,2.2,-2.6),260,(.80,.90,1),1.2),(lg(-2.6,-.4,-1.6),80,(1,.74,.46),1.2)):
        o=light('AREA',(0,0,0),e*k*k,col,sz*k); o.location=loc; o.rotation_euler=(V(ce)-loc).to_track_quat('-Z','Y').to_euler()
    s.view_settings.exposure=exp-.95; s.render.resolution_x=int(res*asp) if asp>=1 else res; s.render.resolution_y=res; s.render.filepath=f'/home/claude/wx/ic/{name}.png'; bpy.ops.render.render(write_still=True); print('畫好',name)
# ================= 每一樣 =================
def bun():
    m=mat((.86,.74,.55),.66,sss=.30,bump=(22,.30),var=.10,sc=3,sheen=.15); rs=random.Random(3)
    for k,(x,y,z,s) in enumerate(((-.50,.05,0,1),(.50,.10,0,.97),(0,-.42,.05,1.02),(.02,-.05,.62,.98))):
        n,mm=48,24; vs=[];fs=[]
        for i in range(mm+1):
            ph=i/mm*pi
            for j in range(n): th=j/n*2*pi; r=.50*(1+.018*sin(3*th+k)+.012*sin(5*th+k*2)); zz=cos(ph); zc=.36*zz if zz>0 else .14*zz; rr=r*sin(ph)**.86; top=(.05*math.exp(-((sin(ph)*.5)/.09)**2)+.010*sin(th*7+ph*4)*math.exp(-((sin(ph)*.5)/.20)**2)) if zz>0 else 0; vs.append((x+rr*cos(th)*s,y+rr*sin(th)*s,z+(zc-top)*s))
        for i in range(mm):
            for j in range(n): fs.append((i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n))
        obj(vs,fs,m)
    shoot('bun',(.15,-1,.50))
def wine():
    g=mat((.50,.235,.075),.30,bump=(6,.10),var=.42,sc=3.2,coat=.55); pr=[(0,-1.0),(.22,-1.0),(.48,-.93),(.66,-.74),(.72,-.50),(.66,-.24),(.48,-.02),(.27,.12),(.21,.20),(.27,.31),(.385,.45),(.41,.60),(.35,.76),(.22,.88),(.125,.96),(.10,1.08),(.11,1.17),(0,1.17)]; o=lathe(pr,g); mod(o,'SUBSURF',levels=2,render_levels=2)
    lathe([(0,1.12),(.075,1.12),(.082,1.26),(.10,1.30),(.095,1.36),(0,1.37)],mat((.42,.27,.13),.8,bump=(30,.4)))
    r=mat((.50,.035,.020),.7,bump=(40,.2),var=.2); rope([(.255*cos(a),.255*sin(a),.205+.012*sin(a*2)) for a in np.linspace(0,2*pi,70)],.034,r,cyc=True); rope([(.265*cos(a),.265*sin(a),.265+.012*cos(a*2)) for a in np.linspace(0,2*pi,70)],.034,r,cyc=True)
    rope([(.05,-.27,.22),(.10,-.36,.16),(.16,-.45,.02),(.17,-.60,-.16),(.20,-.72,-.34),(.19,-.74,-.52)],.030,r,fray=1.5); rope([(.02,-.28,.22),(-.02,-.40,.18),(.02,-.52,.05),(-.02,-.66,-.10),(.03,-.73,-.26)],.030,r,fray=1.5); o=lathe([(0,-.07),(.07,-.05),(.085,0),(.07,.05),(0,.07)],r); o.location=(.04,-.30,.22)
    bpy.context.view_layer.update(); group(lambda:0); shoot('wine',(.35,-1,.34))
def herb():
    p=mat((.72,.58,.36),.85,bump=(9,.35),var=.16,sc=3); w,d,h=.86,.62,.30
    P=[(-w,-d,0),(w,-d,0),(w,d,0),(-w,d,0),(-w*.93,-d*.92,h*2),(w*.95,-d*.94,h*2.05),(w*.92,d*.93,h*2),(-w*.95,d*.94,h*1.96)]; o=obj(P,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],p,0); mod(o,'BEVEL',width=.05,segments=3); mod(o,'SUBSURF',subdivision_type='SIMPLE',levels=5,render_levels=5); t=bpy.data.textures.new('n','CLOUDS'); t.noise_scale=.5; q=mod(o,'DISPLACE',strength=.09); q.texture=t
    f=obj([(-w*.93,-d*.93,h*2.09),(.12,-d*.95,h*2.12),(.02,d*.93,h*2.12),(-w*.95,d*.94,h*2.05)],[(0,1,2,3)],p,0); mod(f,'SOLIDIFY',thickness=.018)
    r=mat((.46,.33,.16),.85,bump=(60,.4)); Z=h*2.17
    rope([(0,-d*1.03,.02),(0,-d*1.05,h),(0,-d*.98,Z-.04),(0,-d*.6,Z),(0,0,Z+.02),(0,d*.6,Z),(0,d*.98,Z-.04),(0,d*1.05,h)],.030,r); rope([(-w*1.03,0,.02),(-w*1.05,0,h),(-w*.98,0,Z-.03),(-w*.5,0,Z),(0,0,Z+.03),(w*.5,0,Z),(w*.99,0,Z-.03),(w*1.05,0,h)],.030,r)
    for s in(1,-1): rope([(0,0,Z+.05)]+[(s*(.10+.17*sin(a)*1.6),-.05-.16*(1-cos(a)),Z+.07+.10*sin(a)) for a in np.linspace(.2,2*pi-.3,26)]+[(0,-.02,Z+.07)],.027,r); rope([(0,-.02,Z+.06),(s*.14,-.18,Z+.05),(s*.26,-.36,Z+.03),(s*.30,-.50,Z+.0)],.027,r,fray=1.8)
    lb=mat((.55,.045,.025),.8,bump=(30,.15),var=.12); o=obj([(-.74,-.54,Z+.02),(-.16,-.54,Z+.02),(-.16,-.08,Z+.03),(-.74,-.08,Z+.03)],[(0,1,2,3)],lb,0); mod(o,'SOLIDIFY',thickness=.012); text('藥',.42,mat((.93,.74,.34),.5),ext=.004,loc=(-.45,-.31,Z+.042))
    shoot('herb',(-.35,-1,.92))
def ropei():
    r=mat((.52,.36,.17),.9,bump=(50,.5),var=.3,sc=10); pts=[]
    N=150
    for i in range(N): a=i/N*2*pi*2.7; R=.62+.055*sin(a*.37+1)+.03*sin(i*.21); pts.append((R*cos(a)*1.08,R*sin(a)*.86+.02*sin(a*.6),.10+.085*(i/N)*2.6+.03*sin(a*1.7)))
    a=2*pi*2.7; e=pts[-1]; pts+=[(e[0]*1.1-.03,e[1]*1.15-.10,e[2]-.10),(e[0]*1.0-.02,e[1]*1.3-.28,e[2]-.24),(e[0]*.75,e[1]*1.4-.42,e[2]-.30),(e[0]*.45,e[1]*1.4-.52,e[2]-.31)]; rope(pts,.070,r,twist=7,fray=1.6)
    rope([(.60+.12*cos(a),-.02+.05*sin(a*1.2),.20+.17*sin(a)) for a in np.linspace(0,2*pi*1.9,60)],.052,r,twist=7)
    shoot('rope',(.1,-1,1.1))
def band():
    m=mat((.055,.15,.20),.85,wave=(34,.35),bump=(18,.2),var=.25,sc=5,sheen=.5); n=60; ribbon([(.62*cos(a),.50*sin(a),.02*sin(3*a)) for a in np.linspace(-pi*.5+.10,pi*1.5-.10,n)],.30,m,side=(0,0,1),th=.03)
    k=obj([],[],m); bpy.data.objects.remove(k); s=bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=.15,location=(0,-.54,.0)); o=bpy.context.object; o.scale=(1,.75,1.02); o.data.materials.append(m); bpy.ops.object.shade_smooth(); t=bpy.data.textures.new('n','CLOUDS'); t.noise_scale=.16; mod(o,'DISPLACE',strength=.07).texture=t
    ribbon([(-.03,-.56,-.04),(-.16,-.66,-.10),(-.26,-.74,-.30),(-.34,-.72,-.56),(-.50,-.76,-.80),(-.52,-.80,-.98)],.21,m,side=(1,0,.2),th=.026,tw=.7); ribbon([(.03,-.56,-.04),(.15,-.68,-.12),(.20,-.76,-.36),(.32,-.74,-.60),(.34,-.80,-.86)],.21,m,side=(1,0,-.2),th=.026,tw=-.6)
    shoot('band',(.28,-1,.42))
def cloths(name,tint,thick,sheen=.25,ex=0):
    d=pickle.load(open('/home/claude/wx/b/boy_3.pkl','rb')); A='/home/claude/wx/web/assets/'; p=[q for q in d['parts'] if q['name']=='w_top'][0]; c=lambda P:np.c_[P[:,0],-P[:,2],P[:,1]]; import subprocess
    from PIL import Image
    for k in('boy_wb','boy_wn','boy_h'): Image.open(A+k+'.webp').convert('RGB').save(f'/tmp/{k}.png')
    m=tex_mat('/tmp/boy_wb.png','/tmp/boy_wn.png',tint=tint,bright=1.25,sheen=sheen); o=obj(c(p['P']),p['T'],m,uv=np.c_[p['uv'][:,0],1-p['uv'][:,1]]); mod(o,'WELD',merge_threshold=.0004)
    if thick: mod(o,'SOLIDIFY',thickness=thick,offset=.6)
    m2=tex_mat('/tmp/boy_h.png',None,tint=tint,bright=1.25,sheen=sheen)
    for s in d['sheets']:
        if s['name'] not in('hemF','hemB'): continue
        P=s['P']; nv,nu=P.shape[:2]; b=s['ex']['bake']; uv=np.array([[(b+.006+.988*i/(nu-1))/2,1-(.01+.98*j/(nv-1))] for j in range(nv) for i in range(nu)]); f=[(j*nu+i,j*nu+i+1,(j+1)*nu+i+1,(j+1)*nu+i) for j in range(nv-1) for i in range(nu-1)]; q=obj(c(P.reshape(-1,3)),f,m2,uv=uv); mod(q,'SOLIDIFY',thickness=.006+thick); mod(q,'SUBSURF',levels=1,render_levels=2)
    if thick:   # 棉襖的毛領口
        fur=mat((.40,.30,.21),.95,bump=(60,.8),var=.4,sc=20,sheen=.8); 
    shoot(name,(.22,-1,.16),exp=ex)
def rag(): cloths('rag',(1,.95,.86),0)
def coat(): cloths('coat',(.56,.36,.24),.012,.6,.15)
def wrapi():
    m=mat((.60,.55,.45),.92,wave=(30,.45,'Y'),bump=(16,.25),var=.12,sc=4,sheen=.3); n=230; L=[]
    for i in range(n): a=i/n*2*pi*6.5; r=.16+.052*a/(2*pi)*1.12; L.append((r*cos(a),0,r*sin(a)))
    e=L[-1]; a=2*pi*6.5; r=.16+.052*6.5*1.12
    L+=[(r*cos(a+t),0,r*sin(a+t)-.0) for t in np.linspace(.15,pi*.5,8)]; x0=L[-1]; L+=[(x0[0]-.12*k-.02*k*k,-.02*k*k*.6,x0[2]+(.0-.045*k*k*.35)) for k in range(1,4)]
    def f(): ribbon(L,.62,m,side=(0,1,0),th=.030)
    group(f,rot=(0,0,-.55)); 
    def g(): ribbon([(-.75,-.62,-.52),(-.5,-.70,-.53),(-.2,-.72,-.50),(.1,-.75,-.53),(.42,-.70,-.52),(.70,-.62,-.50),(.88,-.50,-.52)],.30,m,side=(.2,1,.1),th=.028,tw=.5)
    shoot('wrap',(.25,-1,.62))
def iron():
    le=mat((.115,.060,.032),.62,bump=(24,.30),var=.35,sc=6); st=mat((.30,.31,.33),.38,1,bump=(9,.16),var=.5,sc=5,col2=(.10,.085,.075)); br=mat((.50,.34,.13),.35,1,var=.3)
    def tube(r0,r1,z0,z1,a0,a1,th,m,n=40,k=14):
        vs=[((r0+(r1-r0)*j/k)*cos(a)*1.0,(r0+(r1-r0)*j/k)*sin(a)*.86,z0+(z1-z0)*j/k) for j in range(k+1) for a in np.linspace(a0,a1,n)]; o=obj(vs,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(k) for i in range(n-1)],m); mod(o,'SOLIDIFY',thickness=th,offset=1); mod(o,'BEVEL',width=.008,segments=2,limit_method='ANGLE'); return o
    def f():
        tube(.40,.50,-.72,.72,-pi*1.40,pi*.40,.035,le)
        for k in range(5): a=-pi*.5+(k-2)*.40; tube(.445,.545,-.60,.60,a-.165,a+.165,.040,st,8)
        for z in(-.62,-.02,.58): r=.40+.10*(z+.72)/1.44; tube(r+.080,r+.082,z-.055,z+.055,-pi*.5-1.12,-pi*.5+1.12,.018,le,30,2); [bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8,radius=.030,location=((r+.112)*cos(-pi*.5+(k-2)*.40),(r+.112)*.86*sin(-pi*.5+(k-2)*.40),z)) or bpy.context.object.data.materials.append(br) or bpy.ops.object.shade_smooth() for k in range(5)]
        for z in(-.74,.74): r=.40+.10*(z+.72)/1.44; curve([((r+.02)*cos(a),(r+.02)*.86*sin(a),z) for a in np.linspace(-pi*1.40,pi*.40,50)],.030,le)
    group(f,rot=(.10,.62,.12)); shoot('iron',(.05,-1,.30),exp=.35)
def outline(n=64):   # 右腳鞋底
    K=[(0,-1.0,.0),(.17,-.97,0),(.29,-.80,0),(.30,-.50,0),(.255,-.12,0),(.30,.28,0),(.38,.60,0),(.36,.86,0),(.20,1.04,0),(-.02,1.06,0),(-.22,.92,0),(-.31,.62,0),(-.29,.25,0),(-.24,-.12,0),(-.265,-.50,0),(-.27,-.80,0),(-.16,-.97,0)]
    P=np.array([k[:2] for k in K]); m=len(P); out=[]
    for i in range(n): t=i/n*m; a=int(t); u=t-a; p0,p1,p2,p3=(P[(a+q)%m] for q in(-1,0,1,2)); out.append(.5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u**3))
    return np.array(out)
def straw():
    m=mat((.60,.42,.17),.88,bump=(46,.55),var=.35,sc=9); O=outline(120)
    def one(s):
        def f():
            ys=np.linspace(-.94,1.0,21)
            for y in ys:
                xs=[]
                for i in range(120):
                    a,b=O[i],O[(i+1)%120]
                    if (a[1]-y)*(b[1]-y)<=0 and a[1]!=b[1]: xs.append(a[0]+(b[0]-a[0])*(y-a[1])/(b[1]-a[1]))
                if len(xs)>=2: x0,x1=min(xs)*s,max(xs)*s; rope([(x0+(x1-x0)*q,y+.012*sin(q*9+y*7),.05+.018*sin(q*pi*9+y*22)) for q in np.linspace(.02,.98,26)],.043,m,twist=8)
            rope([(p[0]*s,p[1],.055) for p in O],.055,m,twist=8,cyc=True)
            for sg in(1,-1): rope([(.0*s,.80,.06),(.03*sg,.72,.20),(.12*sg,.50,.30),(.23*sg,.18,.30),(.29*sg,-.16,.22),(.28*sg,-.42,.08)],.038,m,twist=8)
            rope([(.29,-.30,.16),(.27,-.62,.30),(.20,-.92,.36),(0,-1.03,.37),(-.20,-.92,.36),(-.27,-.62,.30),(-.29,-.30,.16)],.036,m,twist=8)
        return f
    group(one(1),(-.36,.0,0),(0,0,.12)); group(one(-1),(.42,-.10,.0),(0,0,-.10)); shoot('straw',(.42,-1,1.05))
def clothi():
    up=mat((.030,.038,.070),.80,wave=(42,.22,'Y'),bump=(20,.15),var=.2,sc=5,sheen=.6); so=mat((.76,.69,.55),.9,bump=(40,.3),var=.08); inn=mat((.55,.48,.38),.9); O=outline(72); n=72
    def one(s):
        def f():
            S=np.c_[O[:,0]*s*1.05,O[:,1]*1.03]
            for k in range(4): 
                vs=[(x,y,.045*k) for x,y in S*(1-.012*(k%2))]+[(x,y,.045*k+.043) for x,y in S*(1-.012*(k%2))]; o=obj(vs,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))],so,0); mod(o,'BEVEL',width=.010,segments=2)
            vs=[];K=14
            for j in range(K+1):
                t=j/K
                for x,y in np.c_[O[:,0]*s,O[:,1]]:
                    fr=max(0,min(1,(y+.10)/.95)); # 鞋頭收得快、後跟直
                    h=.17+t*(.36 if y<.05 else .36-.10*fr); sh=1-(t**1.7)*(.10+.50*fr); yy=y-(t**1.5)*(.62*fr) ; vs.append((x*sh*(1.02+.05*sin(t*pi)),yy*(1-.02*t),h-.02*(1-t)))
            o=obj(vs,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(K) for i in range(n)],up); mod(o,'SOLIDIFY',thickness=.022,offset=-1); mod(o,'SUBSURF',levels=1,render_levels=2)
            curve([vs[K*n+i] for i in range(n)],.017,mat((.62,.56,.45),.9,bump=(60,.4)),cyc=True)
            o=obj([(x*s*.96,y*.97,.20) for x,y in O],[tuple(range(n))],inn,0)
        return f
    group(one(1),(-.40,.0,0),(0,0,.12)); group(one(-1),(.42,-.14,.0),(0,0,-.10)); shoot('cloth',(.55,-1,.82),exp=.5)
def page():
    from PIL import Image,ImageDraw,ImageFilter
    im=Image.open('/tmp/page.png').convert('RGB') if os.path.exists('/tmp/page.png') else None; n,mv=26,36; vs=[];uv=[]
    for j in range(mv):
        for i in range(n): u,v=i/(n-1),j/(mv-1); x=(u-.5)*1.42; y=(v-.5)*2.0; vs.append((x,y,.10*math.exp(-((u+v*.6-.55)/.10)**2)+.16*max(0,u-.72)**1.5*4*(1-v)+.10*max(0,.25-v)*4*u+.02*sin(u*9+v*5))); uv.append((u,v))
    f=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(mv-1) for i in range(n-1)]; m=bpy.data.materials.new('p'); m.use_nodes=True; nn=m.node_tree.nodes; l=m.node_tree.links; b=nn['Principled BSDF']; b.inputs['Roughness'].default_value=.9; t=nn.new('ShaderNodeTexImage'); t.image=bpy.data.images.load('/tmp/page.png'); l.new(t.outputs['Color'],b.inputs['Base Color']); l.new(t.outputs['Alpha'],b.inputs['Alpha']); o=obj(vs,f,m,uv=uv); mod(o,'SUBSURF',levels=1,render_levels=2)
    group(lambda:None); o.rotation_euler=(0,0,.22); shoot('page',(.10,-1,1.35),exp=.1)
def nut():
    m=mat((.62,.40,.17),.78,bump=(30,.35),var=.28,sc=7)
    def one(k,ln=1.):
        def f():
            n,mm=72,72; vs=[]
            for i in range(mm+1):
                t=i/mm; z=(t-.5)*1.9*ln; r=.40*math.sqrt(max(0,1-((t-.27)/.2705)**2)) if t<.27 else .37*math.sqrt(max(0,1-((t-.74)/.2605)**2)) if t>.74 else None
                if r is None: u=(t-.27)/.47; r=.40+(.37-.40)*u-.120*sin(u*pi)**1.6
                for j in range(n):
                    a=j/n*2*pi; g=abs(sin(a*5)); h=.040*(g**.30)-.03; b_=.022*abs(sin(t*pi*9+(.5 if int(a*5/pi)%2 else 0)*pi)); rr=max(0,r+(h+b_)*min(1,r*4)); vs.append((rr*cos(a)+.10*sin(t*pi*1.0+.4)*1.0,rr*sin(a),z))
            obj(vs,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(mm) for j in range(n)],m)
        return f
    group(one(0),(-.10,.12,.10),(pi/2,.15,.95)); group(one(1,.92),(.18,-.42,.02),(pi/2,-.10,1.95),.94); shoot('nut',(.12,-1,.90))
def charm():
    rd=mat((.42,.022,.018),.62,wave=(38,.25),bump=(14,.12),var=.22,sc=6,sheen=.6); gd=mat((.78,.52,.17),.34,1,bump=(30,.12),var=.2); w,h=.56,.78; P=[(-w,0,-h),(w,0,-h),(w*1.0,0,h*.62),(w*.70,0,h),(-w*.70,0,h),(-w*1.0,0,h*.62)]; o=obj([(x,-.02,z) for x,_,z in P]+[(x,.02,z) for x,_,z in P],[(0,1,2,3,4,5),(11,10,9,8,7,6)]+[(i,i+6,(i+1)%6+6,(i+1)%6) for i in range(6)],rd,0); mod(o,'SUBSURF',subdivision_type='SIMPLE',levels=5,render_levels=5)
    me=o.data
    b_=mod(o,'CAST',cast_type='SPHERE',factor=0.0)
    def pil(): 
        n=40; vs=[];fs=[]
        for s in(1,-1):
            for j in range(n):
                for i in range(n): u,v=i/(n-1)*2-1,j/(n-1)*2-1; z=v*h; ww=w*(1 if z<h*.62 else 1-.30*(z-h*.62)/(h*.38)); e=(1-abs(u)**3.2)*(1-abs(v)**4.5); vs.append((u*ww,-s*(.012+.12*e**.6),z))
            b0=0 if s>0 else n*n; fs+=[(b0+j*n+i,b0+j*n+i+1,b0+(j+1)*n+i+1,b0+(j+1)*n+i)[::s] for j in range(n-1) for i in range(n-1)]
        obj(vs,fs,rd)
    bpy.data.objects.remove(o); pil(); text('平',.44,gd,ext=.012,loc=(0,-.135,.22),rot=(pi/2,0,0),bev=.006); text('安',.44,gd,ext=.012,loc=(0,-.135,-.26),rot=(pi/2,0,0),bev=.006)
    fr=[(-w*.80,-.095,-h*.84),(w*.80,-.095,-h*.84),(w*.80,-.095,h*.56),(w*.56,-.080,h*.84),(-w*.56,-.080,h*.84),(-w*.80,-.095,h*.56)]; curve(fr,.016,gd,cyc=True)
    c=mat((.80,.60,.24),.6,bump=(60,.3),var=.15); rope([(.14*sin(a)*1.0,-.02,h+.17-.17*cos(a)) for a in np.linspace(0,2*pi,40)],.026,c); rope([(-w*.62,-.10,h*.78),(-.2,-.115,h*.74),(0,-.12,h*.78),(.2,-.115,h*.74),(w*.62,-.10,h*.78)],.026,c); 
    for x in(-.0,): lathe([(0,.10),(.055,.09),(.065,.03),(.05,-.02),(0,-.03)],gd).location=(x,-.02,-h-.06); [curve([(x+.03*cos(a)*r,-.02+.03*sin(a)*r,-h-.10),(x+.05*cos(a)*r,-.02+.05*sin(a)*r,-h-.30),(x+.062*cos(a)*r,-.02+.06*sin(a)*r,-h-.52-.02*rnd.random())],.010,rd,res=1) for r in(.3,1) for a in np.linspace(0,2*pi,13)[:-1]]
    shoot('charm',(.38,-1,.22))
def coin(m,mk):
    N=64; R=.46; q=.125; ri=.375; rq=.175; vs=[];fs=[]
    ang=[i/N*2*pi for i in range(N)]; sq=lambda a,s:(lambda c,d:(c/max(abs(c),abs(d))*s,d/max(abs(c),abs(d))*s))(cos(a),sin(a)); L=[(lambda a:(R*cos(a),R*sin(a)),.045),(lambda a:(ri*cos(a),ri*sin(a)),.045),(lambda a:(ri*.985*cos(a),ri*.985*sin(a)),.026),(lambda a:sq(a,rq),.026),(lambda a:sq(a,rq*.97),.045),(lambda a:sq(a,q),.045)]
    for s in(1,-1):
        for fn,z in L: vs+=[(*fn(a),z*s) for a in ang]
    K=len(L); 
    for k in range(K-1): fs+=[(k*N+i,(k)*N+(i+1)%N,(k+1)*N+(i+1)%N,(k+1)*N+i) for i in range(N)]; fs+=[((K+k+1)*N+i,(K+k+1)*N+(i+1)%N,(K+k)*N+(i+1)%N,(K+k)*N+i) for i in range(N)]
    fs+=[(i,K*N+i,K*N+(i+1)%N,(i+1)%N) for i in range(N)]+[((K-1)*N+(i+1)%N,(2*K-1)*N+(i+1)%N,(2*K-1)*N+i,(K-1)*N+i) for i in range(N)]; o=obj(vs,fs,m,0); mod(o,'BEVEL',width=.006,segments=2,limit_method='ANGLE')
    for ch,(x,y) in zip('太平通寶',((0,.272),(0,-.272),(.272,0),(-.272,0))): text(ch,.185,m,ext=.012,loc=(x,y,.026),bev=.002)
def money():
    m=mat((.42,.245,.085),.40,1,bump=(12,.20),var=.55,sc=5,col2=(.10,.085,.045)); r=mat((.45,.03,.02),.8,bump=(50,.3),var=.2); f=lambda:coin(m,0)
    for i in range(7): group(f,(-.10+.02*sin(i*2.1),.30-.02*i+.02*cos(i*1.7),.05+.093*i),(.04*sin(i),.05*cos(i*1.3),i*.9+.3))
    group(f,(.52,-.36,.32),(1.02,.10,.42)); group(f,(-.62,-.48,.20),(.42,-.30,-.35)); group(f,(.02,-.86,.05),(.03,.02,.15))
    rope([(-.10,.18,.62),(-.10,.17,.86),(.02,.05,.98),(.20,-.10,.92),(.36,-.22,.70),(.50,-.34,.36),(.56,-.44,.20),(.72,-.56,.05),(.95,-.62,.04),(1.05,-.80,.04)],.030,r,fray=1.6); rope([(-.10,.18,.62),(-.12,.20,.88),(-.30,.10,.92),(-.52,-.10,.74),(-.62,-.44,.26),(-.70,-.70,.05),(-.92,-.78,.04)],.030,r,fray=1.6); shoot('money',(.18,-1,.98),exp=.35)
def mirror():
    br=mat((.50,.33,.13),.26,1,bump=(9,.10),var=.30,sc=5,col2=(.16,.13,.06)); gr=mat((.20,.27,.20),.7,.4,bump=(24,.3),var=.4); rd=mat((.42,.022,.018),.62,wave=(38,.25),var=.22,sc=6,sheen=.6)
    lathe([(0,.10),(.10,.10),(.13,.075),(.17,.055),(.30,.050),(.33,.078),(.36,.078),(.39,.050),(.56,.050),(.60,.085),(.66,.095),(.70,.085),(.72,.05),(.72,-.02),(.68,-.045),(0,-.045)],br,96)
    for k in range(8):
        a=k*pi/4; o=lathe([(0,.055),(.035,.048),(.05,.02),(.05,0)],br,20); o.location=(.24*cos(a),.24*sin(a),.045)
    for k in range(36):
        a=k*pi/18; o=lathe([(0,.030),(.016,.022),(.02,0)],br,10); o.location=(.475*cos(a),.475*sin(a),.048)
    for k in range(3): o=lathe([(0,.008),(.12-.02*k,.006),(.14-.02*k,0)],gr,24); a=2.1*k+.6; o.location=(.62*cos(a)*.9,.62*sin(a)*.9,.074)
    rope([(-.03,.0,.14),(-.12,.30,.22),(-.10,.62,.16),(.06,.82,.06),(.22,.78,.02),(.40,.86,.02)],.026,rd); rope([(.03,.0,.14),(.10,.34,.20),(.02,.66,.20),(-.12,.84,.08),(-.32,.82,.02),(-.44,.92,.02)],.026,rd)
    shoot('mirror',(.12,-1,1.35))
def ricei():
    m=mat((.40,.30,.175),.95,0,bump=(40,.35),var=.35,sc=8,wave=(60,.5)); st=mat((.55,.42,.20),.8,bump=(60,.3),var=.2); rd=mat((.42,.022,.018),.62,wave=(38,.25),var=.22,sc=6,sheen=.6)
    N,Mx=72,60; vs=[];fs=[]
    for j in range(Mx+1):
        t=j/Mx; z=t*1.55; r=.60*(1-abs(2*min(t,.80)/.80-1)**3.0)**.42 if t<.78 else None
        if t<.10: r=.60*(t/.10)**.45*.98
        elif t<.70: r=.60*(1+.05*sin(t*7))
        elif t<.84: k=(t-.70)/.14; r=.60*(1-k)**.8*.80+.12
        else: k=(t-.84)/.16; r=.12+.20*k**.7
        for i in range(N):
            a=i/N*2*pi; w=1+.022*sin(a*6+t*7)+.015*sin(a*13-t*9)+(.16*sin(a*9)*min(1,max(0,(t-.62)/.15)) if t>.62 else 0); vs.append((cos(a)*r*w,sin(a)*r*w*.86,z*.93-.70))
    for j in range(Mx):
        for i in range(N): fs.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
    fs.append(tuple(range(N))[::-1]); obj(vs,fs,m)
    for k in range(3): rope([(.145*cos(a)*1.0,.145*sin(a)*.9,.505+.028*k) for a in np.linspace(0,2*pi,36)],.020,st)
    text('米',.62,mat((.12,.05,.03),.9),font=BOKU,ext=.004,loc=(0,-.535,-.16),rot=(pi/2,0,0)); shoot('rice',(.30,-1,.28))
def sprigi():
    g=mat((.085,.19,.045),.55,bump=(20,.2),var=.4,sc=6,col2=(.05,.10,.02)); r=mat((.62,.035,.03),.5,var=.3,sc=20); d=mat((.12,.075,.04),.95,bump=(20,.5),var=.4)
    def leaf(L,W,a,t):
        n=16; vs=[];fs=[]
        for i in range(n+1):
            u=i/n; w=W*sin(pi*u**.75)*(1+.25*sin(u*30)); y=u*L; z=.35*L*u*u
            for s in(-1,0,1): p=V((s*w,y*sin(t)+z*0-.0,y*cos(t)-.30*L*u*u*sin(t)+abs(s)*w*.35)); p.rotate(Matrix.Rotation(a,3,'Z')); vs.append(tuple(p))
        for i in range(n):
            for j in(0,1): q=i*3+j; fs.append((q,q+1,q+4,q+3))
        o=obj(vs,fs,g); mod(o,'SOLIDIFY',thickness=.012)
    for i in range(15): leaf(.72+.25*rnd.random(),.085,i*2.4,.35+(i%4)*.25)
    for i in range(5):
        a=i*1.3+.4; h=.95+.25*rnd.random(); x,y=.26*cos(a),.26*sin(a); curve([(0,0,0),(x*.3,y*.3,h*.5),(x,y,h)],.012,g)
        for k in range(7): q=k/7*2*pi; o=lathe([(0,.045),(.03,.036),(.042,.0),(.03,-.03),(0,-.036)],r,14); o.location=(x+(.058*cos(q) if k else 0),y+(.058*sin(q) if k else 0),h+(0 if k else .035))
    for i in range(7): a=i*.9; curve([(0,0,0),(.08*cos(a),.08*sin(a),-.12),(.16*cos(a),.14*sin(a),-.30-.06*rnd.random())],.012,d,radii=[1,.7,.2])
    shoot('sprig',(.25,-1,.40))
ALL_NEW=dict(mirror=mirror,rice=ricei,sprig=sprigi)
ALL=dict(**ALL_NEW,bun=bun,wine=wine,herb=herb,rope=ropei,band=band,rag=rag,coat=coat,wrap=wrapi,iron=iron,straw=straw,cloth=clothi,page=page,nut=nut,charm=charm,money=money)
if __name__=='__main__':
    for k,f in ALL.items():
        if ONLY and k not in ONLY: continue
        try: reset(); f()
        except Exception as e:
            import traceback; traceback.print_exc(); print('壞了',k,e)
