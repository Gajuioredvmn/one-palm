"""竹葉鋪滿的地面貼圖：真的撒四千多片葉子再從正上方烘出顏色、法線、高低（可四方連續）"""
from bl import *; import sys
T=1.6; S=int(sys.argv[1]) if len(sys.argv)>1 else 1536; rng=np.random.default_rng(3)
def leaf(L,w,curl,bend,n=7):   # 一片葉子：沿 x 長、中間有脊
    t=np.linspace(0,1,n); hw=w*.5*np.sin(np.pi*np.clip(t**.72,0,1))**.85; hw[0]=.0008; hw[-1]=0; P=[];F=[]
    for i in range(n): z=bend*np.sin(np.pi*t[i]); P+=[[t[i]*L-L/2,-hw[i],z+curl*(hw[i]/w)**1.0],[t[i]*L-L/2,0,z-.0009],[t[i]*L-L/2,hw[i],z+curl*(hw[i]/w)]]
    for i in range(n-1): a=i*3; F+=[[a,a+3,a+4,a+1],[a+1,a+4,a+5,a+2]]
    return np.array(P),F
cols=np.array([[.36,.26,.13],[.42,.32,.17],[.30,.20,.095],[.48,.39,.22],[.22,.145,.07],[.34,.30,.12],[.20,.23,.075],[.52,.45,.29]]); pr=np.array([.22,.20,.18,.12,.13,.07,.04,.04]); pr/=pr.sum()
P,F,C,U=[],[],[],[]; k=0
for i in range(4700):
    p,f=leaf(rng.uniform(.075,.155),rng.uniform(.010,.019),rng.uniform(0,.007),rng.uniform(-.004,.011)); a=rng.uniform(0,2*np.pi); tx,ty=rng.normal(0,.10,2); z=.002+.020*(i/4700)+rng.uniform(0,.004); R=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]); q=p.copy(); q[:,2]+=q[:,0]*tx*.6+q[:,1]*ty; q=q@R.T+[rng.uniform(0,T),rng.uniform(0,T),z]; c=cols[rng.choice(8,p=pr)]*rng.uniform(.65,1.25)*(.62+.38*(i/4700)); u=np.c_[np.tile(np.linspace(0,1,7).repeat(3),1),np.tile([-1,0,1],7)]
    for dx in (-T,0,T):
        for dy in (-T,0,T):
            if q[:,0].max()+dx<-.01 or q[:,0].min()+dx>T+.01 or q[:,1].max()+dy<-.01 or q[:,1].min()+dy>T+.01: continue
            P.append(q+[dx,dy,0]); F+=[[v+k for v in x] for x in f]; k+=len(q); C.append(np.tile(c,(len(q),1))); U.append(u)
P=np.concatenate(P); C=np.concatenate(C); U=np.concatenate(U); print('葉子面數',len(F))
sc=reset(sp=1,rx=S,ry=S); sc.cycles.use_denoising=False; sc.render.image_settings.file_format='PNG'; sc.view_settings.view_transform='Raw'; sc.render.filter_size=1.0; sc.cycles.samples=12
me=bpy.data.meshes.new('l'); me.from_pydata(P.tolist(),[],F); me.polygons.foreach_set('use_smooth',[True]*len(F)); a=me.color_attributes.new('C','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[C,np.ones(len(C))].astype('f4').ravel()); b_=me.color_attributes.new('U','FLOAT_COLOR','POINT'); b_.data.foreach_set('color',np.c_[U,U[:,:1]*0,U[:,:1]*0+1].astype('f4').ravel()); o=bpy.data.objects.new('l',me); sc.collection.objects.link(o)
n=160; g=np.linspace(-.1,T+.1,n); X,Y=np.meshgrid(g,g); Z=.004*np.sin(X/T*2*np.pi*3+np.sin(Y/T*2*np.pi*2))*np.cos(Y/T*2*np.pi*3); gp=np.c_[X.ravel(),Y.ravel(),Z.ravel()-.004]; gm=bpy.data.meshes.new('g'); gm.from_pydata(gp.tolist(),[],[[j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i] for j in range(n-1) for i in range(n-1)]); ca=gm.color_attributes.new('C','FLOAT_COLOR','POINT'); cc=np.array([.055,.038,.022])*(1+.3*np.sin(X*31+Y*17).ravel()[:,None]); ca.data.foreach_set('color',np.c_[cc,np.ones(len(cc))].astype('f4').ravel()); go=bpy.data.objects.new('g',gm); sc.collection.objects.link(go)
def em(kind):
    m=bpy.data.materials.new(kind); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); O=N.new('ShaderNodeOutputMaterial'); E=N.new('ShaderNodeEmission'); L.new(E.outputs[0],O.inputs[0])
    if kind=='col': A=N.new('ShaderNodeAttribute'); A.attribute_name='C'; L.new(A.outputs['Color'],E.inputs[0])
    if kind=='nor': G=N.new('ShaderNodeNewGeometry'); M_=N.new('ShaderNodeVectorMath'); M_.operation='MULTIPLY_ADD'; M_.inputs[1].default_value=(.5,.5,.5); M_.inputs[2].default_value=(.5,.5,.5); L.new(G.outputs['Normal'],M_.inputs[0]); L.new(M_.outputs[0],E.inputs[0])
    if kind=='hgt': G=N.new('ShaderNodeNewGeometry'); X_=N.new('ShaderNodeSeparateXYZ'); R=N.new('ShaderNodeMapRange'); R.inputs[1].default_value=-.01; R.inputs[2].default_value=.05; L.new(G.outputs['Position'],X_.inputs[0]); L.new(X_.outputs[2],R.inputs[0]); L.new(R.outputs[0],E.inputs[0])
    if kind=='ao': N.remove(E); D_=N.new('ShaderNodeAmbientOcclusion'); D_.inputs['Distance'].default_value=.05; D_.samples=8; E=N.new('ShaderNodeEmission'); L.new(D_.outputs['AO'],E.inputs[0]); L.new(E.outputs[0],O.inputs[0])
    if kind=='uv': A=N.new('ShaderNodeAttribute'); A.attribute_name='U'; L.new(A.outputs['Color'],E.inputs[0])
    return m
c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=T; co=bpy.data.objects.new('c',c); sc.collection.objects.link(co); co.location=(T/2,T/2,1); sc.camera=co
for k in ('col','nor','hgt','ao'):
    m=em(k); 
    for q in (me,gm): q.materials.clear(); q.materials.append(m)
    sc.render.filepath=f'/home/claude/wx/b/lit_{k}.png'; bpy.ops.render.render(write_still=True); print(k)
