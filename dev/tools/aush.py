"""audit 的照片排成一張：python3 aush.py 起點"""
import json,sys,base64,io; from PIL import Image,ImageDraw,ImageFont
st=sys.argv[1]; d=json.load(open(f'r/au{st}.json')); f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',13) if __import__('os').path.exists('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc') else ImageFont.load_default(); L=[]
for n,u in d:
    i=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB'); i.thumbnail((400,400)); o=Image.new('RGB',(i.width,i.height+50)); o.paste(i,(0,0)); D=ImageDraw.Draw(o); [D.text((2,i.height+1+k*15),t[4:32],font=f,fill=(255,230,120)) for k,t in enumerate(n[:3])]; L.append(o)
c=9; w,h=L[0].size; r=(len(L)+c-1)//c; S=Image.new('RGB',(w*c,h*r)); [S.paste(i,((k%c)*w,(k//c)*h)) for k,i in enumerate(L)]; S.save(f'r/aus{st}.jpg',quality=88); print(S.size,len(L))
