import mofbx; from moset import *; import moset
import sys
for a in sys.argv[1:]:
    ix,G,P,f=mofbx.fk_fbx(a); print(a,'格',P.shape[1],'T0 髖',P[ix['Hips'],0].round(2),'腳',P[ix['LeftFoot'],0].round(2),'第一格髖',P[ix['Hips'],1].round(2)); act(a,a,0,P.shape[1]/f-.05)
json.dump(moset.OUT,open('/home/claude/wx/web/assets/mo.json','w'))
