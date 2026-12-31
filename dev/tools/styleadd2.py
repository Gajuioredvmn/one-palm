"""CMU 真人對話、笑、坐 → 循環；再把劇本裡原本用文字生成的站姿、走路換成真人的"""
import mofbx, moset, mo, json, base64, os, sys; from moset import *; from styleadd import idle as _i, fk_st
mo.CL[:]=[0,0]
def pick(name,src,a,b,lo,hi,fps=15,loop=1,**o):
    C=load(src,a,b,head='mean'); A=arr(C); f=int(round(C.fps)); s=max(1,f//30); A=A[::s]; g=C.fps/s; n=len(A)
    if not loop: moset.FPS=30; act(name,src,a,b,loop=0,head='mean',**o); return
    W=np.r_[np.ones(3)*3,np.ones(3)*.02,np.ones(3)*.03,np.ones(3)*.015,np.ones(4)*.01,np.tile(np.r_[np.ones(3)*3,np.ones(9)*.5],2),np.tile([4,2,4,.02,.01,.01,.005],2)]; V=np.gradient(smooth(A,5),axis=0); best=(1e9,); lo=min(lo,n/g-.6)
    for i in range(0,n-int(lo*g)-2,2):
        for j in range(i+int(lo*g),min(n-int(.5*g)-1,i+int(hi*g)),2):
            e=(((A[i]-A[j])*W)**2).sum()+(((V[i]-V[j])*W)**2).sum()*40-.01*(j-i)/g
            if e<best[0]: best=(e,i,j)
    e,i,j=best; moset.FPS=fps; act(name,src,a+i/g,a+j/g,loop=1,head='mean',fade=.5,**o); moset.FPS=30; print('   取',src,'%.1f–%.1f 差%.2f'%(a+i/g,a+j/g,e))
if __name__=='__main__':
    pick('c_listen','18_08',.4,9.4,5,8.5); pick('c_talk','19_08',10.9,17.3,4,6.2); pick('c_tell','19_08',.6,11.6,8,10.8); pick('c_point','14_24',4,20,7,12); pick('c_argue','19_11',5.8,16,5,9.5)
    pick('c_shrug','18_08',9.6,12.2,0,0,loop=0); pick('c_laugh','14_17',14.2,18.2,0,0,loop=0); pick('c_laugh2','13_14',5.6,8.6,0,0,loop=0); pick('c_sit','13_05',17.4,23.6,4,6); pick('c_sit2','14_30',2.2,6.2,2.6,3.8)
    f='/home/claude/wx/web/assets/mo.json'; d=json.load(open(f)); d.update(moset.OUT); json.dump(d,open(f,'w'),separators=(',',':')); print(len(d),os.path.getsize(f)//1024,'KB')
if __name__=='__main__':
    moset.OUT.clear(); pick('c_lol','14_17',12.4,20.6,4,7); d=json.load(open(f)); d.update(moset.OUT); json.dump(d,open(f,'w'),separators=(',',':'))
