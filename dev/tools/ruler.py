import subprocess,sys; from PIL import Image,ImageDraw
n=sys.argv[1]; subprocess.run(['python3','pkg.py',n,f'/tmp/ru_{n}.jpg','0,90,180,270'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
