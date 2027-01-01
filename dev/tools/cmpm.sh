cd /home/claude/wx; timeout 250 /usr/local/bin/python3 body.py r/body5.jpg boy 2>&1 | grep Error; /usr/local/bin/python3 -c "
from PIL import Image
a=Image.open('/tmp/meshy_boy.jpg'); b=Image.open('r/body5.jpg'); a=a.resize((b.width,int(a.height*b.width/a.width))); c=Image.new('RGB',(b.width,a.height+b.height)); c.paste(a,(0,0)); c.paste(b,(0,a.height)); c.save('/tmp/cmp5.jpg')"
