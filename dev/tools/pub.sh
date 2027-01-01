set -e; cd /home/claude/wx; python3 font.py >/dev/null 2>&1; rm -rf dist; mkdir -p dist/assets
npx esbuild js/game.js --bundle --minify --format=iife --target=es2020 --outfile=dist/game.js --log-level=warning; cp web/game.html dist/index.html; cp web/app.json dist/
python3 - <<'P'
import json,os,shutil,glob
A='web/assets/'; L=set('cookie.webp hair.webp lit_c.webp lit_n.webp noise.webp r_bark.webp r_leaf.webp r_moss.webp r_rock.webp r_rockn.webp r_stone.webp r_stonen.webp r_veg.webp spray.webp t0.webp t1.webp t2.webp t3.webp t4.webp t5.webp t6.webp t7.webp m_boss.mp3 m_fight.mp3 m_main.mp3 m_mount.mp3 m_old.mp3 m_vil.mp3 voice.json v_straw.webp v_mud.webp v_wood.webp v_sack.webp'.split()); L|={os.path.basename(f) for f in glob.glob(A+'voice[0-9]*.mp3')}
for c in 'boy lai he chief man woman kid master t1 t2 t3 f2 f3 g1 g2 g3 g4'.split(): L|={os.path.basename(f) for f in glob.glob(A+c+'_*')+[A+c+'.json']}
L|={'boku.woff2','kai.woff2','num.woff2','ttl.png','icon180.png','icon512.png','skull.json','music.json','mo.json'}
L={f for f in L if os.path.exists(A+f) and not f.endswith('.bin')}
for f in sorted(L): shutil.copy(A+f,'dist/assets/'+f)
shutil.copytree(A+'ui','dist/assets/ui'); shutil.copytree(A+'ink','dist/assets/ink')
print(len(L),'個檔',round(sum(os.path.getsize(A+f) for f in L)/1e6,1),'MB')
P
ls -la dist | tail -3
