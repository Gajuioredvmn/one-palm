"""稽核照片：python3 aupic.py st 關鍵字 [張數] → r/aup.jpg"""
import sys,json,base64,io; from PIL import Image,ImageDraw,ImageFont
st,key=sys.argv[1:3]; n=int(sys.argv[3]) if len(sys.argv)>3 else 8; D=json.load(open(f'r/au{st}.json')); F=ImageFont.truetype('/home/claude/fonts/wk.ttf',13); L=[]
for k,d in D:
    t=' / '.join(k) if isinstance(k,list) else str(k)
    if any(q in t for q in key.split('|')): im=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB').resize((300,560)); dr=ImageDraw.Draw(im); dr.rectangle([0,0,300,16],fill=0); dr.text((2,1),t[:26],fill=(255,240,0),font=F); L.append(im)
print(len(L)); L=L[:n]; W=Image.new('RGB',(300*min(8,len(L)),560*((len(L)+7)//8))); [W.paste(x,(300*(i%8),560*(i//8))) for i,x in enumerate(L)]; W.save('r/aup.jpg',quality=88)
