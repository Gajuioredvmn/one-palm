"""全部動作打包：步態（真人）＋打鬥、反應、生活動作"""
import mofbx, moset; from moset import *; from concurrent.futures import ProcessPoolExecutor
LOOP='h_guard h_guard2 h_rest f_guard f_guard2 f_guard3 f_hip d_idle l_guard l_guard2 l_scared l_brag n_talk1 n_talk2 n_talk3 n_talk4 n_angry n_plead n_wipe n_sweep n_sit n_sit2 n_squat n_chop n_draw n_beard n_look r_dizzy c_sit l_eat'.split()
ALL=[l.split('|')[0] for l in open('mm/all.txt') if '|' in l]
def one(n):
    moset.OUT.clear(); ix,G,P,f=mofbx.fk_fbx(n); T=P.shape[1]/f; lp=n in LOOP
    try: act(n,n,0,T-.05-(.62 if lp else 0),loop=int(lp),fade=.6,air=1 if n in('h_drop','h_djump','f_leap','r_fly','l_vault','h_run') else 0); return dict(moset.OUT)
    except Exception as e: import traceback; print('!!',n,e); traceback.print_exc(); return {}
if __name__=='__main__':
    exec(open('moset_list.py').read()); K=dict(moset.OUT)
    with ProcessPoolExecutor(2) as ex:
        for r in ex.map(one,ALL,chunksize=4): K.update(r)
    moset.OUT.clear(); act('b_idle','l_cheer',2.70,3.35,loop=1,fade=.5); act('b_idle2','l_scratch',3.05,3.45,loop=1,fade=.45) if 0 else None; K.update(moset.OUT); moset.OUT.clear(); moset.OUT.update(K); save()
