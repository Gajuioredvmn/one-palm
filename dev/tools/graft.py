"""主角：身體、衣服、骨架整個用 Meshy 原本的（一個點都不拉），只換上會動的頭髮、臉、手。
WHO=mey SRC=boy S=1.07 python3 npc.py → python3 graft.py → python3 graft.py hands → python3 pack.py b/boy_g.pkl boy"""
import sys,os,pickle,numpy as np
from cc import vn,cut,side,pick
from PIL import Image; from scipy import ndimage as nd
import glb
S=1.07; ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); lin=lambda c:np.asarray(c,float)**2.2
def clean(P,T): return T[(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2])]
def loopseg(P,T,on):   # B 的邊界上、落在那一圈的線段
    _,g=np.unique(np.round(P,5),axis=0,return_inverse=True); g=g.ravel(); e=np.r_[T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]; k=np.sort(g[e],1); _,i,c=np.unique(k,axis=0,return_index=True,return_counts=True); e=e[i[c==1]]; return e[on[e].all(1)]
def sew(A,B,segs,ring,reach,blend):
    """A 的 ring 點貼到 B 的線段上（位置、權重、法線）；blend(i)＝離那一圈越近越接近 1，權重和法線慢慢過渡"""
    a,b=B['P'][segs[:,0]],B['P'][segs[:,1]]; d=b-a; L=np.maximum((d*d).sum(1),1e-12); out=0
    def near(p): t=np.clip(((p-a)*d).sum(1)/L,0,1); q=a+d*t[:,None]; r=np.linalg.norm(q-p,axis=1); j=int(r.argmin()); return j,t[j],q[j],r[j]
    for i in ring:
        j,t,q,r=near(A['P'][i])
        if r<reach: A['P'][i]=q; out+=1
    for i in np.where(blend>0)[0]:
        j,t,q,r=near(A['P'][i]); k=blend[i]
        if r>reach+.05: continue
        w=B['W'][segs[j,0]]*(1-t)+B['W'][segs[j,1]]*t; n=B['N'][segs[j,0]]*(1-t)+B['N'][segs[j,1]]*t; A['W'][i]=A['W'][i]*(1-k)+w*k; A['N'][i]=A['N'][i]*(1-k)+n*k
    A['N']/=np.linalg.norm(A['N'],axis=1,keepdims=True)+1e-9; return out
