// 搖桿給的是想走的方向和速度。先收步、轉胯，再向新的方向蹬出去，鏡頭不用跟著甩。
import { G, push } from './core.js';
import { D, clamp, lerp, ss } from './m.js';
import { angD, fwd } from './pawn.js';

function speed(l, o) {
  const [slow, brisk] = o.w || [.9, 1.55];
  // 內圈留給慢慢接近目標，外圈可以停在快走、小跑之間。保留追雞與戰鬥自己的速度。
  return l < .53 ? lerp(slow, brisk, ss(.12, .53, l)) : lerp(brisk, o.run || 3.8, ss(.53, .98, l));
}

function start(p, y) {
  // 從重心下方開始，前腳支撐，後腳先跨。不從雙腳已經劈開的著地格起跑。
  const L = p.bone('footL'), R = p.bone('footR'), f = fwd(y);
  const left = (L[0] - R[0]) * f[0] + (L[2] - R[2]) * f[2] > 0;
  p.go(.4, p.idling ? .22 : .16);
  p.ph = left ? .17 : .67;
  p.pq0 = null;
  p.blockedTime = 0;
}

/** o.on 是否接收輸入、run 跑速、w 走速 [慢,快]、lim(q) 限制範圍、rest 停下來時的參數 */
export function drive(p, d, o = {}) {
  if (d <= 0) return !p.m;
  const j = G.joy, l = o.on === false ? 0 : Math.hypot(j[0], j[1]), go = l > .12;
  const y = go ? G.cy - Math.atan2(j[0], j[1]) / D : p.yaw, V = p.vel ||= [0, 0];
  if (p.bk) {
    if (go && p.m && Math.abs(angD(p.bk.y, y)) < 24) { V[0] = V[1] = 0; return false; }
    p.bk = null;
  }
  if (p.m) {
    V[0] = V[1] = 0;
    if (!go) return false;
    start(p, y);
  }

  // 大角度回頭時先煞住，轉到新方向才加速。小幅修正仍能順著慣性跑弧線。
  const ln = p.ln ||= [0, 0, 0, 0], delta = angD(p.yaw, y), turn = Math.abs(delta);
  const target = go ? speed(l, o) * (1 - ss(48, 100, turn)) : 0, dir = fwd(y);
  const dx = dir[0] * target - V[0], dz = dir[2] * target - V[1], m = Math.hypot(dx, dz);
  const old = Math.hypot(...V);
  // 留出一步讓步態混合，衝刺和急停仍要跟手。
  const stride = ss(1.35, 1.95, old) * (1 - ss(2.5, 3, old));
  const accel = !go ? 15 : lerp(old > target ? 13 : 12 - 4 * stride, 21, ss(35, 80, turn));
  const k = m > accel * d ? accel * d / m : 1;
  V[0] += dx * k; V[1] += dz * k;
  const v = Math.hypot(...V);

  // 承重時胯隨腳，視線和胸口先轉。速度降下來才放開胯的轉角。
  if (go) {
    const travel = v > .05 ? Math.atan2(V[0], V[1]) / D : y;
    const lead = lerp(180, 17, ss(.3, 2.6, v));
    // 搖桿在正後方左右抖動時，沿著身體已選的方向轉完。
    let a = angD(travel, y);
    if (Math.abs(a) > 160 && a * delta < 0) a += Math.sign(delta) * 360;
    const aim = travel + clamp(a, -lead, lead);
    const limit = d * lerp(640, 370, ss(.3, 3.8, v));
    p.yaw += clamp(angD(p.yaw, aim) * (1 - Math.exp(-d * 17)), -limit, limit);
  }
  const f = fwd(p.yaw), ax = k / (d * 21), w = 1 - Math.exp(-d * 11);
  ln[0] += ((dx * f[0] + dz * f[2]) * ax * 6 - ln[0]) * w;
  ln[1] += ((dz * f[0] - dx * f[2]) * ax * 6 - ln[1]) * w;
  ln[2] += (clamp(delta * .36, -34, 34) - ln[2]) * (1 - Math.exp(-d * 17));
  ln[3] += ((go ? ss(54, 140, turn) : 0) - ln[3]) * w;

  const q0 = p.p;
  let q = [q0[0] + V[0] * d, 0, q0[2] + V[1] * d];
  if (o.lim) q = o.lim(q);
  p.p = push(q, .35, p);
  const r = Math.hypot(p.p[0] - q0[0], p.p[2] - q0[2]) / d;
  if (r < v * .8 && v > .1) {
    const brake = lerp(1, r / v, 1 - Math.exp(-d * 21));
    V[0] *= brake; V[1] *= brake;
  }
  // 劇情有時在 drive 之後才擋住人。另記受阻時間，不借用說話動作的播放時間。
  const pq = p.pq0, r2 = pq ? Math.hypot(q0[0] - pq[0], q0[2] - pq[2]) / pq[1] : r;
  p.pq0 = [q0[0], d, q0[2]];
  p.blockedTime = go && target > .3 && Math.min(r, r2) < .16 ? (p.blockedTime || 0) + d : 0;
  const blocked = p.blockedTime > .28;
  if (blocked || (!go && v < .4)) {
    if (blocked) p.bk = { y };
    V[0] = V[1] = 0;
    const step = p.ph % 1 < .5 ? 'R' : 'L';
    p.rest(0, { k: .38, step, yaw: p.yaw, ...(o.rest ? o.rest() : {}) });
    return false;
  }
  p.v = p.vT = Math.max(.35, Math.min(v, r + .4));
  return true;
}
