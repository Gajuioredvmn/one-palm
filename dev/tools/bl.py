import bpy,numpy as np,math
from mathutils import Vector as V, Matrix as M
def reset(eng='CYCLES',sp=24,rx=600,ry=900):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine=eng; sc.cycles.samples=sp; sc.cycles.use_denoising=True; sc.render.resolution_x=rx; sc.render.resolution_y=ry; sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=92; return sc
def b2(p): p=np.asarray(p,float).reshape(-1,3); return np.c_[p[:,0],-p[:,2],p[:,1]]      # y 向上 → Blender z 向上
def g2(p): p=np.asarray(p,float).reshape(-1,3); return np.c_[p[:,0],p[:,2],-p[:,1]]
def mesh(n,P,F,uv=None,mat=None,smooth=True):
    me=bpy.data.meshes.new(n); me.from_pydata(b2(P).tolist(),[],[list(map(int,f)) for f in F]); 
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if uv is not None: L=np.zeros(len(me.loops),int); me.loops.foreach_get('vertex_index',L); me.uv_layers.new(name='UV').data.foreach_set('uv',np.asarray(uv)[L].astype('f4').ravel())
    o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); 
    if mat: me.materials.append(mat)
    return o
def mat(n,c,r=.7,**k):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r
    for a,v in k.items(): b.inputs[a].default_value=v
    return m
def light(loc,to,e,s,c=(1,1,1)):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=s; l.color=c; o=bpy.data.objects.new('l',l); bpy.context.scene.collection.objects.link(o); o.location=V(b2(loc)[0]); o.rotation_euler=(V(b2(to)[0])-o.location).to_track_quat('-Z','Y').to_euler(); return o
def world(c=(.35,.38,.42),s=.8):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(*c,1); w.node_tree.nodes['Background'].inputs[1].default_value=s
def cam(loc,to,lens=60):
    sc=bpy.context.scene; c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); o.location=V(b2(loc)[0]); o.rotation_euler=(V(b2(to)[0])-o.location).to_track_quat('-Z','Y').to_euler(); sc.camera=o; return o
def shot(path): bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True)
def studio(): world(); light((-2.5,2.6,2.5),(0,1.1,0),160,1.5,(1,.95,.88)); light((2.5,2.4,-2.5),(0,1.2,0),260,1,(1,.88,.7)); light((2.5,1.2,2),(0,1,0),30,2,(.8,.9,1))
def views(path,L,at=(0,.93,0),d=4.2,lens=60,h=None):
    for i,a in enumerate(L):
        r=math.radians(a); cam((at[0]+math.sin(r)*d,(h if h is not None else at[1]+.1),at[2]+math.cos(r)*d),at,lens); shot(f'{path}_{i}.jpg')
    from PIL import Image
    I=[Image.open(f'{path}_{i}.jpg') for i in range(len(L))]; s=Image.new('RGB',(sum(i.width for i in I),I[0].height)); x=0
    for i in I: s.paste(i,(x,0)); x+=i.width
    s.save(f'{path}.jpg',quality=92)
