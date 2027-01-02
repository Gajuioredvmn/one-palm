// 在原動捕上補短程發勁。根骨位移是局部座標，足底目標仍使用動捕座標。
// 不覆寫腳底鎖定、手臂 IK、持械或最後的關節限位。
import { clamp, lerp, ss } from './m.js';

// 只列有實際調整的擊掌。接觸時刻由招式表傳入，不另設時間表。
const compact = new Set(['h_inch','h_belly','h_push','h_twostep','h_stomp','h_clumsy']);
const curved = new Set(['h_side','h_turn','h_spin','h_drunk','h_duck']);
const straightHand = [.43, .052, .061, .085, .12, 0];
const softHand = [.39, .22, .28, .36, .44, .035];
const cupHand = [.37, .095, .12, .16, .21, .06];

export function shapeStrike(p, tracks, fx) {
  const m = p.m;
  if (!m) return;
  if(m.n==='o_slip' || m.bridge) ironBridge(tracks,m,fx);
  if(m.n==='o_lean'){
    const t=m.t, plant=ss(.286,.415,t)*(1-ss(.62,.88,t)), drive=ss(.395,.5,t)*(1-ss(.52,.86,t));
    const foot=tracks.ftR[0].v;
    foot[1]=lerp(foot[1],0,plant);foot[2]=lerp(foot[2],.725,plant);
    foot[4]=lerp(foot[4],0,plant);
    tracks.root[0].v[1]-=.038*(plant-drive);
    tracks.spine[0].v[1]+=4*drive;
    // 收頷，頭錯開來人的肩線，留出帽沿的空間。
    tracks.head[0].v[0]-=17*plant;
    tracks.head[0].v[1]+=16*plant+13*drive;
    tracks.head[0].v[2]-=13*plant;
  }
  if(m.edgeDrop){
    // 先定刀路。以屈膝帶低全身，連刀帶腕一起走，不追已經閃開的頭。
    const {tc,depth}=m.edgeDrop;
    tracks.root[0].v[1]-=depth*ss(tc-.28,tc-.032,m.t)*(1-ss(tc+.069,tc+.34,m.t));
  }
  if(m.bind){
    const k=m.bind.load||0;
    tracks.root[0].v[1]-=.024*k;
    tracks.spine[0].v[1]+=4*k;
    if(tracks.clav?.[0])tracks.clav[0].v[2]+=5*k;
  }
  if(m.cutHurt) {
    const {k,side,low}=m.cutHurt;
    // 先護住傷側，手肘放開。頭略低，視線從斗笠下回到對手身上。
    fx.sp=[side*8*k,(low?12:8)*k,side*5*k];
    const hd=fx.hd||[0,0,0];
    fx.hd=[hd[0]+side*5*k,hd[1]+11*k,hd[2]-side*6*k];
    tracks.root[0].v[1]-=.035*k;
  }
  // 斗笠客最後一掌。從負手站姿跨左步，右腳留在原處，沉身時掌根走弧線。
  if (m.n === 'o_final') {
    const t=m.t, step=ss(.88,1.39,t), sink=ss(1.17,2.10,t);
    const reach=ss(.64,1.84,t), touch=ss(1.91,2.11,t);
    const load=ss(2.42,2.54,t)*(1-ss(2.54,2.89,t)), rise=ss(2.96,3.45,t);
    const hold=1-ss(2.98,3.32,t), shift=ss(.61,.95,t)*(1-ss(1.15,1.7,t));
    // 卸勁後將重心交回原片的起身、收步與負手。
    const release=ss(3.34,4.26,t);
    const set=(key,values,w=1)=>{
      const v=tracks[key][0].v;
      w*=1-release;
      values.forEach((x,i)=>v[i]=lerp(v[i],x,w));
    };
    const left=.094*Math.sin(step*Math.PI);
    set('ftL',[.14+.025*step,left,-.09+.61*step,-9+13*step,-7*Math.sin(step*Math.PI),0,4+2*step]);
    set('ftR',[-.15,0,-.1,-6-12*sink,38*sink,0,-6*sink]);
    tracks.ftR[0].v[2]=lerp(-.10,tracks.ftR[0].v[2],ss(4.14,4.38,t));
    set('root',[-.071*shift,.975-.056*shift-.582*sink-.043*load+.105*rise+.007*(m.exhale||0),
      -.012+.049*step+.06*sink+.024*load, -3+13*sink, -5+54*sink+5*load-22*rise, 8*sink-3*rise]);
    set('spine',[-3+15*sink,11+34*sink-3*load,-2-3*sink]);
    set('head',[8-30*sink,-9-48*sink-5*ss(2.58,2.98,t)+13*rise-3*(m.exhale||0),1.5]);
    set('clav',[-4*(1-sink),1,6*sink,1+15*sink+4*load]);
    set('hL',[.14+.26*sink,-.43,-.115-.15*sink,-.43+.86*sink,-.88,-.19,-.32,.05,-.94,.87,-.17,-.25]);
    set('hR',[-.15-.26*Math.sin(reach*Math.PI),-.43+.09*reach,-.07+.40*reach,
      .48*(1-reach),-.82,.56*reach-.13,.24+.64*reach,.1,-.94+.58*reach,-.83,-.32,-.39],1-ss(1.28,2.12,t));
    set('fL',softHand);
    const resting=[.37,.038,.045,.045,.048,.04];
    set('fR',softHand.map((v,i)=>lerp(v,resting[i],ss(1.36,2.06,t)*hold)));
    const w=ss(1.31,1.92,t)*hold;
    if(w>0){
      const h=p.O.p, a=ss(1.29,2.11,t), sweep=ss(1.4,2.09,t);
      // 地面支撐時容許腕背伸，與下沉的重心配合。其他掌法沿用原限位。
      fx.plR={w,bend:60+13*touch,c:[h[0]-.39+.26*sweep,h[1]+.008+.81*(1-a),h[2]+.19+.46*sweep],
        n:[.63*(1-sweep),-1,-.10*(1-sweep)],f:[.1*(1-touch),-.64*(1-sweep),1],e:[-.85,.1,-.45]};
    }
    return;
  }
  if(m.n==='r_fly' && m.grounded){
    // 原片從雙足離地開始，先壓住負重腳，軀幹後折才帶起髖部。
    const t=m.t, l=tracks.ftL[0].v,r=tracks.ftR[0].v;
    const plant=1-ss(.145,.48,t), sink=1-ss(.15,.54,t);
    const dy=Math.max(0,Math.min(l[1],r[1]))*plant;
    tracks.root[0].v[1]-=dy+.058*sink;
    l[1]-=dy; r[1]-=dy;
    tracks.spine[0].v[1]-=7*sink;
  }
  // 武器的最後一段交給原刀路；蓄勢與回收才表現重量、受創和失衡。
  if (m.loadStep && p.w && m.n!=='f_kick') {
    const {start,tc,heavy,tired}=m.loadStep;
    const phase=clamp((m.t-start)/Math.max(.01,tc-start));
    const plant=ss(.04,.39,phase)*(1-ss(.47,.8,phase));
    const breath=ss(.05,.25,m.t-tc)*(1-ss(.25,.57,m.t-tc));
    tracks.root[0].v[1]-=(heavy?.043:.015)*plant+.024*tired*breath;
    tracks.spine[0].v[1]+=(heavy?3:1)*plant+3*tired*breath;
  }
  if (m.n === 'f_kick') return frontKick(tracks, m.t, p.r.kl || 1, m.kickLift || 0, m.withdraw);
  if (!p.w && (p.k === 'boy' || p.k === 'old') && tracks.fR && !p.ovr && !p.tied) {
    // 格擋用掌根迎腕，指節留彎；待勢時虎口不握死。
    const w = fx.plR?.w;
    if (!m.strike && (w || m.n === 'h_guard')) {
      const form = w ? cupHand : softHand;
      tracks.fR = [{t:0, v:tracks.fR[0].v.map((v,i)=>lerp(v,form[i],w || .9))}];
    }
  }
  const strike = m.strike;
  if (!strike || p.w || m.n !== strike.n || !tracks.fR) return;
  const x = m.t - strike.tc;
  if (x < -.40 || x > .36) return;
  if (m.novice) {
    // 生手先收肘沉身，發完勁再把肩找回來。保留命中前後的定位和足底。
    const reset=ss(.08,.20,x)*(1-ss(.20,.35,x));
    const set=ss(-.38,-.29,x)*(1-ss(-.24,-.095,x));
    tracks.spine[0].v[0]+=m.novice*(4.2*set-3.6*reset);
    tracks.root[0].v[1]-=m.novice*(.019*set+.012*reset);
  }
  if (m.effort) {
    const brace=m.effort*ss(-.38,-.25,x)*(1-ss(-.23,-.07,x));
    const recover=m.effort*ss(.06,.2,x)*(1-ss(.2,.36,x));
    tracks.root[0].v[1]-=.022*brace+.017*recover;
    tracks.spine[0].v[1]+=3.1*brace+2.6*recover;
  }
  const short = compact.has(m.n), round = curved.has(m.n), up = m.n === 'h_chin';
  const wind = ss(-.40, -.19, x) * (1 - ss(-.17, -.035, x));
  const drive = ss(-.18, -.015, x) * (1 - ss(.04, .34, x));
  const hand = ss(-.215, -.03, x) * (1 - ss(.06, .32, x));
  const root = tracks.root[0].v, spine = tracks.spine[0].v;
  // 先沉胯，再送腰。轉身掌原片已有大幅轉體，不累加扭腰。
  const sink = (short ? .034 : .016) * wind;
  root[1] -= sink + (up ? -.013 : .008) * drive;
  root[2] += (short ? .026 : .013) * (drive - wind);
  if(m.pressBack){
    // 切到背門後以腰送肩，腳底留在落腳處，掌根先到。
    root[2]+=.022*drive;
    spine[1]+=3.8*drive;
  }
  if (!round) {
    root[3] += 3.0 * (drive - wind);
    spine[0] += 3.5 * (hand - wind);
    spine[1] += (up ? -1.8 : 1.5) * hand;
  }
  // 送掌最後才豎腕、拇指內扣。回抽時由小指側先鬆開。
  const fingers = tracks.fR[0].v, form = up || round ? cupHand : straightHand;
  tracks.fR = [{t:0, v:fingers.map((v,i) => lerp(lerp(v,softHand[i],wind),form[i],hand))}];
}