if len(sys.argv)<2:
    import bpy; from mathutils.bvhtree import BVHTree; from mathutils import Vector
    m=pickle.load(open('b/mey_1.pkl','rb')); d=pickle.load(open('b/boy_3.pkl','rb')); names=m['names']; assert names==d['names']; IX=names.index; NB=len(names)
    B=m['parts'][0]; P=np.asarray(B['P'],float); W=np.asarray(B['W'],float); UV=np.asarray(B['uv'],float); T=np.asarray(B['T']); jp=np.array(m['jp'],float); jo=np.array(d['jp'],float)
    dx=-jp[IX('pelvis')][0]; P[:,0]+=dx; jp[:-1,0]+=dx
    # ---- 關節放回人該有的位置：自動綁的腳踝太高（在小腿上）、髖關節略低；皮一點都不動 ----
    for s_,sg in(('L',1),('R',-1)):
        F_,Tq,Sh,To=[IX(n+s_) for n in('foot','thigh','shin','toe')]; o_=jp[F_].copy(); m_=(np.abs(P[:,1]-.10)<.012)&(P[:,0]*sg>.03); c_=P[m_]; jp[F_]=[(np.percentile(c_[:,0],4)+np.percentile(c_[:,0],96))/2,.095,(np.percentile(c_[:,2],3)+np.percentile(c_[:,2],80))/2]; jp[Tq][1]=max(jp[Tq][1],.922); t_=IX('thighT'+s_) if 'thighT'+s_ in names else None
        if t_ is not None: jp[t_]=jp[Tq]+(jp[Sh]-jp[Tq])*.5
        to=W[:,[F_,To]].sum(1); al_=to+W[:,Sh]; k=(P[:,0]*sg>0)&(al_>.4)&(P[:,1]<.32); f_=ss(-.140,-.078,-(P[:,1]-.40*np.maximum(0,P[:,2]+.030))); tr_=np.where(to>1e-6,W[:,To]/np.maximum(to,1e-6),0); W[k,F_]=(al_*f_*(1-tr_))[k]; W[k,To]=(al_*f_*tr_)[k]; W[k,Sh]=(al_*(1-f_))[k]; print('腳踝',s_,o_.round(3),'→',jp[F_].round(3))
    for n in('clav','uarm','uarmT','larm','larmT','hand','thigh','thighT','shin','foot'):   # 左右擺正
        if n+'L' in names: q=(jp[IX(n+'L')]+jp[IX(n+'R')]*[-1,1,1])/2; jp[IX(n+'L')]=q; jp[IX(n+'R')]=q*[-1,1,1]
    for s_,sg in(('L',1),('R',-1)): F_,To=IX('foot'+s_),IX('toe'+s_); jp[To]=[sg*.178,.032,.066]; to=W[:,[F_,To]].sum(1); k=(to>1e-6); q=ss(.040,.090,P[:,2])*(P[:,1]<.11); W[k,To]=(to*q)[k]; W[k,F_]=(to*(1-q))[k]
    PV,S1,S2,S3=[IX(n) for n in('pelvis','spine1','spine2','spine3')]; jp[PV]=[0,.938,-.008]; jp[S1]=[0,1.045,-.040]; jp[S2]=[0,1.185,-.045]; jp[S3]=[0,1.320,-.058]; su=W[:,[PV,S1,S2,S3]].sum(1); y=P[:,1]; k=y>.93; a1,a2,a3=ss(.975,1.095,y),ss(1.105,1.250,y),ss(1.245,1.375,y); w0,w1,w2,w3=1-a1,a1*(1-a2),a2*(1-a3),a3; tt=w0+w1+w2+w3
    for q,w_ in((PV,w0),(S1,w1),(S2,w2),(S3,w3)): W[k,q]=(su*w_/tt)[k]
    lowk=(y<=.93); W[lowk,PV]=su[lowk]; [W.__setitem__((lowk,q),0) for q in(S1,S2,S3)]; W/=W.sum(1,keepdims=True)
    # ---- 頭：照下巴、鼻尖對上 Meshy 的臉，大小不變 ----
    HK=float(os.environ.get('HK','1.0')); a=np.array([0,1.552,.0]); b_=np.array([0,1.550,-.040]); X=lambda p:(np.asarray(p,float)-a)*HK+b_
    HN=('head','hair','tie'); parts=[]; [parts.append(dict(p,P=X(p['P']).astype('f4'))) for p in d['parts'] if p['name'] in HN]
    sheets=[dict(s,P=X(s['P']).astype(np.asarray(s['P']).dtype),rest=np.asarray(s['rest'])*HK) for s in d['sheets'] if s['kind'] in('hair','lock','ribbon')]
    jp[IX('head')]=X(jo[IX('head')]); nk=jp[IX('neck')].copy(); nk[1]=X(jo[IX('neck')])[1]*.6+nk[1]*.4; nk[2]=X(jo[IX('neck')])[2]*.6+nk[2]*.4; jp[IX('neck')]=nk
    f=dict(d['extra']['face']); f['k']*=HK; y0,z0=f['y'],f['z']; f['y']=float((y0-a[1])*HK+b_[1]); f['z']=float((z0-a[2])*HK+b_[2]); print('臉',y0,z0,'→',f['y'],f['z'])
    H=[p for p in parts if p['name']=='head'][0]; HV=np.asarray(H['P'],float); HT=np.asarray(H['T']); hb=BVHTree.FromPolygons([tuple(q) for q in HV],[tuple(map(int,t)) for t in HT]); 
    # ---- 皮膚在貼圖的哪裡 ----
    Jm,acc,img=glb.load('mc/boy_rig.glb'); mt=Jm['materials'][0]; tx=lambda q:Jm['textures'][q]['source']; pb=mt['pbrMetallicRoughness']; TB=np.asarray(img(tx(pb['baseColorTexture']['index'])).convert('RGB'),float)/255; TN=np.asarray(img(tx(mt['normalTexture']['index'])).convert('RGB'),float)/255; TR=np.asarray(img(tx(pb['metallicRoughnessTexture']['index'])).convert('RGB'),float)/255; SZ=len(TB)
    src=open('newhand.py').read(); i=src.index('def raster'); ns=dict(np=np); exec(src[i:src.index('S=2048; unit')],ns); tid,ba=ns['raster'](UV,T,SZ); Pt=(P[T[np.maximum(tid,0)]]*ba[...,None]).sum(2); armw=W[:,[IX(n+s) for n in('larm','larmT','hand') for s in 'LR']].sum(1); At=(armw[T[np.maximum(tid,0)]]*ba).sum(2); ok=tid>=0
    mx,mn=TB.max(-1),TB.min(-1); sat=(mx-mn)/np.maximum(mx,.02); red=TB[...,0]-TB[...,2]
    zone_a=ok&(At>.5); zone_n=ok&(Pt[...,1]>1.20)&(Pt[...,2]>-.09)&(np.abs(Pt[...,0])<.105)&(At<.2)&(Pt[...,1]<1.60)
    cloth_=0; ks=nd.gaussian_filter((sat>float(os.environ.get('SAT','.30'))).astype(float)*ok,2.2)/np.maximum(nd.gaussian_filter(ok.astype(float),2.2),1e-3)*ok; sk=((ks>.5)&(mx>.18)).astype(float); ma=nd.binary_closing(sk*zone_a>0,iterations=7).astype(float)*zone_a; mn_=sk*zone_n; print('皮膚點 手臂',int(ma.sum()),'脖子胸口',int(mn_.sum()),'手臂平均',(TB[ma>0].mean(0)*255).round(),'胸口',(TB[mn_>0].mean(0)*255).round())
    np.savez_compressed('/tmp/graft_tx.npz',ma=ma,mn=mn_,ok=ok,Py=Pt[...,1])
    tint=lin(np.array(d['tint'])/255); hbm=np.asarray(Image.open('web/assets/boy_hb.webp').convert('RGB'),float)/255; harm=np.array([.3775,.1746,.1101]) if not d['extra'].get('arm') else np.array(d['extra']['arm']); L=lin(TB); out=L.copy(); GO=np.maximum(nd.gaussian_filter(ok.astype(float),1.2),1e-3); bl=lambda a:np.clip(nd.gaussian_filter(a*ok,1.2)/GO,0,1); SKN=bl(np.maximum(ma,mn_))
    for M_,tg in((ma,harm*np.array(eval(os.environ.get('CA','(.95,.97,1.02)')))),(mn_,tint*np.array(eval(os.environ.get('CN','(.43,.355,.30)'))))):
        me=np.median(L[M_>0],0); q=np.clip(L/me,.62 if M_ is ma else .25,1.5)**(.75 if M_ is ma else .50)*tg; k=bl(M_)[...,None]; k=k/np.maximum(SKN[...,None],1e-3)*(SKN[...,None]>1e-3); out=out*(1-k*SKN[...,None])+q*k*SKN[...,None]
    TB2=np.clip(out,0,1)**(1/2.2); ix=nd.distance_transform_edt(~ok,return_distances=False,return_indices=True); far=nd.distance_transform_edt(~ok); fill=lambda a:np.where((far<14)[...,None] if a.ndim==3 else far<14,a[ix[0],ix[1]],a); TB2=fill(TB2); ro=fill(TR[...,1]*.84*(1-SKN)+SKN)
    OS=int(os.environ.get('TX','1536')); im=lambda a:Image.fromarray((np.clip(a,0,1)*255+.5).astype('u1')); im(TB2).resize((OS,OS),Image.LANCZOS).save('web/assets/boy_wb.webp',quality=88,method=6); im(np.stack([TN[...,0],TN[...,1],ro],-1)).resize((OS,OS),Image.LANCZOS).save('web/assets/boy_wn.webp',quality=88,method=6)
    # ---- 把 Meshy 的頭拿掉，脖子貼到這顆頭的脖子上 ----
    smp=lambda M_:M_[np.clip((UV[:,1]%1*SZ).astype(int),0,SZ-1),np.clip((UV[:,0]%1*SZ).astype(int),0,SZ-1)]
    dark=smp(mx)<.24; hw=W[:,[IX('head'),IX('neck')]].sum(1); yc=1.538+.052*np.clip((-.010-P[:,2])/.05,0,1); near=(np.abs(P[:,0])<.125)&(hw>.02)
    fc=np.where(near,P[:,1]-yc,-1.); sv=smp(SKN)>.5
    A=dict(P=P,W=W,uv=UV,N=np.asarray(B['N'],float),sv=sv.astype(float)); A,T,f_=cut(A,T,fc); T=T[~side(T,f_)]; A,T=pick(A,T); P=A['P']
    # 剩下的小碎片（頭髮）丟掉
    import scipy.sparse as sp; from scipy.sparse.csgraph import connected_components; _,g=np.unique(np.round(P,5),axis=0,return_inverse=True); g=g.ravel(); n=g.max()+1; E=np.r_[g[T[:,[0,1]]],g[T[:,[1,2]]]]; nc,lab=connected_components(sp.coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),(n,n)),directed=False); cn=np.bincount(lab[g[T[:,0]]]); print('塊',sorted(cn)[::-1][:6]); T=T[cn[lab[g[T[:,0]]]]>200]; A,T=pick(A,T); P=A['P']
    # 頭那一截脖子的下緣順著 Meshy 的脖子收進去：上面在外面、下面鑽進去，交界是乾淨的一圈。Meshy 的點完全不動
    from scipy.spatial import cKDTree; bb=BVHTree.FromPolygons([tuple(q) for q in P],[tuple(map(int,t)) for t in T]); sk_=A['sv']>.5; mt_=cKDTree(P[sk_]); MW_=A['W'][sk_]; HW=np.asarray(H['W'],float).copy()
    def axis(y): m=(np.abs(HV[:,1]-max(y,1.535))<.008); return np.array([0,y,HV[m][:,2].mean()])
    YA=1.528; mv=0; cnt=[0,0]; HA=dict(P=HV,W=HW,uv=np.asarray(H['uv'],float),N=np.asarray(H['N'],float),col=np.asarray(H['ex']['col'],float)); HA,HT,f0=cut(HA,HT,HV[:,1]-YA); HT=HT[side(HT,f0)]; HA,HT=pick(HA,HT); HV=HA['P']; ring=np.where(np.abs(HV[:,1]-YA)<1e-5)[0]
    import scipy.sparse.csgraph as cg; _,gh=np.unique(np.round(HV,5),axis=0,return_inverse=True); gh=gh.ravel(); eh=np.r_[HT[:,[0,1]],HT[:,[1,2]],HT[:,[2,0]]]; nh=gh.max()+1; G_=sp.csr_matrix((np.linalg.norm(HV[eh[:,0]]-HV[eh[:,1]],axis=1)+1e-6,(gh[eh[:,0]],gh[eh[:,1]])),(nh,nh)); geo=cg.dijkstra(G_,directed=False,indices=np.unique(gh[ring]),min_only=True)[gh]   # 沿著皮膚離那一圈多遠
    DR=np.zeros(nh); HD=np.zeros(nh); DI=np.zeros((nh,3)); KK=np.zeros(nh)
    for i in np.where(geo<.075)[0]:
        v=HV[i]; c=axis(v[1]); d_=v-c; d_[1]=0; r=np.linalg.norm(d_); d_/=r; c[1]=min(v[1],YA-.0005); h=bb.ray_cast(Vector(c),Vector(d_),.16); DI[gh[i]]=d_; KK[gh[i]]=1-float(ss(.0,.060,geo[i]))
        if h[0] is None: cnt[1]+=1; continue
        dr=h[3]-r; col_=A['sv'][T[h[2]]].mean()<.5   # 碰到的是衣領：脖子縮到衣領裡面
        if col_: dr=min(0,dr-.006)
        if abs(dr)>.05: cnt[1]+=1; continue
        cnt[0]+=1; DR[gh[i]]=dr; HD[gh[i]]=1
    Ad=(G_+G_.T)>0; Ad=Ad.astype(float); rn=np.zeros(nh,bool); rn[np.unique(gh[ring])]=True
    for _ in range(60):   # 每一點要移多少，沿著皮膚抹平，才不會折出一條縫
        nb=Ad@(DR*HD); nw=Ad@HD; av=np.where(nw>0,nb/np.maximum(nw,1e-9),0); up=nw>0; DR=np.where(rn&(HD>0),DR,np.where(up,av*.6+DR*.4*(HD>0)+av*.4*(HD<=0),DR)); HD=np.maximum(HD,up.astype(float))
    mv=float(np.abs(DR*KK).max()); HV=HV+DI[gh]*(DR*KK)[gh][:,None]
    HA['P']=HV; Hn=np.asarray(vn(HV,HT),float); kn=(1-ss(.045,.060,geo))[:,None]; HA['N']=Hn*kn+HA['N']*(1-kn)
    kz=(A['sv']>.4)&(np.abs(P[:,0])<.10)&(P[:,2]>-.12); A,T,f1=cut(A,T,np.where(kz,P[:,1]-YA,-1.)); T=T[~side(T,f1)]; A,T=pick(A,T); P=A['P']; A['N']/=np.linalg.norm(A['N'],axis=1,keepdims=True)+1e-9; on=(np.abs(P[:,1]-YA)<1e-5); sg_=loopseg(P,T,on); n_=sew(HA,A,sg_,ring,.02,(1-ss(.0,.040,geo))); print('脖子 貼',cnt,'最多移',round(mv,4),'縫',n_,'/',len(ring),'段',len(sg_)); H.update(P=HA['P'].astype('f4'),T=HT,W=HA['W'].astype('f4'),uv=HA['uv'].astype('f4'),N=HA['N'].astype('f4'),ex=dict(H['ex'],col=HA['col'])); N=A['N']
    parts.insert(1,dict(name='w_all',P=P.astype('f4'),T=T,W=A['W'].astype('f4'),uv=A['uv'].astype('f4'),N=N.astype('f4'),mat='wear',ex=dict(col=np.ones((len(P),4)))))
    ex=dict(d['extra'],face=f,cap=[S,[.118,.096,.098,.068]],skn=[1.50,1.42,1.33],nk=YA); [ex.pop(k,None) for k in('pant','hipY','tuck')]
    HPn=X(d['HP']); pickle.dump(dict(d,parts=parts,sheets=sheets,jp=jp,par=m['par'],extra=ex,HP=HPn),open('b/boy_g1.pkl','wb')); print([(p['name'],len(p['T'])) for p in parts],[s['name'] for s in sheets])
