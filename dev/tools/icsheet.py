import glob,sys; from PIL import Image,ImageDraw
L=sorted(glob.glob('/home/claude/wx/ic/*.png')); L=[p for p in L if not sys.argv[1:] or any(a in p for a in sys.argv[1:])]; W=6; o=Image.new('RGB',(W*330,((len(L)+W-1)//W)*330),(38,32,28)); d=ImageDraw.Draw(o)
for i,p in enumerate(L): m=Image.open(p); m.thumbnail((320,320)); o.paste(m,((i%W)*330+5,(i//W)*330+5),m); d.text(((i%W)*330+8,(i//W)*330+8),p.split('/')[-1][:-4],fill=(255,255,0))
o.save('/home/claude/wx/r/zz.jpg')
