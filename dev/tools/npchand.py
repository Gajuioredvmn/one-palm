"""村民：把整塊不會動的手換成主角那雙有手指的手（縮小）。python3 kidhand.py → b/kid_3.pkl，再 pack.py"""
import bpy,pickle,numpy as np,glb,mh; from mathutils.bvhtree import BVHTree; from mathutils import Vector; from cc import vn,cut,side; from scipy.spatial import cKDTree; from PIL import Image
import sys; WHO=sys.argv[1]; d=pickle.load(open(f'b/{WHO}_2.pkl','rb')); names=d['names']; IX=names.index; jp=np.array(d['jp'],float); NB=len(names); nz=lambda v:v/np.linalg.norm(v)
J,acc,img=glb.load('b/hand_hero.glb'); p=J['meshes'][0]['primitives'][0]; a=p['attributes']; sk=J['skins'][0]; nm=[J['nodes'][j]['name'] for j in sk['joints']]; IB=acc(sk['inverseBindMatrices']).reshape(-1,4,4); jo={n:np.linalg.inv(IB[k].T)[:3,3] for k,n in enumerate(nm)}
G=dict(P=acc(a['POSITION']).astype(float),N=acc(a['NORMAL']).astype(float),uv=acc(a['TEXCOORD_0']).astype(float),idx=acc(p['indices']).astype(int).reshape(-1,3),ji=acc(a['JOINTS_0']).astype(int),w=acc(a['WEIGHTS_0']).astype(float))
B=[q for q in d['parts'] if q['mat']=='wear'][0]; print([ (q['name'],q['mat'],len(q['P'])) for q in d['parts']]); BP=np.asarray(B['P'],float); BT=np.asarray(B['T']); BW=np.asarray(B['W'],float); wb=np.asarray(Image.open('web/assets/'+WHO+'_wb.webp').convert('RGB'),float)/255; hb=np.asarray(Image.open('web/assets/boy_hb.webp').convert('RGB'),float)/255
SL=WHO in('master','chief','woman')
samp=lambda im,uv:im[np.clip((uv[:,1]%1*im.shape[0]).astype(int),0,im.shape[0]-1),np.clip((uv[:,0]%1*im.shape[1]).astype(int),0,im.shape[1]-1)]**2.2
def frame(f31,f21,f51,W): f=nz(f31-W); n=np.cross(f21-W,f51-W); return f,n
fcut=np.full(len(BP),.05); parts=[]; cw=[]; ch=[]; FN=['thumb','index','middle','ring','little']; bvh=BVHTree.FromPolygons([tuple(q) for q in BP],[tuple(map(int,t)) for t in BT])
for s in 'RL':
    W=jp[IX('hand'+s)]; hw=BW[:,IX('hand'+s)]; hv=BP[hw>.6]; E=jp[IX('larm'+s)]; f,n=frame(jp[IX('f31'+s)],jp[IX('f21'+s)],jp[IX('f51'+s)],W); 
    if n[1]>0: n=-n
    # 真正的手往哪裡長：看模型上手的頂點
    fm=nz(np.percentile(hv@nz(W-E),97)*0+hv[np.argsort((hv-W)@nz(W-E))[-40:]].mean(0)-W); L=float(np.percentile((hv-W)@fm,99.5)); print(s,'原手長',round(L,4),'方向差',np.degrees(np.arccos(f@fm)).round(1),'手寬',np.ptp((hv-W)@nz(np.cross(fm,n))).round(3))
    n=nz(n-f*(n@f)); t=np.cross(f,n) if s=='R' else np.cross(n,f); f0,n0=frame(jo['middle_proximal'],jo['index_proximal'],jo['little_proximal'],jo['hand'])
    if n0[2]<0: n0=-n0
    n0=nz(n0-f0*(n0@f0)); t0=np.cross(f0,n0); M=np.outer(t,t0)+np.outer(f,f0)+np.outer(n,n0); sc=max(.150,min(.182,L*1.02))/G['P'][:,1].max(); X=lambda P_:P_@M.T*sc+W
    P=X(G['P']); N=G['N']@M.T; idx=G['idx'] if s=='R' else G['idx'][:,::-1]
    fd=nz(E-W); fw=nz(M@np.array([0,-1.,0])); ax=np.cross(fw,fd); sn=np.linalg.norm(ax); ang=np.arctan2(sn,fw@fd); ax=ax/max(sn,1e-9); wf=(G['w']*(np.array(nm)[G['ji']]=='forearm')).sum(1)
    def rot(V,a_): c,s_=np.cos(a_)[:,None],np.sin(a_)[:,None]; return V*c+np.cross(ax,V)*s_+ax*(V@ax)[:,None]*(1-c)
    P=W+rot(P-W,wf*ang); N=rot(N,wf*ang)
    Wt=np.zeros((len(P),NB)); mp={'forearm':'larmT'+s,'hand':'hand'+s}
    for k,fn in enumerate(FN):
        if fn!='thumb': mp[fn+'_metacarpal']='hand'+s
        for j,b in enumerate(['metacarpal','proximal','distal'] if fn=='thumb' else ['proximal','middle','distal']): mp[f'{fn}_{b}']=f'f{k+1}{j+1}{s}'; jp[IX(f'f{k+1}{j+1}{s}')]=X(jo[f'{fn}_{b}'])
    col=np.array([IX(mp[q]) for q in nm]); [np.add.at(Wt,(np.arange(len(P)),col[G['ji'][:,k]]),G['w'][:,k]) for k in range(4)]; Wt/=Wt.sum(1,keepdims=True)
    # 手腕：貼到原本的前臂上，往手肘那頭藏進皮膚裡
    u=(P-W)@fd; k=np.clip((u+.016)/.022,0,1); k=k*k*(3-2*k)
    if SL:
        ax_=(P-W)-np.outer(u,fd); sh=1-.10*np.clip((u-.01)/.04,0,1)-.22*np.clip((u-.045)/.05,0,1); P=W+np.outer(u,fd)+ax_*sh[:,None]
    for i in (np.where((k>0)&(u<.05))[0] if not SL else []):
        h=bvh.find_nearest(Vector(P[i])); P[i]+=(np.array(h[0])-np.array(h[1])*(.0042*np.clip((u[i]-.0085)/.007,0,1)-.0002*(1-np.clip((u[i]-.0085)/.007,0,1)))-P[i])*k[i]
    ov=np.where(u>-.016)[0]; oa=np.where(((BP-W)@fd>.004)&((BP-W)@fd<.08)&(np.linalg.norm(BP-W,axis=1)<.12)&(BW[:,[IX('larm'+s),IX('larmT'+s),IX('hand'+s)]].sum(1)>.8))[0]; dq,iq=cKDTree(BP[oa]).query(P[ov],4); wq=1/(dq+.002)**2; wq/=wq.sum(1,keepdims=True); kb=np.clip((u[ov]+.016)/.021,0,1)[:,None]; TG=(BW[oa][iq]*wq[...,None]).sum(1)
    if SL: k2=np.clip(u[ov]/.10,0,1)[:,None]; TG=np.zeros((len(ov),NB)); TG[:,IX('larmT'+s)]=1-k2[:,0]*.6; TG[:,IX('larm'+s)]=k2[:,0]*.6
    Wt[ov]=Wt[ov]*(1-kb)+TG*kb; Wt/=Wt.sum(1,keepdims=True)
    keep=u<(.128 if SL else .020); T=idx[keep[idx].all(1)]; us=np.unique(T); re=np.full(len(P),-1); re[us]=np.arange(len(us)); T=re[T]; ub=u[us]; parts.append((P[us],np.where((ub>-.004)[:,None],vn(P[us],T),N[us]),G['uv'][us],Wt[us],T))
    ub_=(BP-W)@fd; near=(hw>.02)|(BW[:,[IX('larm'+s),IX('larmT'+s)]].sum(1)>.3); near&=np.linalg.norm(BP-W,axis=1)<.22; fcut=np.where(near,np.minimum(fcut,ub_-.009),fcut)
    if SL:
        rr=np.linalg.norm(BP-W-np.outer(ub_,fd),axis=1); c_=samp(wb,np.asarray(B['uv'],float))**(1/2.2); sk_=(c_[:,0]-c_[:,2]>.13)&(c_[:,0]>c_[:,1]*1.12); in_=near&(ub_>-.03)&(ub_<.13)&(rr<.075)&(sk_|(rr<.026)); g_=in_.copy()
        for _ in range(1): e_=g_[BT].sum(1)>=2; q_=np.unique(BT[e_]); g_[q_[(rr[q_]<.036)&(ub_[q_]<.12)&(ub_[q_]>-.03)]]=1
        fcut=np.where(g_,-.02,fcut); print(s,'袖子裡拿掉',int(g_.sum()))
    a_=(hw>.6)&(ub_<0)&(ub_>-.09); cw.append(samp(wb,np.asarray(B['uv'])[a_])); hm=(u>-.03)&(u<.02); ch.append(samp(hb,G['uv'][hm])); print(s,'手腕點',int(a_.sum()),'角',np.degrees(ang).round(1))
