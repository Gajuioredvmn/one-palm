from garment import *; from cc import *; import time,sys
b=mh.hero(); jp=b['jp']; J=lambda n:jp[mh.NAMES.index(n)]; IX=mh.NAMES.index
if 'sim' in sys.argv:
    reset(sp=10,rx=520,ry=640); P,F,W,_=sub(b,'helper-tights',lambda V:V[:,1]>.70); col=mesh('col',P-vnormal(P,F)*.002,F)
    def keep(V):
        ok=(V[:,1]>.96)&(V[:,1]<1.63)
        for s in 'LR': a,e=J('uarm'+s),J('larm'+s); d=e-a; t=((V-a)@d)/(d@d); ok&=~((t>1.02)&(np.sign(V[:,0])==np.sign(a[0])))
        return ok
    P,F,W,_=sub(b,'helper-tights',keep); N=vnormal(P,F); P=smooth(P+N*.013,F,3,.5); o=obj('top',P,F,W); mod(o,'SUBSURF',levels=2,render_levels=2); P,F,W=read(o)
    Y=P[:,1]; pin=np.clip((1.155-Y)/.02,0,1)*np.clip(1,0,1); pin=np.maximum(pin,np.clip((Y-1.555)/.02,0,1)); 
    for s in 'LR': a,e=J('uarm'+s),J('larm'+s); d=e-a; t=((P-a)@d)/(d@d); pin=np.maximum(pin,np.where(np.sign(P[:,0])==np.sign(a[0]),np.clip((t-.70)/.08,0,1),0))
    drape(o,col,pin,frames=38,grow=.095,bend=.03); P,F,W=read(o); np.savez('b/hero_top.npz',P=P,T=tri(F),W=W); print('模擬好了',len(P))
