cd /home/claude/wx; python3 posev.py po1 "$1" "${2:-3.0,-.2,95.9,.1,-.35,96.5,44}" ${4:-boy}; python3 posev.py po2 "$1" "${3:-1.0,.6,94.2,.1,-.3,96.5,44}" ${4:-boy}; python3 -c "
from PIL import Image
L=[Image.open('/home/claude/wx/r/%s.jpg'%k) for k in('po1','po2')]; o=Image.new('RGB',(L[0].width,L[0].height*2)); [o.paste(i,(0,L[0].height*k)) for k,i in enumerate(L)]; o.save('/home/claude/wx/r/po.jpg')"
