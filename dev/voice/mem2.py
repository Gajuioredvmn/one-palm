import os
def A(t): print('@@',t,[l.split()[1] for l in open('/proc/self/status') if l.startswith(('RssAnon','RssFile'))],flush=True)
from tts import *
A('import')
import voxcpm.model.voxcpm2 as V
o=V.VoxCPM2Model.__init__
def ii(self,*a,**k): A('before init'); o(self,*a,**k); A('after init')
V.VoxCPM2Model.__init__=ii
m=load(); A('loaded')
T=m.tts_model; import collections; S=collections.Counter(); 
for n,p in list(T.named_parameters())+list(T.named_buffers()): S[n.split('.')[0]+' '+str(p.dtype)]+=p.numel()*p.element_size()/1e6
print('@@',{k:round(v) for k,v in S.items()})
for n in ('base_lm','residual_lm'):
    c=getattr(T,n).kv_cache; print('@@',n,[ (k,round(v.numel()*v.element_size()/1e6),v.dtype) for k,v in vars(c).items() if torch.is_tensor(v)])
