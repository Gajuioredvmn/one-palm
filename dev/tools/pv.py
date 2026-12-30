"""快速看零件：python3 pv.py b/hero3.pkl out 角度 y 距離 lens"""
from bl import *; import pickle,sys
C=dict(face=(1,1,1),skin=(.62,.40,.30),robe=(.20,.30,.34),trim=(.03,.045,.075),white=(.75,.74,.70),brocade=(.035,.05,.085),silver=(.7,.7,.72),leather=(.10,.055,.03),jade=(.2,.5,.35),trouser=(.035,.04,.05),boot=(.03,.028,.028),sole=(.6,.57,.5),hair=(.01,.009,.008),gold=(.8,.55,.2),lacquer=(.02,.015,.015))
if __name__=='__main__':
    d=pickle.load(open(sys.argv[1],'rb')); reset(sp=14,rx=560,ry=760); studio(); ms={}
    for p in d['parts']:
        k=p['mat']
        if k not in ms:
            ms[k]=mat(k,C.get(k,(.4,.2,.2)),{'silver':.3,'jade':.2,'gold':.3,'leather':.5,'boot':.6}.get(k,.8),**({'Metallic':1.} if k in('silver','gold') else {}))
            if k=='face': t=ms[k].node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f"/home/claude/wx/heads/{d.get('hd','j1')}/b.webp"); ms[k].node_tree.links.new(t.outputs[0],ms[k].node_tree.nodes['Principled BSDF'].inputs['Base Color'])
        uv=p['uv'].copy(); uv[:,1]=1-uv[:,1] if k=='face' else uv[:,1]; mesh(p['name'],p['P'],p['T'],uv=uv,mat=ms[k])
    views(sys.argv[2],[float(a) for a in sys.argv[3].split(',')],at=(float(sys.argv[7]) if len(sys.argv)>7 else 0,float(sys.argv[4]),0.03),d=float(sys.argv[5]),lens=float(sys.argv[6]))
