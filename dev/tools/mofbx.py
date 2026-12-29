"""Meshy 文字生成動作（FBX）→ mo.py 的格式"""
import sys,os; sys.path.insert(0,'/home/claude/wx/mm'); import fbx; import mo; from mo import *
MP=dict(Hips='Pelvis',LeftUpLeg='L_Hip',LeftLeg='L_Knee',LeftFoot='L_Ankle',LeftToeBase='L_Foot',RightUpLeg='R_Hip',RightLeg='R_Knee',RightFoot='R_Ankle',RightToeBase='R_Foot',LowerBack='Spine1',Spine='Spine2',Spine1='Spine3',Neck='Neck',Head='Head',LeftShoulder='L_Collar',LeftArm='L_Shoulder',LeftForeArm='L_Elbow',LeftHand='L_Wrist',RightShoulder='R_Collar',RightArm='R_Shoulder',RightForeArm='R_Elbow',RightHand='R_Wrist')
def fk_fbx(name):
    c=f'/home/claude/wx/mm/{name}.npz'
    if os.path.exists(c): z=np.load(c,allow_pickle=True); nm,par,off,E,pos=[z[k] for k in('nm','par','off','E','pos')]
    else:
        M,pr,an,_=fbx.load(f'/home/claude/wx/mm/{name}.fbx'); ids=[i for i,m in M.items() if m['type']=='LimbNode']; ix={i:q for q,i in enumerate(ids)}; nm=np.array([M[i]['name'] for i in ids]); par=np.array([ix.get(pr.get(i),-1) for i in ids]); off=np.array([M[i]['p'].get('Lcl Translation',[0,0,0])[:3] for i in ids],float); n=len(an[ids[0]]['Lcl Rotation']['c']['X'][0]); E=np.zeros((n,len(ids),3))
        for q,i in enumerate(ids):
            C=an.get(i,{}).get('Lcl Rotation',{}).get('c',{}); 
            for a,ax in enumerate('XYZ'):
                if ax in C: v=np.asarray(C[ax][1]); E[:,q,a]=v if len(v)==n else np.resize(v,n)
        C=an[ids[0]]['Lcl Translation']['c']; pos=np.stack([np.asarray(C[a][1]) for a in 'XYZ'],1); np.savez_compressed(c,nm=nm,par=par,off=off,E=E,pos=pos)
    E=np.r_[np.zeros((1,)+E.shape[1:]),E]; pos=np.r_[pos[:1]*0,pos]; n=len(E); G=[None]*len(nm); P=[None]*len(nm); todo=list(range(len(nm)))
    while todo:
        j=todo.pop(0); p=par[j]
        if p>=0 and G[p] is None: todo.append(j); continue
        a=E[:,j]*D; R=rz(a[:,2])@ry(a[:,1])@rx(a[:,0])
        if p<0: G[j]=R; P[j]=pos.copy()
        else: G[j]=G[p]@R; P[j]=P[p]+G[p]@off[j]
    I={a:list(nm).index(b) for a,b in MP.items()}; return I,np.array(G),np.array(P),30.
_fk=mo.fk; mo.fk=lambda n: fk_fbx(n) if not n[0].isdigit() else _fk(n)
