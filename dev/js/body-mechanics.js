// 在原動捕上補短程發勁。根骨位移是局部座標，足底目標仍使用動捕座標。
// 不覆寫腳底鎖定、手臂 IK、持械或最後的關節限位。
import { clamp, lerp, ss } from './m.js';

// 只列有實際調整的擊掌。接觸時刻由招式表傳入，不另設時間表。
const compact = new Set(['h_inch','h_belly','h_push','h_twostep','h_stomp','h_clumsy']);
const curved = new Set(['h_side','h_turn','h_spin','h_drunk','h_duck']);
const straightHand = [.48, .034, .042, .052, .078, .005];
const softHand = [.30, .13, .15, .20, .27, .09];
const cupHand = [.37, .095, .12, .16, .21, .06];

export function shapeStrike(p, tracks, fx) {
  const m = p.m;
  if (!m) return;
  // 水墨舞台上的最後一掌。沉胯、右肩下沉，再把掌根留在同一塊地面。
  if (m.n === 'o_final') {
    const w = ss(1.96,2.11,m.t)*(1-ss(2.78,3.12,m.t));
    if (!w) return;
    const root = tracks.root[0].v;
    root[1] -= .123*w;
    root[4] += 26*w;
    root[5] += 15*w;
    const h=p.O.p;
    fx.plR = {w, c:[h[0]-.13,h[1]+.025,h[2]+.65], n:[0,-1,0],f:[0,0,1],e:[-.85,.1,-.45]};
    const a=tracks.fR[0].v;
    tracks.fR=[{t:0,v:a.map((v,i)=>lerp(v,straightHand[i],w))}];
    return;
  }
  if (m.n === 'f_kick') return frontKick(tracks, m.t, p.r.kl || 1, m.kickLift || 0, m.withdraw);
  const strike = m.strike;
  if (!strike || p.w || m.n !== strike.n || !tracks.fR) return;
  const x = m.t - strike.tc;
  if (x < -.40 || x > .36) return;
  const short = compact.has(m.n), round = curved.has(m.n), up = m.n === 'h_chin';
  const wind = ss(-.40, -.19, x) * (1 - ss(-.17, -.035, x));
  const drive = ss(-.18, -.015, x) * (1 - ss(.04, .34, x));
  const hand = ss(-.16, -.022, x) * (1 - ss(.04, .30, x));
  const root = tracks.root[0].v, spine = tracks.spine[0].v;
  // 先沉胯，再送腰。轉身掌原片已有大幅轉體，不累加扭腰。
  const sink = (short ? .050 : .028) * wind;
  root[1] -= sink + (up ? -.013 : .008) * drive;
  root[2] += (short ? .026 : .013) * (drive - 1.7 * wind);
  if (!round) {
    root[3] += 3.0 * (drive - 2.0 * wind);
    spine[0] += 3.5 * (hand - 2.2 * wind);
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
