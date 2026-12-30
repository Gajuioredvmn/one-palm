from bl import *; import json
reset(sp=10,rx=520,ry=560); studio()
for k,n in enumerate(('j1','j3')):
    rd=lambda q,t,c:np.fromfile(f'heads/{n}/{q}.bin',t).reshape(-1,c); m=json.load(open(f'heads/{n}/meta.json'))
    P=rd('pos',np.int16,4)[:,:3]/14000; uv=rd('uv',np.uint16,2)/65535; J=rd('jnt',np.uint8,4); W=rd('wgt',np.uint8,4)/255; I=rd('i0',np.uint32,3); s,c=m['parts']['Upper body + Meshy J%s head'%n[1:]] if f'Upper body + Meshy J{n[1:]} head' in m['parts'] else (None,None)
    print(n,m['parts'],s,c); T=I[s//1:(s+c)] if s is not None else I
    # parts 可能以三角形或索引為單位，兩種都量
    for q,(a,b_) in m['parts'].items(): X=P[I[a:a+b_]].reshape(-1,3); print('  ',q,X.min(0).round(2),X.max(0).round(2))
    I=T; T=I[(P[I][:,:,1].min(1)>m['H']*.70)&(np.abs(P[I][:,:,0]).max(1)<.2)]; u=np.unique(T); mp=np.full(len(P),-1); mp[u]=np.arange(len(u)); mt=mat('h',(1,1,1),.6); t=mt.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'/home/claude/wx/heads/{n}/b.webp'); mt.node_tree.links.new(t.outputs[0],mt.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
    o=mesh(n,P[u],mp[T],uv=np.c_[uv[u][:,0],1-uv[u][:,1]],mat=mt); views(f'r/{n}_up',[0,60,180],at=(0,m['H']*.88,0),d=1.6,lens=85); bpy.data.objects.remove(o)
from PIL import Image
a,b=Image.open('r/j1_up.jpg'),Image.open('r/j3_up.jpg'); s=Image.new('RGB',(a.width,a.height*2)); s.paste(a,(0,0)); s.paste(b,(0,a.height)); s.save('r/up.jpg')
