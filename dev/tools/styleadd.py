"""100STYLE（CC BY 4.0，Mason et al. 2022；SOMA 版 seu-zuxing/100STYLE-SOMA）真人站姿、走路、跑步 → mo.json"""
import mofbx, moset, mo, sys; from moset import *
SD='/home/claude/mocap/style/npz/'; SM=dict(Hips='Hips',LeftUpLeg='LeftLeg',LeftLeg='LeftShin',LeftFoot='LeftFoot',LeftToeBase='LeftToeBase',RightUpLeg='RightLeg',RightLeg='RightShin',RightFoot='RightFoot',RightToeBase='RightToeBase',LowerBack='Spine1',Spine='Spine2',Spine1='Chest',Neck='Neck1',Head='Head',LeftShoulder='LeftShoulder',LeftArm='LeftArm',LeftForeArm='LeftForeArm',LeftHand='LeftHand',RightShoulder='RightShoulder',RightArm='RightArm',RightForeArm='RightForeArm',RightHand='RightHand')
_c={}
def fk_st(n):
    if n in _c: return _c[n]
    d=np.load(SD+n[2:]+'.npz',allow_pickle=True); nm=[str(q) for q in d['joint_names']]; par=d['joint_parents']; r=d['rest_joints'].astype(float); a=np.r_[np.zeros((1,)+d['poses'].shape[1:]),d['poses']].astype(float); t=np.r_[[[0,0,0]],d['transl']].astype(float)
    th=np.linalg.norm(a,axis=-1); k=a/np.maximum(th,1e-9)[...,None]; K=np.zeros(a.shape[:2]+(3,3)); K[...,0,1],K[...,0,2],K[...,1,0],K[...,1,2],K[...,2,0],K[...,2,1]=-k[...,2],k[...,1],k[...,2],-k[...,0],-k[...,1],k[...,0]; R=np.eye(3)+np.sin(th)[...,None,None]*K+(1-np.cos(th))[...,None,None]*(K@K); G=[None]*len(nm); P=[None]*len(nm)
    for j in range(len(nm)):
        p=par[j]
        if p<0: G[j]=R[:,j]; P[j]=t.copy()
        else: G[j]=G[p]@R[:,j]; P[j]=P[p]+G[p]@(r[j]-r[p])
    P[0]; I={a_:nm.index(b) for a_,b in SM.items()}; _c[n]=(I,np.array(G),np.array(P),30.); return _c[n]
_f=mo.fk; mo.fk=lambda n: fk_st(n) if n.startswith('S:') else _f(n)
import mocyc; mocyc.fk=mo.fk; mo.CL[:]=[7,-19]; CAL=(4,-2,-19)
def idle(name,src,lo=7,hi=11,fps=15,t0=1.,**o):
    """站著的循環：自動找頭尾姿勢最像的一段"""
    C=load('S:'+src,0,None,head='mean',cal=CAL); A=arr(C); n=len(A); f=30; W=np.r_[np.ones(6)*[3,3,3,.02,.02,.02],np.ones(3)*.03,np.ones(3)*.015,np.ones(4)*.01,np.ones(24)*1.0,np.tile([4,2,4,.02,.01,.01,.005],2)]; V=np.gradient(smooth(A,5),axis=0); best=(1e9,); lo=min(lo,(n/f-t0-.4)*.7); hi=max(hi,lo+1); print('   長',src,'%.1f'%(n/f))
    for i in range(int(t0*f),n-int(lo*f)-8,3):
        for j in range(i+int(lo*f),min(n-8,i+int(hi*f)),3):
            e=(((A[i]-A[j])*W)**2).sum()+(((V[i]-V[j])*W)**2).sum()*40-.004*(j-i)/f
            if e<best[0]: best=(e,i,j)
    e,i,j=best; moset.FPS=fps; act(name,'S:'+src,i/f,j/f,loop=1,head='mean',fade=.45,cal=CAL,**o); moset.FPS=30; print('   取',src,'%.1f–%.1f 差%.3f'%(i/f,j/f,e))
def gt(name,src,v=None,**o):
    L=[c for c in mocyc.cycles('S:'+src,0) if c[5]<9 and c[0]>.4]; T=np.median([c[2] for c in L]); L=[c for c in L if abs(c[2]-T)<.10] or L; vm=np.median([c[3] for c in L]) if v is None else v
    c=min(L,key=lambda c:c[4]*3+abs(c[3]-vm)*2+c[5]*.05); gait(name,'S:'+src,c[0],c[1],cal=CAL,**o)
if __name__=='__main__':
    for n,s in dict(i_plain='Neutral',i_side='ArmsBySide',i_back='ArmsBehindBack',i_akimbo='Akimbo',i_fold='ArmsFolded',i_proud='Proud',i_heavy='Heavyset',i_strut='Strutting',i_angry='Angry',i_old='Old',i_elated='Elated',i_sad='Depressed',i_bent='BentForward',i_drunk='Drunk',i_monk='Monk').items():
        try: idle(n,s+'_ID')
        except Exception as e: print('壞',n,repr(e)[:200])
    for n,s in dict(v_plain='Neutral',v_side='ArmsBySide',v_back='ArmsBehindBack',v_proud='Proud',v_heavy='Heavyset',v_strut='Strutting',v_angry='Angry',v_old='Old',v_elated='Elated',v_sad='Depressed',v_drunk='Drunk',v_monk='Monk',v_rush='Rushed',v_akimbo='Akimbo').items():
        try: gt(n,s+'_FW')
        except Exception as e: print('壞',n,repr(e)[:200])
    for n,s in dict(u_plain='Neutral',u_heavy='Heavyset',u_elated='Elated',u_angry='Angry',u_rush='Rushed').items():
        try: gt(n,s+'_FR')
        except Exception as e: print('壞',n,repr(e)[:200])
    f='/home/claude/wx/web/assets/mo.json'; d=json.load(open(f)); d.update(moset.OUT); json.dump(d,open(f,'w'),separators=(',',':')); import os; print(len(d),os.path.getsize(f)//1024,'KB')
