"""把挑好的真人動作打包成 web/assets/mo.json"""
import base64; from mo import *
OUT={}; FPS=30
def pack(name,A,fps=FPS,**k):
    lo=A.min(0); st=np.maximum((A.max(0)-lo)/65535,1e-9); q=np.round((A-lo)/st).astype('<u2'); OUT[name]=dict(fps=fps,lo=[round(float(x),6) for x in lo],st=[float('%.4g'%x) for x in st],d=base64.b64encode(q.tobytes()).decode(),**k)
def edit(A,C=None,**o):   # 微調：前傾、頭、手
    A=A.copy()
    for k,v in o.items():
        i={'rp':4,'sp':7,'hd':10}.get(k); 
        if i is not None: A[:,i]+=v
    return A
def gait(name,src,a,b,cal=(0,0,0),mir=0,N=None,amp=None,**o):
    pad=.35; C=load(src,max(0,a-pad),b+pad,head='path',cal=cal); fps=C.fps; A=arr(C); ia=int(min(a,pad)*fps) if a<pad else int(pad*fps); L=int(round((b-a)*fps)); ia=min(ia,len(A)-L-2); T=L/fps
    # 依真正的一圈修正行進方向
    d=A[ia+L,[0,2]]-A[ia,[0,2]]; th=np.arctan2(d[0],d[1]); c,s=np.cos(-th),np.sin(-th)
    def rot(x,z): return x*c+z*s,-x*s+z*c
    for ix_,iz in((0,2),(40,42),(47,49)): A[:,ix_],A[:,iz]=rot(A[:,ix_],A[:,iz])
    A[:,3]-=th/D; A[:,43]-=th/D; A[:,50]-=th/D
    v=np.hypot(*d)/T; t=(np.arange(len(A))-ia)/fps; x0=A[ia:ia+L,0].mean(); z0=(A[ia:ia+L,2]-v*t[ia:ia+L]).mean()
    for ix_,iz in((0,2),(40,42),(47,49)): A[:,ix_]-=x0; A[:,iz]-=v*t+z0
    B=A[ia:ia+L].copy(); w=int(.22*fps); w=min(w,ia)     # 頭尾接起來
    u=np.linspace(0,1,w,endpoint=False)[:,None]; u=u*u*(3-2*u); B[L-w:]=B[L-w:]*(1-u)+A[ia-w:ia]*u
    # 把一圈的平均轉向歸零
    B[:,3]-=B[:,3].mean()
    # 踩地：跟地面同速、不離地
    stance={}
    for s_,o_ in(('L',40),('R',47)):
        y,z,p=B[:,o_+1],B[:,o_+2],B[:,o_+4]; vz=(np.roll(z,-2)-np.roll(z,2))/4*fps; low=y<y.min()+.045; g=low&(vz<-v*.55); 
        # 取最長一段（環狀）
        gg=np.r_[g,g]; best=(0,0); i=0
        while i<2*L:
            if gg[i]:
                j=i
                while j<2*L and gg[j]: j+=1
                if j-i>best[1]-best[0]: best=(i,j)
                i=j
            else: i+=1
        i0,i1=best; i1=min(i1,i0+L-4); idx=np.arange(i0,i1); m=idx%L; zz=z[m]; off=np.mean(zz+v*(idx-i0)/fps); tgt=off-v*(idx-i0)/fps; xx=np.full(len(idx),B[m,o_].mean()); yy=np.zeros(len(idx)); yw=np.full(len(idx),np.median(B[m,o_+3])); 
        cz,cx,cy=tgt-zz,xx-B[m,o_],yy-y[m]; cyw=yw-B[m,o_+3]; B[m,o_+2]+=cz; B[m,o_]+=cx; B[m,o_+1]+=cy; B[m,o_+3]+=cyw
        sw=np.arange(i1,i0+L); k=(np.arange(len(sw))+1)/(len(sw)+1); e=k*k*(3-2*k); ms=sw%L
        for ch,c0,c1 in((o_+2,cz[-1],cz[0]),(o_,cx[-1],cx[0]),(o_+1,cy[-1],cy[0]),(o_+3,cyw[-1],cyw[0])): B[ms,ch]+=c0*(1-e)+c1*e
        B[ms,o_+1]=np.maximum(B[ms,o_+1],.0); stance[s_]=((i0%L)/L,(i1-i0)/L)
    # 相位 0＝左腳著地
    k0=int(round(stance['L'][0]*L))%L; B=np.roll(B,-k0,0); stance['R']=((stance['R'][0]-stance['L'][0])%1,stance['R'][1]); 
    A2=np.r_[B,B[:1]]; n=int(round(T*FPS)); C2=resamp(A2,np.arange(n)*T/n,fps); C2=edit(C2,**o); 
    if amp: 
        for i,g_ in amp.items(): C2[:,i]=C2[:,i].mean()+(C2[:,i]-C2[:,i].mean())*g_
    pack(name,C2,fps=n/T,loop=1,v=round(float(v),3),st_={k:[round(x,3) for x in q] for k,q in stance.items()}); print('步',name,'週期%.2f 速%.2f'%(T,v),stance,'骨盆%.3f~%.3f'%(C2[:,1].min(),C2[:,1].max()),'胸傾%.0f 頭%.0f'%(C2[:,7].mean(),C2[:,10].mean()))
def act(name,src,a,b,loop=0,cal=(0,0,0),head=None,keep=0,fade=.5,mir=0,**o):
    """一次性動作或站著不動的循環。keep＝保留走位"""
    C=load(src,a,b+(fade if loop else 0),head=head,cal=cal); fps=C.fps; A=arr(C); L=int((b-a)*fps)
    if loop:
        w=min(int(fade*fps),len(A)-L); u=np.linspace(0,1,w,endpoint=False)[:,None]; u=u*u*(3-2*u); B=A[:L].copy(); B[:w]=A[L:L+w]*(1-u)+A[:w]*u; A=B
    x0,z0=A[:,0].mean() if loop else A[0,0],A[:,2].mean() if loop else A[0,2]
    for i,j in((0,2),(40,42),(47,49)): A[:,i]-=x0; A[:,j]-=z0
    lo=min(np.percentile(A[:,41],5),np.percentile(A[:,48],5)) if not o.pop('air',0) else 0
    for i in(1,41,48): A[:,i]-=lo
    for i in(41,48): A[:,i]=np.where(A[:,i]<.012,0,A[:,i])
    if loop:  # 站著：腳不要飄
        for i in(40,41,42,43,47,48,49,50): 
            if np.ptp(A[:,i])<(6 if i in(43,50) else .05): A[:,i]=A[:,i].mean() if i not in(41,48) else 0
    T=len(A)/fps; n=int(T*FPS); C2=resamp(np.r_[A,A[:1]] if loop else A,np.arange(n)/FPS if not loop else np.arange(n)*T/n,fps); C2=edit(C2,**o); pack(name,C2,fps=FPS if not loop else n/T,loop=int(loop)); print('段',name,'%.2f 秒'%T,'骨盆%.2f~%.2f'%(C2[:,1].min(),C2[:,1].max()))
def save(): json.dump(OUT,open('/home/claude/wx/web/assets/mo.json','w'),separators=(',',':')); import os; print('mo.json',os.path.getsize('/home/claude/wx/web/assets/mo.json')//1024,'KB',len(OUT),'段')
if __name__=='__main__': exec(open('/home/claude/wx/moset_list.py').read()); save()
