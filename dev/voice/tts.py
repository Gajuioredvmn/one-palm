import time,sys,os,numpy as np,torch,soundfile as sf
torch.set_num_threads(int(os.environ.get('OMP_NUM_THREADS','2')))
import torch.nn as nn
# 省記憶體：不做初始化（會碰到整塊記憶體），權重直接用檔案對映
for c in (nn.Linear,nn.Embedding,nn.LayerNorm,nn.Conv1d): c.reset_parameters=lambda self:None
import voxcpm.model.voxcpm2 as V2
_init=V2.VoxCPM2Model.__init__
def init(self,*a,**k):
    a[0].max_length=1024
    d=torch.get_default_dtype(); torch.set_default_dtype(torch.bfloat16)
    try: _init(self,*a,**k)
    finally: torch.set_default_dtype(d)
V2.VoxCPM2Model.__init__=init
_l=V2.VoxCPM2Model.load_state_dict; V2.VoxCPM2Model.load_state_dict=lambda self,sd,strict=True,**k:_l(self,{k_:v for k_,v in sd.items()},strict=strict,assign=True)
from voxcpm import VoxCPM
def load():
    t=time.time(); m=VoxCPM.from_pretrained('/home/claude/tts/m/voxcpm2',load_denoiser=False,optimize=False); print('載入',round(time.time()-t),'秒',flush=True); return m
def gen(m,text,seed=1,ref=None,steps=10,cfg=2.0,**k):
    torch.manual_seed(seed); np.random.seed(seed); t=time.time(); w=m.generate(text=text,cfg_value=cfg,inference_timesteps=steps,reference_wav_path=ref,**k); return np.asarray(w),m.tts_model.sample_rate,time.time()-t
# 語言模型換成 int8（記憶體少一半，不用一直從硬碟重讀）；負責音質的那一塊維持原本精度
class QLin(nn.Module):
    def __init__(s,l):
        super().__init__(); w=l.weight.detach().float(); sc=(w.abs().amax(1)/127).clamp_min(1e-8).double(); q=torch.quantize_per_channel(w,sc,torch.zeros(w.shape[0],dtype=torch.long),0,torch.qint8); b=l.bias.detach().float() if l.bias is not None else None; s.p=torch.ops.quantized.linear_prepack(q,b); s.dt=l.weight.dtype; s.weight=torch.empty(0,dtype=l.weight.dtype); s.in_features,s.out_features=l.in_features,l.out_features
    def forward(s,x): return torch.ops.quantized.linear_dynamic(x.float(),s.p,False).to(x.dtype)
def q8(m,eng='onednn'):
    torch.backends.quantized.engine=eng; n=0; t=time.time(); T=m.tts_model
    for r in (T.base_lm,T.residual_lm):
        for mod in list(r.modules()):
            for k,c in list(mod.named_children()):
                if isinstance(c,nn.Linear): setattr(mod,k,QLin(c)); n+=1
    import gc; gc.collect(); print('int8',n,'層',round(time.time()-t),'秒',flush=True); return m

import ctypes; _lc=ctypes.CDLL('libc.so.6')
def slim(): _lc.malloc_trim(0)
