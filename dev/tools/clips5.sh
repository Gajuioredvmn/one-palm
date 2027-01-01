cd /home/claude/wx; python3 clipv.py c1 boy j_leap 0 .63 9 90 3.4; python3 clipv.py c2 boy j_hang 0 3.3 12 90 3.2; python3 clipv.py c3 boy j_climb 0.2 3.6 12 90 3.2; python3 clipv.py c4 boy j_heave 0 4.2 12 60 3.2; python3 clipv.py c5 boy k_roll 0 1.2 10 90 3.2; python3 - <<'P'
from PIL import Image
L=[Image.open(f'/home/claude/wx/r/c{i}.jpg') for i in range(1,6)]; W=max(i.width for i in L); H=sum(i.height for i in L); o=Image.new('RGB',(W,H)); y=0
for i in L: o.paste(i,(0,y)); y+=i.height
o.save('/home/claude/wx/r/c.jpg',quality=88)
P
