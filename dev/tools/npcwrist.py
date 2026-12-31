"""露出來的手腕：手和手臂顏色接起來。python3 npcwrist.py WHO"""
import sys,pickle,shutil,os; import numpy as np; from PIL import Image
WHO=sys.argv[1]; HM,RT=dict(he=([.97,.95,.93],[1.02,1.05,1.07]),man=([.95,.86,.79],[1.05,1.15,1.24]))[WHO]; src=f'b/{WHO}_wb15.webp'
if not os.path.exists(src): shutil.copy(f'web/assets/{WHO}_wb.webp',src)
d=pickle.load(open(f'b/{WHO}_3.pkl','rb')); IX=d['names'].index; jp=np.array(d['jp'],float); B=[q for q in d['parts'] if q['mat']=='wear'][0]; nz=lambda v:v/np.linalg.norm(v)
if not d['extra'].get('hm'): d['extra']['skin']=[round(a*b,3) for a,b in zip(d['extra']['skin'],HM)]; d['extra']['hm']=1; pickle.dump(d,open(f'b/{WHO}_3.pkl','wb'))
im=np.asarray(Image.open(src).convert('RGB'),float)/255; Hh,Ww=im.shape[:2]; gain=np.ones((Hh,Ww,3)); RT=np.array(RT); P=np.asarray(B['P'],float); U=np.asarray(B['uv'],float); Wn=np.asarray(B['W']); TT=np.asarray(B['T'])
for s in 'RL':
    W_=jp[IX('hand'+s)]; fd=nz(jp[IX('larm'+s)]-W_); u=(P-W_)@fd; r=np.linalg.norm(P-W_-np.outer(u,fd),axis=1); ok=(Wn[:,[IX('larm'+s),IX('larmT'+s),IX('hand'+s)]].sum(1)>.5)&(u>-.02)&(u<.10)&(r<.055); T_=TT[ok[TT].all(1)]
    for t in T_:
        q=np.c_[U[t,0]%1*Ww,U[t,1]%1*Hh]
        if np.ptp(q,0).max()>260: continue
        x0,y0=np.floor(q.min(0)).astype(int)-2; x1,y1=np.ceil(q.max(0)).astype(int)+3; X_,Y_=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1)); dn=(q[1,1]-q[2,1])*(q[0,0]-q[2,0])+(q[2,0]-q[1,0])*(q[0,1]-q[2,1])
        if abs(dn)<1e-6: continue
        a=((q[1,1]-q[2,1])*(X_+.5-q[2,0])+(q[2,0]-q[1,0])*(Y_+.5-q[2,1]))/dn; b_=((q[2,1]-q[0,1])*(X_+.5-q[2,0])+(q[0,0]-q[2,0])*(Y_+.5-q[2,1]))/dn; c_=1-a-b_; md=np.minimum(np.minimum(a,b_),c_); wd=max(np.ptp(q,0).min(),1); m_=(md>-1.6/wd)&(X_>=0)&(X_<Ww)&(Y_>=0)&(Y_<Hh); uu=a*u[t[0]]+b_*u[t[1]]+c_*u[t[2]]; k_=1-np.clip((uu-.010)/.075,0,1); k_=k_*k_*(3-2*k_); g_=1+(RT-1)*k_[...,None]; yy,xx=Y_[m_],X_[m_]; gain[yy,xx]=np.maximum(gain[yy,xx],g_[m_])
Image.fromarray((np.clip(((im**2.2)*gain)**(1/2.2),0,1)*255+.5).astype('u1')).save(f'web/assets/{WHO}_wb.webp',quality=84,method=6); print(WHO,'接好',d['extra']['skin'])
