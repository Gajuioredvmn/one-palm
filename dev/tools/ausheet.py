"""把稽核拍到的照片排出來：python3 ausheet.py 起點 關鍵字 out [最多]"""
import sys,json,io,base64; from PIL import Image,ImageDraw,ImageFont
st,kw,out=sys.argv[1:4]; N=int(sys.argv[4]) if len(sys.argv)>4 else 24; F=ImageFont.truetype('/home/claude/fonts/wk.ttf',12); L=[]; S={}
for names,d in json.load(open(f'r/au{st}.json')):
    n=[x for x in names if kw in x]
    if n:
        k=n[0].rsplit(' ',1)[0]; S[k]=(n[0],d)
for k,(n,d) in list(S.items())[:N]:
    im=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB').resize((300,560)); D=ImageDraw.Draw(im); D.rectangle((0,0,300,30),fill=(0,0,0)); D.text((3,1),n[:26],fill=(255,255,0),font=F); D.text((3,15),n[26:],fill=(255,255,0),font=F); L.append(im)
c=8; o=Image.new('RGB',(300*c,560*((len(L)+c-1)//c or 1))); [o.paste(im,((i%c)*300,(i//c)*560)) for i,im in enumerate(L)]; o.thumbnail((2300,2300)); o.save(out); print(len(L))
