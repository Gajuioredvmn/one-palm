#!/bin/bash
# shk.sh kf|bf out
cd /home/claude/wx; for i in 0 1 2 3; do ./film.sh /tmp/$1$i.json $([ $i -gt 0 -o -n "$3" ] && echo 1) | grep "'x'\|e': '"; done; python3 -c "
from PIL import Image
L=[Image.open(f'/home/claude/wx/r/$1{i}.jpg') for i in range(4)]; W=Image.new('RGB',(1920,480)); [W.paste(m,(i*480,0)) for i,m in enumerate(L)]; W.save('/home/claude/wx/r/$2.jpg')"
