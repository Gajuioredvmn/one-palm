from nref import *; import json,re
ALL=json.load(open('script.json')); O=[o for o in ALL if o['w']=='旁白']; os.makedirs('ncand',exist_ok=True); FN='ncand/m.json'; M=json.load(open(FN)) if os.path.exists(FN) else {}
def trim(w,sr):
    e=np.convolve(np.abs(w),np.ones(480)/480,'same'); k=np.where(e>max(.003,e.max()*.025))[0]; return w[max(0,k[0]-int(.03*sr)):min(len(w),k[-1]+int(.18*sr))] if len(k) else w
X=[(o,'nref/2_1.wav',f"(平静、缓慢、低沉，像纪录片旁白，没有情绪起伏){o['say']}",4,8) for o in O]
OLD=[o for o in ALL if o['w']=='老人' and o['t'].startswith('要看')]; HE=[o for o in ALL if o['say'].startswith('五担')]
X+=[(o,'ref/老人_1.wav',f"({o['sty']}){o['say']}",4,8) for o in OLD]+[(o,'ref/何嫂_1.wav',f"({o['sty']}){o['say']}",4,8) for o in HE]
for n,(o,r,tx,K,_) in enumerate(X):
    L=len(re.sub(r'[^\u4e00-\u9fff]','',o['say'])); ok=0
    for k in range(1,K+1):
        f=f"ncand/{o['id']}_{k}.wav"
        if os.path.exists(f) and f in M: ok+=M[f][0]<1; 
        else:
            w,sr,t=gen(m,tx,seed=3000*k+n,ref=r,steps=10,cfg=1.8 if o['w']=='旁白' else 2.0,retry_badcase=False,max_len=max(60,int(L*8+45))); w=trim(w,sr); sf.write(f,w,sr); p,q,s=st(w,sr); d=len(w)/sr; c=L/d; np_=len(re.findall('[，。！？]',o['say'][:-1])); c2=L/max(.3,d-.35*np_-.2)
            bad=(max(0,q-6)*.35+max(0,s-3)*.4+max(0,p-104)*.08+max(0,72-p)*.1+max(0,c2-4.9)*.9+max(0,2.2-c)*1.0) if o['w']=='旁白' else 0; M[f]=[round(bad,2),round(float(p)),round(float(q),1),round(float(s),1),round(d,2),round(c2,1)]; json.dump(M,open(FN,'w')); ok+=bad<1; print(n,k,o['say'][:14],M[f],flush=True)
        if ok>=1 and o['w']=='旁白': break
    if n%12==11: slim()
print('全部完',flush=True)
