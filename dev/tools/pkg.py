"""看 Meshy 模型：python3 pkg.py 名稱,名稱 out 角度,角度 [頭]"""
import bpy,sys,math,numpy as np; from mathutils import Vector as V; from PIL import Image
names=sys.argv[1].split(','); out=sys.argv[2]; angs=[float(a) for a in sys.argv[3].split(',')]; hd=len(sys.argv)>4; S=int(__import__('os').environ.get('SZ','640')); ims=[]
for n in names:
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=14; sc.cycles.use_denoising=True; sc.render.resolution_x=S if hd else int(S*.70); sc.render.resolution_y=S; sc.view_settings.view_transform='AgX'; sc.render.image_settings.file_format='JPEG'
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.45,.48,.52,1); w.node_tree.nodes['Background'].inputs[1].default_value=.8
    for loc,e,s in (((-1.6,-2.4,2.6),130,1.0),((1.8,1.6,2.2),80,1)):
        l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=s; o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(V((0,0,1.2))-V(loc)).to_track_quat('-Z','Y').to_euler()
    bpy.ops.import_scene.gltf(filepath=f'mc/{n}_rig.glb'); ms=[o for o in sc.objects if o.type=='MESH' and len(o.data.vertices)>5000]; dg=bpy.context.evaluated_depsgraph_get(); P=np.concatenate([np.array([o.matrix_world@v.co for v in o.evaluated_get(dg).data.vertices]) for o in ms]); lo,hi=P.min(0),P.max(0); h=hi[2]-lo[2]; print(n,'高',round(float(h),3),'寬',(hi-lo).round(2))
    for o in sc.objects:
        if o.type=='MESH' and o not in ms: o.hide_render=True
    cam=bpy.data.cameras.new('c'); cam.type='ORTHO' if len(sys.argv)<5 else 'PERSP'; cam.ortho_scale=h*1.06; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
    for a in angs:
        r=math.radians(a); c=V((0,0,lo[2]+h*(.88 if hd else .5))); d=h*(1.0 if hd else 1.75); cam.lens=85 if hd else 50; co.location=c+V((math.sin(r)*d,-math.cos(r)*d,.03)); co.rotation_euler=(c-co.location).to_track_quat('-Z','Y').to_euler(); f=f'/tmp/pg_{n}_{int(a)}.jpg'; sc.render.filepath=f; bpy.ops.render.render(write_still=True); im_=Image.open(f); d_=__import__('PIL.ImageDraw',fromlist=['x']).Draw(im_); [ (d_.line([(0,S/2-(q/20-h/2)/(h*1.06)*S),(14 if q%2 else 30,S/2-(q/20-h/2)/(h*1.06)*S)],fill=(255,0,0)), d_.text((32,S/2-(q/20-h/2)/(h*1.06)*S-6),'%.2f'%(q/20),fill=(255,0,0)) if q%2==0 else 0) for q in range(0,36)] if not hd else 0; ims.append(im_)
k=min(len(ims),int(__import__('os').environ.get('COL','12'))); W,H=ims[0].size; s=Image.new('RGB',(W*k,H*((len(ims)+k-1)//k)))
for i,x in enumerate(ims): s.paste(x,((i%k)*W,(i//k)*H))
s.save(out,quality=90)