// 原片是高踢，腳在判定後還會升高約七十公分。改成提膝、蹬出、屈膝回收、落步。
// 在足部軌跡上改，預算觸點與遊戲播放走同一套解算。支撐腳保留地面支點。
const kickKeys = [
  // 時間，左右，高度，進深，腳尖俯仰
  [.76,-.26,.16,.27,78], [.86,-.23,.54,.88,17], [.95,-.18,.84,1.40,-38],
  [1.06,-.14,.891,1.79,-65], [1.11,-.14,.882,1.78,-65],
  [1.25,-.17,.77,1.39,-32], [1.38,-.20,.41,1.38,4], [1.55,-.23,.065,1.58,12]
];
function frontKick(T, t, scale, lift, withdraw) {
  // 對方伏地時，落腳向持刀側讓出空間，避開他的頭部。
  if (withdraw && t > 1.21) T.ftR[0].v[0] -= .14 * ss(1.21,1.52,t);
  if (t <= .76 || t >= 1.55) return;
  const w = ss(.76, .87, t) * (1 - ss(1.34, 1.55, t));
  let j = 1;
  while (t > kickKeys[j][0]) j++;
  const a = kickKeys[j-1], b = kickKeys[j];
  const u = clamp((t-a[0])/(b[0]-a[0]));
  const foot = T.ftR[0].v, base = T.ftL[0].v;
  // 每一段的斜率接續，伸到最遠時只短停一次。
  for (const i of [1,2,3,4]) {
    const prev = kickKeys[Math.max(0,j-2)], next = kickKeys[Math.min(kickKeys.length-1,j+1)];
    const tangent = (a,b,c) => (b[i]-a[i])*(c[i]-b[i]) > 0 ? (c[i]-a[i])/(c[0]-a[0]) : 0;
    const v = lerp(a[i],b[i],u*u*(3-2*u)) + (b[0]-a[0])*u*(1-u)*
      ((1-u)*tangent(prev,a,b)-u*tangent(a,b,next));
    const k = i === 4 ? 4 : i-1;
    foot[k] = lerp(foot[k], i === 4 ? v : v*scale, w);
  }
  // 只改抬起的腳，支撐腿不能隨對手的身高浮起來。
  foot[1] += lift * ss(.82,1.045,t) * (1-ss(1.105,1.35,t));
  foot[3] = lerp(foot[3], 2, w);
  if (withdraw) foot[0] -= .14 * ss(1.21,1.52,t) * w;
  base[1] *= 1-w;
  T.root[0].v[1] -= .035*scale*w;
  T.spine[0].v[1] *= 1-.32*w;
}

// 鐵板橋。只移骨盆與脊柱，不移動捕捉的足部目標。先落胯再放肩，回身時頭最後起。
function ironBridge(T,m,fx) {
  const story=m.n==='o_slip', t=m.t;
  const phase=(a,b,c,d)=>ss(a,b,t)*(1-ss(c,d,t));
  const hips=story?phase(1.87,2.18,2.33,2.64):phase(.055,.31,.56,.81);
  const arch=story?phase(1.96,2.21,2.34,2.7):phase(.11,.365,.58,.84);
  const gaze=story?phase(2,2.235,2.34,2.73):phase(.13,.37,.57,.84);
  if(!hips&&!arch&&!gaze) return;
  const root=T.root[0].v, spine=T.spine[0].v, head=T.head[0].v;
  root[1]-=(story?.092:.014)*hips;
  root[2]+=(story?.164:.176)*hips;
  root[4]=lerp(root[4],story?-38:-34,arch);
  spine[1]=lerp(spine[1],story?-27:-21,arch);
  head[1]=lerp(head[1],6,gaze);
  if(fx.hd) fx.hd=fx.hd.map(v=>v*(1-gaze));
}
