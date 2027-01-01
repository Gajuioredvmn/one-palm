"""素體對照：主角衣服底下的身體 vs 一般成年男性（MakeHuman 標準體），石膏灰、短褲，正側背；量每一段佔身高幾成。python3 nude.py out"""
import bpy,sys,math,json,os,numpy as np; import mh; from mathutils import Vector as V; from PIL import Image,ImageDraw,ImageFont
PM='macrodetails/'; UM=PM+'universal-male-young-'
src=open('wear.py').read(); i=src.index("WHO=os.environ"); j=src.index(")[WHO]"); g={'os':os}; exec(src[i:j]+")",g); C=g['CFG']['boy']
LF=[(k,w) for k,w in json.load(open('legfit.json'))['boy']]
def boy():
    b=mh.build(C['body']+LF,1.86); jp=b['jp']; IX=mh.NAMES.index; h,a=jp[IX('thighL')].copy(),jp[IX('footL')].copy(); H=1.862; d0,d1=max(0,h[0]-C['legx'][0]*H),max(0,a[0]-C['legx'][1]*H)
    def in_(P): t=np.clip((h[1]-P[:,1])/(h[1]-a[1]),0,1); d=(d0+(d1-d0)*t)*np.clip((1.12-P[:,1])/(1.12-h[1]),0,1); m=np.abs(P[:,0])<.34; P=P.copy(); P[:,0]-=np.sign(P[:,0])*d*np.clip(np.abs(P[:,0])/.07,0,1)*m; return P
    k=[i for i,n in enumerate(mh.NAMES) if n[:-1] in('thigh','thighT','shin','foot','toe')]; aw=b['W'][:,[i for i,n in enumerate(mh.NAMES) if n[0]=='f' and n[1].isdigit() or n[:4] in('hand','larm')]].sum(1)<.3
    b['V']=np.where((b['V'][:,1]<1.12)[:,None]&aw[:,None],in_(b['V']),b['V']); jp[k]=in_(jp[k]); 
    # 頭放大（遊戲裡的頭）
    hs=C['hs']; nk=jp[IX('head')]; w=np.clip((b['V'][:,1]-nk[1]+.02)/.06,0,1)[:,None]*(np.abs(b['V'][:,0])<.14)[:,None]; b['V']=b['V']+(b['V']-nk)*(hs-1)*w; return b
def avg(): return mh.build([(PM+'asian-male-young',1),(UM+'averagemuscle-averageweight',1),(PM+'proportions/male-young-averagemuscle-averageweight-idealproportions',.0)],1.75)
def body(b): F=[f for f,q in zip(b['F'],b['G']) if q=='body']; return b['V'],F
from scipy.spatial import ConvexHull
def meas(b):
    vs,F=body(b); u=np.unique(np.concatenate([list(f) for f in F])); X=vs[u]; y0=X[:,1].min(); H=X[:,1].max()-y0; J=lambda n:b['jp'][mh.NAMES.index(n)]; X=X-[0,y0,0]; o={}
    aw=b['W'][u][:,[i for i,n in enumerate(mh.NAMES) if n[:4] in('uarm','larm','hand') or n[0]=='f' and n[1].isdigit()]].sum(1); T=X[aw<.3]
    hull=lambda q:ConvexHull(q).area if len(q)>5 else 0
    def leg(y): q=X[(np.abs(X[:,1]-y)<.011)&(X[:,0]>.004)&(aw<.3)][:,[0,2]]; return hull(q)
    def tor(y): q=T[(np.abs(T[:,1]-y)<.011)]; return np.ptp(q[:,0]),np.ptp(q[:,2]),hull(q[:,[0,2]])
    hip,kn,an,sh=[J(n)[1]-y0 for n in('thighL','shinL','footL','uarmL')]
    cr=X[(np.abs(X[:,0])<.012)&(X[:,1]>.35*H)&(X[:,1]<.6*H)][:,1].min(); hd=X[(X[:,1]>.80*H)&(np.abs(X[:,0])<.12)]; front=hd[(np.abs(hd[:,0])<.012)]; chin=None
    ys=np.arange(.83,.93,.002)*H; zf=[front[np.abs(front[:,1]-y)<.004][:,2].max() if (np.abs(front[:,1]-y)<.004).any() else -9 for y in ys]; dz=np.diff(zf); chin=ys[int(np.argmax(dz))]
    o['身高']=H*100; o['幾頭身']=H/(H-chin); o['肩寬(含三角肌)']=np.ptp(X[(np.abs(X[:,1]-(sh-.03))<.02)][:,0])/H; o['胸寬']=max(tor(y)[0] for y in np.arange(sh-.14,sh-.07,.02))/H; ws=[tor(y) for y in np.arange(hip+.12,sh-.15,.015)]; o['腰圍']=min(w[2] for w in ws)/H; o['臀寬']=max(tor(y)[0] for y in np.arange(cr,hip+.06,.015))/H; o['胯下高']=cr/H; o['膝高']=kn/H
    o['大腿圍']=leg(cr-.03)/H; o['膝圍']=leg(kn)/H; o['小腿圍']=max(leg(y) for y in np.arange(an+.4*(kn-an),an+.85*(kn-an),.015))/H; o['腳踝圍']=min([q for q in[leg(y) for y in np.arange(an+.035,an+.4*(kn-an),.012)] if q>.05] or [0])/H; ft=X[(X[:,1]<.05)&(X[:,0]>0)]; o['腳長']=np.ptp(ft[:,2])/H
    o['手臂長(肩到腕)']=(np.linalg.norm(J('larmL')-J('uarmL'))+np.linalg.norm(J('handL')-J('larmL')))/H; return o
