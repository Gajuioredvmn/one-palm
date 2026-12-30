import bpy,numpy as np,json,sys,math
from mathutils import Vector as V
names=sys.argv[1].split(','); out=sys.argv[2]; S=int(sys.argv[3]); mode=sys.argv[4]; D=sys.argv[5] if len(sys.argv)>5 else 'heads2'
from PIL import Image
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.use_denoising=True; sc.render.resolution_x=int(S*(.62 if mode=='body' else 1)); sc.render.resolution_y=S; sc.view_settings.view_transform='AgX'; sc.render.image_settings.file_format='JPEG'
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.45,.48,.52,1); w.node_tree.nodes['Background'].inputs[1].default_value=.9
for loc,e,s in (((-1.6,-2.4,2.6),110,1.2),((1.8,1.6,2.2),70,1)):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=s; o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(V((0,0,1.2))-V(loc)).to_track_quat('-Z','Y').to_euler()
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co; ims=[]
for n in names:
    rd=lambda k,t,c:np.fromfile(f'{D}/{n}/{k}.bin',t).reshape(-1,c); m=json.load(open(f'{D}/{n}/meta.json')); P=rd('pos',np.int16,4)[:,:3]/14000; uv=rd('uv',np.uint16,2)/65535; I=rd('i0',np.uint32,3)
    me=bpy.data.meshes.new(n); me.from_pydata([(p[0],-p[2],p[1]) for p in P],[],I.tolist()); L=np.array([l.vertex_index for l in me.loops]); u=me.uv_layers.new(name='UV'); u.data.foreach_set('uv',np.c_[uv[L][:,0],1-uv[L][:,1]].astype('f4').ravel()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); mt=bpy.data.materials.new(n); mt.use_nodes=True; nt=mt.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'/home/claude/wx/{D}/{n}/b.webp'); nt.links.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.6; me.materials.append(mt)
    top=P[:,1].max(); hz=P[P[:,1]>top-.12][:,2].mean(); print(n,'高',round(float(top),3))
    for a in ((0,) if mode in('body','face') else (0,55)):
        r=math.radians(a); d=2.9 if mode=='body' else 1.05; c=V((0,-hz,top*.5 if mode=='body' else top-.13)); cam.lens=50 if mode=='body' else 100; co.location=c+V((math.sin(r)*d,-math.cos(r)*d,.05)); co.rotation_euler=(c-co.location).to_track_quat('-Z','Y').to_euler(); f=f'/tmp/pk_{n}_{a}.jpg'; sc.render.filepath=f; bpy.ops.render.render(write_still=True); ims.append(np.array(Image.open(f)))
    bpy.data.objects.remove(o)
k=int(sys.argv[6]) if len(sys.argv)>6 else 6; H=[np.hstack(ims[i:i+k]+[ims[0]*0]*(k-len(ims[i:i+k]))) for i in range(0,len(ims),k)]; Image.fromarray(np.vstack(H)).save(out)
