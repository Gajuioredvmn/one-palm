"""衣服上身：從緊身衣參考面細分、放大、用 Blender 布料模擬出自然皺褶，帶骨架權重"""
from bl import *; import mh, bmesh
def sub(b,g,keep):   # 取出一塊面：keep(頂點座標陣列)->bool
    ok=keep(b['V']); F=[q for q,h in zip(b['F'],b['G']) if h==g and all(ok[v] for v in q)]; u=np.unique(np.concatenate(F)); mp=np.full(len(b['V']),-1); mp[u]=np.arange(len(u)); return b['V'][u],[[int(mp[v]) for v in q] for q in F],b['W'][u],u
def obj(n,P,F,W=None):
    o=mesh(n,P,F)
    if W is not None:
        for k,nm in enumerate(mh.NAMES):
            i=np.where(W[:,k]>1e-4)[0]
            if len(i)==0: continue
            g=o.vertex_groups.new(name=nm); 
            for j in i: g.add([int(j)],float(W[j,k]),'REPLACE')
    return o
def act(o): 
    for x in bpy.context.selected_objects: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active=o
def mod(o,t,**k):
    m=o.modifiers.new('m',t)
    for a,v in k.items(): setattr(m,a,v)
    act(o); bpy.ops.object.modifier_apply(modifier=m.name)
def read(o):
    me=o.data; P=np.zeros(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',P); P=g2(P.reshape(-1,3)); F=[list(p.vertices) for p in me.polygons]; W=np.zeros((len(P),len(mh.NAMES))); gi={g.index:mh.NAMES.index(g.name) for g in o.vertex_groups if g.name in mh.NAMES}
    for i,v in enumerate(me.vertices):
        for g in v.groups:
            if g.group in gi: W[i,gi[g.group]]=g.weight
    s=W.sum(1,keepdims=True); return P,F,W/np.where(s>0,s,1)
def vnormal(P,F):
    N=np.zeros_like(P)
    for q in F:
        a,b,c=P[q[0]],P[q[1]],P[q[2]]; n=np.cross(b-a,c-a)
        if len(q)==4: n=n+np.cross(P[q[2]]-P[q[0]],P[q[3]]-P[q[0]])
        for v in q: N[v]+=n
    return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-12)
def smooth(P,F,it,w=.5,pin=None):
    n=len(P); from scipy.sparse import coo_matrix
    E=np.array([(q[i],q[(i+1)%len(q)]) for q in F for i in range(len(q))]); E=np.unique(np.sort(np.r_[E],1),axis=0); A=coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(n,n)).tocsr(); d=np.asarray(A.sum(1)).ravel()[:,None]
    for _ in range(it):
        Q=A@P/d; P=P+(Q-P)*(w if pin is None else (w*(1-pin))[:,None])
    return P
def drape(o,col,pin,frames=45,grow=.07,bend=.05,q=8,thick=.004,mass=.25,grav=1.,wind=None,press=0.):
    """pin：每個頂點 0～1"""
    sc=bpy.context.scene; sc.frame_start=1; sc.frame_end=frames; g=o.vertex_groups.new(name='PIN')
    for i in np.where(pin>1e-3)[0]: g.add([int(i)],float(pin[i]),'REPLACE')
    if col is not None and not any(m.type=='COLLISION' for m in col.modifiers): col.modifiers.new('c','COLLISION'); col.collision.thickness_outer=thick; col.collision.cloth_friction=6
    m=o.modifiers.new('cl','CLOTH'); s=m.settings; s.quality=q; s.mass=mass; s.tension_stiffness=25; s.compression_stiffness=12; s.shear_stiffness=6; s.bending_stiffness=bend; s.tension_damping=8; s.compression_damping=8; s.shear_damping=6; s.bending_damping=.5; s.air_damping=2.5; s.vertex_group_mass='PIN'; s.pin_stiffness=1; s.shrink_min=-grow; s.effector_weights.gravity=grav; s.use_pressure=press!=0; s.uniform_pressure_force=press
    c=m.collision_settings; c.distance_min=thick; c.collision_quality=3; c.use_self_collision=False
    for f in range(1,frames+1): sc.frame_set(f)
    act(o); bpy.ops.object.modifier_apply(modifier='cl'); o.vertex_groups.remove(o.vertex_groups['PIN'])

_ss=lambda a,b_,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b_-a),0,1))
def rid(p): return np.sqrt(np.cos(p/2)**2+.035)-.60
def legfold(P,an,k=1.,yk=.50):   # 褲管：膝蓋附近擠出來的橫摺、大腿的長斜摺、靴口上方堆起來的摺
    y=P[:,1]; s=np.sign(P[:,0]); w=.8*np.sin(P@np.array([9.,7.,11.])+s)+.5*np.sin(P@np.array([-13.,11.,17.])); h=.0115*np.exp(-((y-yk)/.105)**2)*rid(y*92+2.6*np.sin(an+s*.7)+1.2*w); h+=.0105*_ss(yk+.04,yk+.20,y)*rid(an*5+(y-.9)*17*s+1.3*w); return h*k