drop=np.zeros(len(BT),bool)
if SL:   # 袖子裡層、破碎的舊手腕：從中心往外看，外面還有一層布的就拿掉
    for s in 'RL':
        W=jp[IX('hand'+s)]; fd=nz(jp[IX('larm'+s)]-W); C_=BP[BT].mean(1); u_=(C_-W)@fd; ra=C_-W-np.outer(u_,fd); rl=np.linalg.norm(ra,axis=1); L_=np.where((u_>-.05)&(u_<.115)&(rl<.085)&(rl>1e-4))[0]; n_=0
        for i in L_:
            dr=ra[i]/rl[i]; h=bvh.ray_cast(Vector(C_[i]+dr*.0025),Vector(dr),.05)
            if h[0] is not None and h[2]!=i or WHO=='master' and np.linalg.norm(BP[BT[i]]-W-np.outer((BP[BT[i]]-W)@fd,fd),axis=1).min()<.034 and -.04<u_[i]<.105: drop[i]=1; n_+=1
        print(s,'袖子裡層',n_,'/',len(L_))
A0=dict(P=np.asarray(B['P'],float),W=BW,uv=np.asarray(B['uv'],float),N=np.asarray(B['N'],float),col=np.asarray(B['ex']['col'],float),fc=fcut); A1,T1,f1=cut(A0,BT[~drop],fcut); T1=T1[side(T1,f1)]; us=np.unique(T1); re=np.full(len(A1['P']),-1); re[us]=np.arange(len(us)); B['T']=re[T1]; [B.__setitem__(q,A1[q][us].astype('f4')) for q in ('P','W','uv','N')]; B['ex']=dict(B['ex'],col=A1['col'][us]); print('剪完',len(BT),len(T1)); o=0; A=[[],[],[],[],[]]
for q in parts: [a_.append(x) for a_,x in zip(A,(q[0],q[1],q[2],q[3],q[4]+o))]; o+=len(q[0])
P,N,uv,Wt,T=map(np.concatenate,A); d['parts'].append(dict(name='hands',P=P.astype('f4'),N=N.astype('f4'),uv=uv.astype('f4'),W=Wt.astype('f4'),T=T,mat='hand',ex=dict(col=np.ones((len(P),4))))); d['jp']=jp
wt=np.array(d['extra']['wt']); r=np.median(np.concatenate(cw),0)*wt/np.median(np.concatenate(ch),0); print('膚色比',r.round(3)); d['extra']['skin']=[round(float(x),3) for x in np.clip(r,.18,1.15)]; d['extra']['hand']='boy'; pickle.dump(d,open(f'b/{WHO}_3.pkl','wb'))
