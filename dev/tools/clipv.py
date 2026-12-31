"""python3 clipv.py out who clip t0 t1 n [ang] [dist] [js]：側面看一段動作（在空地上）"""
import sys,json,subprocess
o,who,cl,t0,t1,n=sys.argv[1:7]; t0,t1,n=float(t0),float(t1),int(n); ang=float(sys.argv[7]) if len(sys.argv)>7 else 90; D=float(sys.argv[8]) if len(sys.argv)>8 else 3.2; js=sys.argv[9] if len(sys.argv)>9 else ''; z=float(__import__('os').environ.get('Z','70'))
gap=(t1-t0)/max(1,n-1)
J="for(const k in E.pw) E.pw[k].show(k==='%s'); const p=E.pw['%s']; p.look=null; p.fxA=null; p.ghost=true; const O=[ST_.cx(%g),0,%g]; p.put(O,0); %s; p.play('%s',{t:%g,k:0,yaw:0,rate:1,to:99}); window.O0=[...p.O.p]; tick(1/240);"%(who,who,z,z,js,cl,t0)
cam="(()=>{const q=E.pw['%s'].pelvis(),a=%g*Math.PI/180; return [q[0]+Math.sin(a)*%g,QQ.groundH(q[0],q[2])+1.15,q[2]+Math.cos(a)*%g,q[0],QQ.groundH(q[0],q[2])+.85,q[2],46]})()"%(who,ang,D,D)
json.dump(dict(js=J,cam=cam,n=n,gap=gap,out='r/%s.jpg'%o,cols=min(n,12),size=[220,330]),open('/tmp/a.json','w'))
print(subprocess.run(['timeout','290','python3','fs.py','@/tmp/a.json'],capture_output=True,text=True).stdout)