def new():
    b=mh.build([tuple(x) for x in json.load(open('bodyfit.json'))],1.80); return b
A,B_,N_=boy(),avg(),new(); ma,mb,mc=meas(A),meas(B_),meas(N_)
for k in ma: print(f'{k:10s} 主角 {ma[k]:.3f}  標準體 {mb[k]:.3f}  新 {mc[k]:.3f}  舊差 {(ma[k]/max(mb[k],1e-6)-1)*100:+.0f}% 新差 {(mc[k]/max(mb[k],1e-6)-1)*100:+.0f}%')
json.dump([ma,mb,mc],open('r/nude.json','w'))
def shot(b,ang,S=900):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=20; sc.cycles.use_denoising=True; sc.render.resolution_x=int(S*.62); sc.render.resolution_y=S; sc.view_settings.view_transform='AgX'; sc.render.image_settings.file_format='JPEG'
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.42,.45,.5,1); w.node_tree.nodes['Background'].inputs[1].default_value=.22
    P,F=body(b); y0=P[np.unique(np.concatenate([list(f) for f in F]))][:,1].min(); H=P[np.unique(np.concatenate([list(f) for f in F]))][:,1].max()-y0; k=1.75/H; Q=(P-[0,y0,0])*k; me=bpy.data.meshes.new('m'); me.from_pydata([(p[0],-p[2],p[1]) for p in Q],[],[list(f) for f in F]); [setattr(q,'use_smooth',True) for q in me.polygons]; o=bpy.data.objects.new('m',me); sc.collection.objects.link(o); s=o.modifiers.new('s','SUBSURF'); s.levels=1; s.render_levels=1
    def mat(c): m=bpy.data.materials.new('x'); m.use_nodes=True; n=m.node_tree.nodes['Principled BSDF']; n.inputs['Base Color'].default_value=(*c,1); n.inputs['Roughness'].default_value=.75; return m
    me.materials.append(mat((.62,.60,.57))); me.materials.append(mat((.13,.15,.19)))
    hp=(b['jp'][mh.NAMES.index('thighL')][1]-y0)*k; W=b['W']; aw=W[:,[i for i,n in enumerate(mh.NAMES) if n[:4] in('uarm','larm','hand') or n[0]=='f' and n[1].isdigit()]].sum(1)
    nt=me.materials[0].node_tree; bs=nt.nodes['Principled BSDF']; ge=nt.nodes.new('ShaderNodeNewGeometry'); se=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(ge.outputs['Position'],se.inputs[0])
    def mth(op,a_,b_): q=nt.nodes.new('ShaderNodeMath'); q.operation=op; [nt.links.new(v,q.inputs[i]) if hasattr(v,'node') else setattr(q.inputs[i],'default_value',v) for i,v in enumerate((a_,b_)) if v is not None]; return q.outputs[0]
    z_=se.outputs['Z']; ax_=mth('ABSOLUTE',se.outputs['X'],None); f_=mth('MULTIPLY',mth('MULTIPLY',mth('GREATER_THAN',z_,hp-.17),mth('LESS_THAN',z_,hp+.085)),mth('LESS_THAN',ax_,.24)); mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; nt.links.new(f_,mx.inputs['Factor']); mx.inputs['A'].default_value=(.62,.60,.57,1); mx.inputs['B'].default_value=(.13,.15,.19,1); nt.links.new(mx.outputs['Result'],bs.inputs['Base Color'])
    for loc,e,sz in (((-2.6,-1.5,2.9),170,.7),((2.6,-1.2,1.5),26,1.6),((1.2,2.6,2.6),150,1.)):
        l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=sz; q=bpy.data.objects.new('l',l); a=math.radians(ang); L=V((loc[0]*math.cos(a)-loc[1]*math.sin(a),loc[0]*math.sin(a)+loc[1]*math.cos(a),loc[2])); q.location=L; q.rotation_euler=(V((0,0,.95))-L).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(q)
    c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=1.95; co=bpy.data.objects.new('c',c); a=math.radians(ang); co.location=(6*math.sin(a),-6*math.cos(a),.885); co.rotation_euler=(V((0,0,.885))-co.location).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(co); sc.camera=co; sc.render.filepath='/tmp/nd.jpg'; bpy.ops.render.render(write_still=True); return Image.open('/tmp/nd.jpg').convert('RGB')
L=[shot(b,a) for b in(A,B_,N_) for a in(0,90,180)]; [x.save(f'/tmp/nd{k}.png') for k,x in enumerate(L)]; w,h=L[0].size; W=Image.new('RGB',(w*9,h)); [W.paste(x,(k*w,0)) for k,x in enumerate(L)]; W.save(sys.argv[1],quality=92); print(W.size)
