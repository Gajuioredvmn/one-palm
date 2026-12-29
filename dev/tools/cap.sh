# cap.sh st out "steps" cols [scale8]
cd /home/claude/wx; timeout 590 python3 play.py $1 r/$2.png "$3" ${4:-8} 2>&1 | grep -v agent | grep -v 404 | grep -v "^ .*'st'" | tail -60
python3 -c "
from PIL import Image
i=Image.open('/home/claude/wx/r/$2.png'); print(i.size); k=${5:-5}; i.resize((i.width*k//8,i.height*k//8)).save('/home/claude/wx/r/$2s.jpg',quality=88)"