else:
    s=open('kidhand.py').read(); s=s.replace("b/kid_2.pkl","b/boy_g1.pkl").replace("web/assets/kid_wb.webp","web/assets/boy_wb.webp").replace("sc=max(.118,min(.140,L*1.02))/","sc=.188/").replace("b/kid_3.pkl","b/boy_g.pkl").replace("for i in np.where((k>0)&(u<.05))[0]:","for i in (np.where((k>0)&(u<.05))[0] if s=='R' else []):").replace("k=np.clip((u+.004)/.018,0,1)","k=np.clip((u+.012)/.016,0,1)").replace("(.0035*np.clip((u[i]-.012)/.012,0,1)-.0008*(1-np.clip((u[i]-.012)/.012,0,1)))","0.").replace("d['extra']['skin']=[.68,.76,.73]; d['extra']['hand']='boy';","")
    exec(compile(s,'kidhand','exec'))

    d=pickle.load(open('b/boy_g.pkl','rb')); IX=d['names'].index; jp=np.array(d['jp']); PT={p['name']:p for p in d['parts']}; hp,wp=PT['hands'],PT['w_all']; UC=.012
    def tk(p): return dict(P=np.asarray(p['P'],float),W=np.asarray(p['W'],float),uv=np.asarray(p['uv'],float),N=np.asarray(p['N'],float),col=np.asarray(p['ex']['col'],float)),np.asarray(p['T'])
    HA,HT=tk(hp); A,T=tk(wp); W0=jp[IX('handR')]; E0=jp[IX('larmR')]; fd=(E0-W0)/np.linalg.norm(E0-W0); nr=lambda q:(np.linalg.norm(q-W0,axis=1)<.12)
    fu=lambda q:np.where(nr(q),(q-W0)@fd-UC,-1.)
    HA,HT,f0=cut(HA,HT,fu(HA['P'])); HT=HT[~side(HT,f0)]; HA,HT=pick(HA,HT)
    ga=A['W'][:,[IX(n+'R') for n in('larm','larmT','hand')]].sum(1)>.4; A,T,f1=cut(A,T,np.where(ga&nr(A['P']),(A['P']-W0)@fd-UC,1.)); T=T[side(T,f1)]; A,T=pick(A,T)
    uh=(HA['P']-W0)@fd-UC; ring=np.where((np.abs(uh)<1e-5)&nr(HA['P']))[0]; ub=(A['P']-W0)@fd-UC; sg_=loopseg(A['P'],T,(np.abs(ub)<1e-5)&nr(A['P'])); bl_=np.where(nr(HA['P']),1-ss(0,.022,-uh),0); n_=sew(HA,A,sg_,ring,.012,bl_); print('手腕 縫',n_,'/',len(ring),'段',len(sg_))
    for p,q,t in((hp,HA,HT),(wp,A,T)): p.update(P=q['P'].astype('f4'),W=q['W'].astype('f4'),uv=q['uv'].astype('f4'),N=q['N'].astype('f4'),T=t,ex=dict(p['ex'],col=q['col']))
    pickle.dump(d,open('b/boy_g.pkl','wb'))
