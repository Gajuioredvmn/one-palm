"""python3 cam.py out 'js' 'x,h,z,tx,th,tz,f' n gap [each] [size]：座標相對棧道（x 離路中心、h 離橋面）"""
import sys,json,subprocess
o,js,c=sys.argv[1:4]; n=int(sys.argv[4]) if len(sys.argv)>4 else 1; gap=float(sys.argv[5]) if len(sys.argv)>5 else .3; each=sys.argv[6] if len(sys.argv)>6 else ''; sz=[int(v) for v in (sys.argv[7] if len(sys.argv)>7 else '360,640').split(',')]
v=c.split(','); cam="[ST_.cx(%s)+(%s),QQ.groundH(ST_.cx(85),85)+(%s),%s,ST_.cx(%s)+(%s),QQ.groundH(ST_.cx(85),85)+(%s),%s,%s]"%(v[2],v[0],v[1],v[2],v[5],v[3],v[4],v[5],v[6]) if c!='game' else 'game'
json.dump(dict(js=js,cam=cam,n=n,gap=gap,each=each,out='r/%s.jpg'%o,cols=min(n,int(sys.argv[8]) if len(sys.argv)>8 else 8),size=sz),open('/tmp/a.json','w'))
print(subprocess.run(['timeout','290','python3','fs.py','@/tmp/a.json'],capture_output=True,text=True).stdout)
