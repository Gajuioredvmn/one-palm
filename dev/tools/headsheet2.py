import bpy,numpy as np,json,sys,math
from mathutils import Vector as V
names=sys.argv[1].split(','); out=sys.argv[2]; S=int(sys.argv[3]); SP=int(sys.argv[4]); angs=[float(a) for a in sys.argv[5].split(',')]
def rd(n,k,t,c): return np.fromfile(f'heads2/{n}/{k}.bin',t).reshape(-1,c)
def head(n):
    m=json.load(open(f'heads2/{n}/meta.json')); P=rd(n,'pos',np.int16,4)[:,:3]/14000; uv=rd(n,'uv',np.uint16,2)/65535; J=rd(n,'jnt',np.uint8,4); W=rd(n,'wgt',np.uint8,4); I=rd(n,'i0',np.uint32,3)
    hw=(W*(J==5)).sum(1); T=I[(hw[I]>200).all(1)]; use=np.unique(T); mp=np.full(len(P),-1); mp[use]=np.arange(len(use)); T=mp[T]; X=P[use]; U=uv[use]
    me=bpy.data.meshes.new(n); me.from_pydata([(p[0],-p[2],p[1]) for p in X],[],T.tolist()); L=np.array([l.vertex_index for l in me.loops]); u=me.uv_layers.new(name='UV'); u.data.foreach_set('uv',np.c_[U[L][:,0],1-U[L][:,1]].astype('f4').ravel()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.validate()
    o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=1e-5); bpy.ops.object.mode_set(mode='OBJECT'); o.select_set(False)
    mt=bpy.data.materials.new(n); mt.use_nodes=True; nt=mt.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'/home/claude/wx/heads2/{n}/b.webp'); nt.links.new(t.outputs[0],b.inputs['Base Color']); tn=nt.nodes.new('ShaderNodeTexImage'); tn.image=bpy.data.images.load(f'/home/claude/wx/heads2/{n}/n.webp'); tn.image.colorspace_settings.name='Non-Color'; nm=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(tn.outputs[0],nm.inputs['Color']); nt.links.new(nm.outputs[0],b.inputs['Normal']); b.inputs['Roughness'].default_value=.55; b.inputs['Subsurface Weight'].default_value=.15; b.inputs['Subsurface Radius'].default_value=(.01,.004,.002); b.inputs['Subsurface Scale'].default_value=1
    me.materials.append(mt); return o,m,len(T),X
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=SP; sc.cycles.use_denoising=True; sc.render.resolution_x=sc.render.resolution_y=S; sc.view_settings.view_transform='AgX'; sc.render.image_settings.file_format='JPEG'
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.32,.36,.42,1); w.node_tree.nodes['Background'].inputs[1].default_value=.7
for loc,e,s,c in (((-1.2,-1.6,1.0),55,.8,(1,.93,.85)),((1.4,1.3,.9),60,.5,(1,.85,.65)),((1.5,-1.2,.2),12,1,(.8,.9,1))):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=s; l.color=c; o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(V((0,0,0))-V(loc)).to_track_quat('-Z','Y').to_euler()
cam=bpy.data.cameras.new('c'); cam.lens=85; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
for n in names:
    o,m,nt,X=head(n); top=X[:,1].max(); cz=X[X[:,1]>top-.15][:,2].mean(); o.location=(0,cz,-(top-.115)); print(n,nt,'頭三角形',X.min(0).round(3),X.max(0).round(3))
    for a in angs:
        r=math.radians(a); co.location=(math.sin(r)*1.0,-math.cos(r)*1.0,.02); co.rotation_euler=(V((0,0,-.01))-co.location).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=f'{out}_{n}_{int(a)}.jpg'; bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(o)
