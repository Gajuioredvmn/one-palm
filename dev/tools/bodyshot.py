import bpy,numpy as np,json,math,sys
from mathutils import Vector as V
n=sys.argv[1]
rd=lambda k,t,c:np.fromfile(f'heads/{n}/{k}.bin',t).reshape(-1,c)
P=rd('pos',np.int16,4)[:,:3]/14000; uv=rd('uv',np.uint16,2)/65535; I=rd('i0',np.uint32,3)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.use_denoising=True; sc.render.resolution_x=500; sc.render.resolution_y=900
me=bpy.data.meshes.new(n); me.from_pydata([(p[0],-p[2],p[1]) for p in P],[],I.tolist()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); L=np.zeros(len(me.loops),int); me.loops.foreach_get('vertex_index',L); me.uv_layers.new(name='UV').data.foreach_set('uv',np.c_[uv[L][:,0],1-uv[L][:,1]].astype('f4').ravel())
o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); mt=bpy.data.materials.new(n); mt.use_nodes=True; nt=mt.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'/home/claude/wx/heads/{n}/b.webp'); nt.links.new(t.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']); me.materials.append(mt)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=.8
l=bpy.data.lights.new('l','SUN'); l.energy=3; lo=bpy.data.objects.new('l',l); sc.collection.objects.link(lo); lo.rotation_euler=(.9,.2,-.5)
cam=bpy.data.cameras.new('c'); cam.lens=60; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co; sc.render.image_settings.file_format='JPEG'
for k,(a,d,z,h) in enumerate(((0,4,.95,.95),(120,4,.95,.95),(30,.9,.85,.8))):
    r=math.radians(a); cx=0 if k<2 else P[:,0].max()*.8; co.location=(cx+math.sin(r)*d,-math.cos(r)*d,z); co.rotation_euler=(V((cx,0,h))-co.location).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=f'r/body{k}.jpg'; bpy.ops.render.render(write_still=True)
