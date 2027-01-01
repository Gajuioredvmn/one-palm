cd /home/claude/wx; # 兩個人一起：老賴掛著、阿掌拉
J="const l=E.pw.lai; l.show(true); l.take(null); l.look=null; document.body.dataset.m='cine'; BP.rig(l,A,0,L_); l.solve(-1); p.pz.grab=l; p.solve(-1); p.solve(-1); p.C.cloth.reset(); l.C.cloth.reset();"
for i in 1 2 3; do H=.05; case $i in 1) V="2.6,.35,95.2,.05,.05,96.6,46";; 2) V="-.9,1.3,94.9,.05,-.05,96.6,46";; 3) V=".85,.75,95.7,.0,'$H',96.4,34";; esac
SZ=420,460 python3 posev.py q$i BP.PULL "$V" boy "const L_=BP.DANG; $J"; mv r/q$i.jpg r/qa$i.jpg; if [ $i = 3 ]; then V=".85,1.2,95.9,.0,.60,96.7,34"; fi; SZ=420,460 python3 posev.py q$i BP.PULL2 "$V" boy "const L_=BP.DANG2; $J"; done
python3 -c "
from PIL import Image
o=Image.new('RGB',(1260,920)); [o.paste(Image.open('/home/claude/wx/r/%s%d.jpg'%(k,i)),(420*(i-1),460*j)) for j,k in enumerate(('qa','q')) for i in (1,2,3)]; o.save('/home/claude/wx/r/po.jpg')"
