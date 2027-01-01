"""對照影片後新剪的動作：摔跤的架勢與下潛抱摔、貼地掃棍。python3 newclips.py"""
from clipedit import *
sm=lambda a,b,x: (lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def bump(t,a,b,c,e): return sm(a,b,t)*(1-sm(c,e,t))
d=json.load(open(F)); RT,SP,HD,HL,HR,FL,FR=0,6,9,16,28,40,47
# 摔跤的站法：兩腳拉開、膝蓋彎、背打直往前傾，兩隻手在前面一高一低，重心左右換
A,f,c=rd(d,'f_bash'); b=A[0].copy(); n=96; t=np.arange(n)/30; w=2*np.pi*t/3.2; B=np.tile(b,(n,1)); B[:,0]+=.06*np.sin(w); B[:,1]+=-.075+.018*np.cos(2*w); B[:,3]+=5*np.sin(w+.6); B[:,5]+=3*np.sin(w); B[:,HL]+=.02*np.sin(w); B[:,HL+1]+=-.06+.05*np.sin(w+1); B[:,HL+2]+=.03*np.cos(w); B[:,HR+1]+=-.12+.05*np.sin(w+3.6); B[:,HR+2]+=.03*np.cos(w+2.5)
wr(d,'w_idle',B,30,loop=1)
# 下潛抱摔：降重心、前腳大步切進去、上身挺著、兩手往前抄腰，扣緊，往上一拔再甩出去
B=A.copy(); t=np.arange(len(B))/f; k=bump(t,.28,.72,1.15,1.7); g=sm(.80,.98,t)*(1-sm(1.25,1.7,t)); up=bump(t,.98,1.22,1.35,1.8)
B[:,1]+=-.10*bump(t,.15,.60,.92,1.25)+.10*up; B[:,4]+=-6*k; B[:,SP+1]+=-6*k-12*up; B[:,3]+=(-1*(B[:,3]))*k*.75+38*up
for o,s in((HL,1),(HR,-1)):
    tgt=np.stack([s*(.22-.13*g),-.12+.02*g+.20*up,.56-.14*g],1); B[:,o:o+3]=B[:,o:o+3]*(1-k[:,None])+tgt*k[:,None]
wr(d,'w_shoot',B,f,like=c)
# 貼地掃棍：坐低、上身壓下去、棍子橫著貼地掃一圈
A,f,c=rd(d,'l_sweep'); B=A.copy(); t=np.arange(len(B))/f; k=bump(t,.10,.55,1.15,1.75); B[:,1]=B[:,1]*(1-.36*k); B[:,4]+=9*k; B[:,SP+1]+=16*k; B[:,HD+1]-=14*k; B[:,HL+1]-=.24*k; B[:,HR+1]-=.24*k
wr(d,'l_low2',B,f,like=c)
json.dump(d,open(F,'w'),separators=(',',':')); print(len(d))
