"""動作資料的單格尖刺：python3 spike.py [fix]"""
import json,base64,numpy as np,sys,re,glob
F='web/assets/mo.json'; m=json.load(open(F)); src=''.join(open(f).read() for f in glob.glob('js/*.js') if 'bak' not in f and '/t_' not in f and f not in('js/main.js','js/act.js','js/ui.js'))
NM=['rx','ry','rz','ryaw','rp','rr','s0','s1','s2','h0','h1','h2','c0','c1','c2','c3']+[h+x for h in('HL','HR') for x in('x','y','z','fx','fy','fz','nx','ny','nz','ex','ey','ez')]+[f+x for f in('FL','FR') for x in('x','y','z','yaw','pit','toe','kn')]
def lim(j):
    if j<3: return .045
    if j<6: return 13
    if j<16: return 14
    if j<40: return .075 if (j-16)%12<3 else .6
    return .07 if (j-40)%7<3 else 26
fix=len(sys.argv)>1
for k in sorted(m):
    c=m[k]; st=np.array(c['st']); lo=np.array(c['lo']); q=np.frombuffer(base64.b64decode(c['d']),'<u2').reshape(-1,54).astype(float); a=q*st+lo; n=len(a); out=[]; used=f"'{k}'" in src
    if n<7: continue
    b=a.copy()
    for j in range(54):
        x=a[:,j]; md=np.array([np.median(x[max(0,i-2):i+3]) for i in range(n)]); bad=np.abs(x-md)>lim(j)
        # 只修真的突出去又回來的（前後兩格彼此接近）
        for i in np.where(bad)[0]:
            L=i-1; R=i+1
            while L>0 and bad[L]: L-=1
            while R<n-1 and bad[R]: R+=1
            if 0<=L and R<n and R-L<=4 and L>=0 and R<=n-1 and i not in(0,n-1) and abs(x[L]-x[R])<lim(j)*1.5: b[i,j]=x[L]+(x[R]-x[L])*(i-L)/(R-L); out.append(f'{NM[j]}@{i}:{x[i]-b[i,j]:.2f}')
    if out: print(k,'用到' if used else '沒用',n,' '.join(out[:14]),len(out))
    if fix and out:
        lo2=np.minimum(lo,b.min(0)); q2=np.clip(np.round((b-lo)/np.where(st>0,st,1)),0,65535).astype('<u2'); c['d']=base64.b64encode(q2.tobytes()).decode()
if fix: json.dump(m,open(F,'w'),separators=(',',':')); print('寫回')
