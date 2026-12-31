"""把劇本用到的站姿、講話、走路換成真人動作（合成：腳和身體用站著的人，手用講話的人、幅度縮小）"""
import json,base64,os,shutil,numpy as np
F='web/assets/mo.json'; d=json.load(open(F)); b0=json.load(open('b/mo.bak_1810.json'))
def A(n,D=None): q=(D or d)[n]; a=np.frombuffer(base64.b64decode(q['d']),'<u2').reshape(-1,len(q['lo'])); return a*np.array(q['st'])+np.array(q['lo']),q['fps']
def put(name,a,fps,**k): lo=a.min(0); st=np.maximum((a.max(0)-lo)/65535,1e-9); q=np.round((a-lo)/st).astype('<u2'); d[name]=dict(fps=fps,lo=[round(float(x),6) for x in lo],st=[float('%.4g'%x) for x in st],d=base64.b64encode(q.tobytes()).decode(),**k)
def at(a,t): n=len(a); t=np.asarray(t)%n; i=np.floor(t).astype(int)%n; u=(t-np.floor(t))[:,None]; return a[i]*(1-u)+a[(i+1)%n]*u
N3=lambda v:v/np.maximum(np.linalg.norm(v,axis=1,keepdims=True),1e-6)
def hand(b,g,k):   # b 站著的手、g 講話的手，k 幅度
    o=b*(1-k)+g*k
    for i in(3,6,9): o[:,i:i+3]=N3(o[:,i:i+3])
    return o
def comp(name,base,gest,kL,kR,ks=.5,kh=.6,D=None,sp=0,hd=0,dur=None):
    a,fa=A(base); g,fg=A(gest,D); T=len(g)/fg if dur is None else dur; n=int(round(T*15)); t=np.arange(n)/n; G=at(g,t*len(g)); m=max(1,round(T/(len(a)/fa))); B=at(a,t*len(a)*m) if T>2 else at(a,t*len(a)); o=B.copy()
    o[:,16:28]=hand(B[:,16:28],G[:,16:28],kL); o[:,28:40]=hand(B[:,28:40],G[:,28:40],kR); o[:,12:16]=B[:,12:16]+(G[:,12:16]-B[:,12:16])*np.array([kL,kL,kR,kR])*.8
    gm=G-G.mean(0); o[:,6:9]=B[:,6:9]+gm[:,6:9]*ks; o[:,9:12]=B[:,9:12]+gm[:,9:12]*kh; o[:,7]+=sp; o[:,10]+=hd; put(name,o,n/T,loop=1)
comp('n_talk1','i_side','c_talk',.55,.62); comp('n_talk2','i_plain','c_tell',.45,.58); comp('n_talk3','i_akimbo','c_argue',.0,.62); comp('n_talk4','i_back','c_point',.0,.52,sp=8,hd=-5)
comp('n_beard','i_back','n_beard',.0,1.,ks=.2,D=b0); comp('n_look','c_listen','c_listen',1,1,ks=0,kh=.3); comp('i_chief','i_back','i_back',1,1,ks=0,kh=0,sp=9,hd=-6)
comp('c_lai','i_strut','c_tell',.72,.78,ks=.7,kh=.8,hd=10); comp('i_strut','i_strut','i_strut',1,1,ks=0,kh=0,hd=11)
def cp(a,b,**k): d[a]={**d[b],**k}
cp('b_idle','i_plain'); cp('w_boy','v_proud'); cp('w_plain','v_plain'); cp('w_ease','v_side'); cp('w_old','v_back'); cp('w_macho','v_heavy'); cp('w_cool','v_strut'); cp('w_strong','v_proud'); cp('w_bounce','v_elated')
for k in ['i_monk','v_monk','i_drunk','u_heavy','u_angry','i_bent','i_sad','v_sad','v_drunk','v_old','v_angry','v_akimbo']: d.pop(k,None)
json.dump(d,open(F,'w'),separators=(',',':')); print(len(d),os.path.getsize(F)//1024,'KB')
