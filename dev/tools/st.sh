# st.sh out a b c…：把 r/*.png 上下接起來
python3 - "$@" <<'P'
import sys
from PIL import Image
L=[Image.open(f'/home/claude/wx/r/{k}.png').convert('RGB') for k in sys.argv[2:]]; o=Image.new('RGB',(max(i.width for i in L),sum(i.height for i in L))); y=0
for i in L: o.paste(i,(0,y)); y+=i.height
o.save(sys.argv[1],quality=88)
P
