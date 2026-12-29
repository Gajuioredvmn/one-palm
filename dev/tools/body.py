import bpy,numpy as np,json,sys,math
from mathutils import Vector as V
exec(open('headsheet.py').read().split("bpy.ops.wm.read_factory_settings")[0].replace("names=sys.argv[1]","names='j1'").split("def head")[0].replace("S=int(sys.argv[3]); SP=int(sys.argv[4]); angs=[float(a) for a in sys.argv[5].split(',')]","").replace("out=sys.argv[2];",""))
