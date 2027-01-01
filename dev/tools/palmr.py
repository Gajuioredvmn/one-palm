"""掌心朝前的手：python3 palmr.py → r/pm_shade.png（白泥打光）、pm_alb.png（原色）、pm_nrm.png（法線）、pm_a"""
import bpy,sys,math,numpy as np; from mathutils import Vector,Matrix,Euler,Quaternion
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath='b/hand_hero_hi.glb'); sc=bpy.context.scene
arm=[o for o in sc.objects if o.type=='ARMATURE'][0]; me=[o for o in sc.objects if o.type=='MESH' and o.parent][0]; [bpy.data.objects.remove(o) for o in list(sc.objects) if o.type=='MESH' and o is not me and 'Ico' in o.name]
def rot(n,ax,deg):   # 繞世界軸轉
    b=arm.pose.bones[n]; M=b.matrix.copy(); p=M.translation.copy(); R=Matrix.Rotation(math.radians(deg),4,Vector(ax)); b.matrix=Matrix.Translation(p)@R@Matrix.Translation(-p)@M; bpy.context.view_layer.update()
# 指頭張開一點、伸直
for n,a in(('index_proximal',-1.5),('middle_proximal',0),('ring_proximal',2.5),('little_proximal',3.5)): rot(n,(0,1,0),a)
for f,c in(('index',(3,-10,-8)),('middle',(3,-12,-8)),('ring',(3,-12,-9)),('little',(3,-11,-9))):
    for j,d in zip(('proximal','middle','distal'),c): rot(f'{f}_{j}',(1,0,0),-d if j!='proximal' else d*0)
rot('thumb_metacarpal',(0,1,0),-7); rot('thumb_proximal',(0,1,0),-7); rot('thumb_distal',(0,1,0),-3)
mt=me.data.materials[0]; nt=mt.node_tree; imgs=[n for n in nt.nodes if n.type=='TEX_IMAGE']; print([(n.name,n.image.name,[l.to_node.name for o in n.outputs for l in o.links]) for n in imgs]); nm=[n for n in nt.nodes if n.type=='NORMAL_MAP'][0]; base=[l.from_node for l in nt.links if l.to_node.type=='BSDF_PRINCIPLED' and l.to_socket.name=='Base Color']; print('base',[b.name for b in base])
bs=[n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'][0]; out=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0]
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co; cam.type='ORTHO'; cam.ortho_scale=.262; co.location=(.018,-1,.064); co.rotation_euler=(math.pi/2,0,0)
def sun(rx,rz,e,ang): l=bpy.data.lights.new('l','SUN'); l.energy=e; l.angle=ang; o=bpy.data.objects.new('l',l); o.rotation_euler=(math.radians(rx),0,math.radians(rz)); sc.collection.objects.link(o)
sun(52,-38,2.6,.25); sun(70,55,.55,.8)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.5,.5,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55
sc.render.engine='CYCLES'; sc.cycles.samples=48; sc.cycles.use_denoising=False; sc.render.resolution_x=1200; sc.render.resolution_y=1500; sc.render.film_transparent=True; sc.view_settings.view_transform='Standard'; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
def go(f): sc.render.filepath='/home/claude/wx/r/'+f; bpy.ops.render.render(write_still=True)
bl=[l for l in nt.links if l.to_node==bs and l.to_socket.name=='Base Color']; src=bl[0].from_socket if bl else None
if bl: nt.links.remove(bl[0])
bs.inputs['Base Color'].default_value=(.75,.75,.75,1); bs.inputs['Roughness'].default_value=.8
for l in list(nt.links):
    if l.to_node==bs and l.to_socket.name=='Roughness': nt.links.remove(l)
nm.inputs['Strength'].default_value=1.6; go('pm_shade.png')
em=nt.nodes.new('ShaderNodeEmission'); nt.links.new(em.outputs[0],out.inputs[0])
if src: nt.links.new(src,em.inputs[0]); sc.cycles.samples=8; go('pm_alb.png')
