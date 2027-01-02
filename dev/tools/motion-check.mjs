// node motion-check.mjs [one-palm 根目錄]，Node 20+。原版骨架、動捕、關節限制。
// 以平地或黑風嶺 16 × 72 cm 連續等階替代地圖和碰撞，無渲染、布料與其他人物。
import fs from 'node:fs'
import os from 'node:os'
import { resolve, join } from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'
import assert from 'node:assert/strict'

const root = resolve(process.argv[2] || fileURLToPath(new URL('../../', import.meta.url)))
const tmp = fs.mkdtempSync(join(os.tmpdir(), 'one-palm-motion-'))
process.on('exit', () => fs.rmSync(tmp, { force: true, recursive: true }))
for (const file of ['pawn', 'rig', 'm', 'clip', 'poses', 'joints', 'touch', 'drive', 'body-mechanics', 'hand-contact', 'strike', 'net', 'caps']) {
  const src = join(root, 'dev/js', file + '.js')
  if (fs.existsSync(src)) fs.copyFileSync(src, join(tmp, file + '.js'))
}
const mock = (file, data) => fs.writeFileSync(join(tmp, file), data)
mock('package.json', '{"type":"module"}')
mock('world.js', 'export const ROCK=[],surfH=(x,z)=>globalThis.surface(z),groundH=(x,z)=>globalThis.slope(z)')
mock('core.js', "import {surfH,groundH} from './world.js';export {groundH};export const G={cy:0},W={},E={},push=q=>[q[0],surfH(q[0],q[2]),q[2]]")
mock('alive.js', 'export function alive(){}')
mock('props.js', 'export function place(){} export function prop(){}')
const load = file => import(pathToFileURL(join(tmp, file + '.js')))
// 掌心在腕外，食指根卻穿進前臂。另一手、軸外的指尖都不能推開截腕手。
{
  const { forearmClearance } = await load('hand-contact')
  const pts = [.05,0,.04, .005,0,.04, -.01,.09,.04, -.01,0,.04]
  const r = { names:['handR','f21R','f23R','handL'], skin(out,_,p,i){out.splice(0,3,...p.slice(i,i+3))} }
  const attributes = { position:{array:pts}, bi:{array:r.names.flatMap((_,i)=>[i,0,0,0])}, bw:{array:[]} }
  const hand = { r,C:{geos:{hand:{attributes}}} }
  const attacker = { s:1,bone:n=>n==='handR'?[0,0,0]:[0,0,.26] }
  const delta = forearmClearance(hand,attacker,[1,0,0])
  assert.ok(Math.abs(delta-.022)<1e-6,'截腕應以食指根校正')
  for(let i=0;i<pts.length;i+=3)pts[i]+=delta
  assert.ok(forearmClearance(hand,attacker,[1,0,0])<1e-6,'腕面貼住後不再漂移')
}
// 平背、受力凹陷、離掌。測試用三角形沿 +Z 退讓，讓小指先於掌心碰到衣面。
{
  const { settleBack } = await load('hand-contact')
  const geo = pts=>({attributes:{position:{array:pts},bi:{array:pts.flatMap((_,i)=>[i,0,0,0])},bw:{array:[]}},index:{array:[0,1,2]}})
  const skin = (out,_,p,i)=>out.splice(0,3,...p.slice(i,i+3))
  let wrist
  const p={m:{t:1,strike:{tc:1}},palm:{R:{n:[0,0,1]}},palmAt:()=>[0,0,0],bone:()=>[0,0,0],
    r:{names:['handR','f53R'],skin,arm:(s,w)=>{wrist=w[2]},write(){}},
    C:{geos:{hand:geo([0,0,-.003,.018,0,.015])}}}
  const dent={x:0,y:0,z:0,w:0}
  const t={r:{names:['spine3','spine3','spine3'],skin},zone:()=>[0,0,0],
    C:{geos:{wear:geo([-.04,-.01,0,.04,-.01,0,0,.06,0])},dn:{value:[dent]},dd:{value:{x:0,y:0,z:1}}}}
  settleBack(p,t)
  assert.ok(wrist<-.015 && wrist>-.019,'小指應在衣外')
  dent.w=.01
  settleBack(p,t)
  assert.ok(wrist>-.010 && wrist<-.005,'衣面凹陷時手掌應跟上')
  p.m.t=1.04
  dent.w=.035
  wrist=0
  settleBack(p,t)
  assert.equal(wrist,0,'離掌後不可吸回背面')
}
const asset = file => fs.readFileSync(join(root, 'assets', file + '.json'))
globalThis.window = globalThis
globalThis.fetch = async () => new Response(asset('mo'))
let seed=717
Math.random=()=> (seed = seed * 16807 % 2147483647) / 2147483647
const { Pawn, angD } = await load('pawn'), { Rig } = await load('rig'), { G } = await load('core')
const { drive } = await load('drive'), { qr, add } = await load('m'), CL = await load('clip')
const model = JSON.parse(asset('boy'))
await CL.loadClips('')

function simulate({ speed, slope = 0, offset = .04, fps = 60, turn = false }) {
  globalThis.surface = z => slope ? .16 * Math.floor((slope*z + offset) / .72) : 0
  globalThis.slope = z => slope ? .16 * (slope*z + offset) / .72 - .165 : 0
  const r = new Rig(model), c = { key: 'boy', rig: r, geos: {}, cloth: { reset(){} }, face: {} }
  const p = new Pawn(c, { set: { walk:'w_boy', run:'r_02', fast:'r_jog', a:1.9, b:2.7 }, idle:'b_idle' })
  p.put([0,0,0],0)
  const tick = (l, o = {}) => {
    G.joy = [0,l]
    drive(p,1/fps,o)
    p.step(1/fps)
    assert(r.P.every(v=>v.every(Number.isFinite)) && r.Q.every(v=>v.every(Number.isFinite)))
  }
  // 分別用腳跟、腳尖下方的實際台階高度量，避免重複使用引擎判定。
  const clearance = s => {
    const i = r.ix['foot'+s], heel = add(r.P[i], qr(r.Q[i], [0, -r.h[s].ah+.012, -.045]))
    const toe = p.bone('toe'+s)
    return Math.min(heel[1] - .012 - surface(heel[2]), toe[1] - .020 - surface(toe[2]))
  }
  for (let i=0; i<fps; i++) tick(speed)
  if (turn) {
    let drift=0
    for (let i=0; i<fps; i++) {
      tick(-speed)
      if (Math.abs(angD(0,p.yaw))>90 && p.vel[1]>0) drift+=p.vel[1]/fps
    }
    assert(drift<.01 && Math.abs(angD(180,p.yaw))<1)
    for (let i=0; i<fps; i++) tick(0)
    assert(p.idling)
    const z=p.p[2]
    for (let i=0; i<fps; i++) tick(-speed, {lim:q=>[q[0],q[1],z]})
    assert(p.bk && p.idling)
    for (let i=0; i<fps; i++) tick(speed)
    assert(!p.idling && !p.bk)
    return {fps, reverseCm:+(drift*100).toFixed(2), stopped:true, blockAndRelease:true}
  }
  let x0=p.pelvis()[1], jump=0, hover=0, clip=0
  for (let i=0; i<fps*2; i++) {
    tick(speed)
    const y=p.pelvis()[1], h=Math.min(clearance('L'), clearance('R'))
    jump=Math.max(jump,Math.abs(y-x0)); x0=y
    if (h>.025) hover++
    if (h<-.008) clip++
  }
  return { speed, slope, offset, fps, mps:+p.v.toFixed(3), maxHipCm:+(jump*100).toFixed(2), hover, clip }
}
const turning=[30,60,120].map(fps=>simulate({speed:1,turn:true,fps}))
const flat=[.4,.59,.61].map(speed=>simulate({speed}))
const steps=[-1,1].flatMap(slope=>[.4,.6].flatMap(speed=>[.04,.34,.56].map(offset=>simulate({speed,slope,offset}))))
console.table(turning)
console.table([...flat,...steps])
assert(flat[2].mps - flat[1].mps < .10)
assert(flat.every(x=>x.hover===0 && x.clip===0))
assert(steps.every(x=>x.maxHipCm < 6))
assert(steps.every(x=>x.clip===0 && x.hover<=10))

// 說書收式。檢查夠得到地面、掌根停穩，落掌不靠拉長手臂。
globalThis.surface = globalThis.slope = () => 0
for (const fps of [24, 30, 60, 120]) {
  const r = new Rig(JSON.parse(asset('master')))
  const o = new Pawn({key:'master',rig:r,geos:{},cloth:{reset(){}},face:{}},{idle:'n_sit'})
  o.put([0,0,0],0)
  o.play('o_final',{O:{p:[0,0,0],yaw:0},yaw:0,t:0,k:0,rate:1})
  let landing, prevPalm, peakTurn=0, support=0, minHip=2, hipBefore, hipAfter
  for (let frame=0; frame<Math.ceil(fps*2.90); frame++) {
    o.step(1/fps)
    const [x,y,z]=o.palmAt()
    const palm=r.Q[r.ix.handR]
    if(o.m.t>=.22 && o.m.t<=1.2){
      minHip=Math.min(minHip,o.pelvis()[1])
      assert(y < o.head()[1]-.21,'抽手不遮眼')
    }
    if(o.m.t>2.29 && !hipBefore)hipBefore=o.pelvis()[1]
    if(o.m.t>2.535 && !hipAfter)hipAfter=o.pelvis()[1]
    if(o.m.t<2.9){
      support=Math.max(support,Math.min(...['L','R'].map(side=>Math.min(
        o.bone('foot'+side)[1]-r.h[side].ah,o.bone('toe'+side)[1]-.020))))
    }
    if(prevPalm && o.m.t>.20){
      const turn=360/Math.PI*Math.acos(Math.min(1,Math.abs(palm.reduce((v,x,j)=>v+x*prevPalm[j],0))))
      peakTurn=Math.max(peakTurn,turn)
    }
    prevPalm=[...palm]
    if (y<=.032 && !landing) landing=o.m.t
    if (o.m.t>=2.16) {
      const shoe=o.bone('footL')
      assert(Math.hypot(shoe[0]-.165,shoe[1]-r.h.L.ah,shoe[2]-.52)<.006,'按地時穩住前腳')
      assert(y>=0 && y<=.012 && r.info.dR<=1.01)
      assert(Math.abs(qr(palm,r.h.R.f)[1])<.06,'掌貼地時不能只用指尖撐地')
      assert(r.info.wR<74,'按地時腕部不能反折')
      assert(Math.hypot(x+.13,z-.65)<.012)
    }
  }
  assert(support<.012,'跨步時至少一足著地')
  assert(minHip>.86 && peakTurn*fps<520)
  assert(hipBefore-hipAfter>.036,'先按住地面，後沉肩發勁')
  assert(landing>2 && landing<=2.19)
  console.log(fps,'fps – 掌落',landing.toFixed(3))
}

// 站直與守勢兩種高度，不能在碰撞後繼續踢到肩頸。
const ST=await load('strike')
for (const name of ['t2','f3']) {
  const r = new Rig(JSON.parse(asset(name)))
  const t = new Pawn({key:name,rig:r,geos:{},cloth:{reset(){}},face:{}},{idle:'f_hip'})
  const mv=ST.SABER.kick
  assert.equal(mv.tc,ST.FIST.x_kick.tc)
  for (const height of [.965,1.085]) {
    t.put([0,0,0],0)
    const pt=[0,height,2], fit=ST.align(t,mv,pt,0)
    t.play(mv.n,{O:fit.O,t:mv.t0,to:mv.tc,k:0})
    ST.aimKick(t,mv,fit,pt)
    let peak=-1, support=0, error
    for (let i=0;i<100;i++) {
      t.step(1/60)
      const toe=t.bone('toeR')
      if (t.m.t>=.94 && t.m.t<1.54) {
        peak=Math.max(peak,toe[1])
        const j=r.ix.footL, heel=add(r.P[j],qr(r.Q[j],[0,-r.h.L.ah+.012,-.045]))
        support=Math.max(support,Math.abs(Math.min(heel[1]-.012,t.bone('toeL')[1]-.020)))
      }
      if(t.m.t===mv.tc && error===undefined){
        error=Math.hypot(...toe.map((x,j)=>x-pt[j]))
        t.m.to=mv.te
      }
    }
    console.log(name,{height,error,peak,support})
    assert(error<.075 && peak<height+.075 && support<.01)
  }
}

// 手指跟掌骨同步，換姿時仍維持原骨長。用實際跑動作的 step 而非單幀 solve。
for (const fps of [30,60,120]) {
  const r = new Rig(model)
  const p = new Pawn({key:'boy',rig:r,geos:{},cloth:{reset(){}},face:{}},{idle:'h_guard',k:'boy'})
  p.put([0,0,0],0)
  p.play('h_guard',{k:0})
  p.lbT=1
  for(let i=0;i<fps;i++) p.step(1/fps)
  assert(r.fw.L>.95)
  p.play('h_push',{k:.27})
  p.m.strike={n:'h_push',tc:.47}
  const gap = (a,b) => Math.hypot(...a.map((x,j)=>x-b[j]))
  const i = r.ix.handR, j = r.ix.f31R
  let prev=r.Q[i],peak=0
  for(let frame=0;frame<fps;frame++) {
    p.step(1/fps)
    const w = r.Q[i]
    const angle = 360/Math.PI * Math.acos(Math.min(1,Math.abs(w.reduce((v,x,k)=>v+x*prev[k],0))))
    peak=Math.max(peak,angle)
    assert(Math.abs(gap(r.P[i],r.P[j])-gap(r.jp[i],r.jp[j]))<.0001)
    if(Math.abs(p.m.t-.47)<.025) assert(r.fw.R===0)
    prev=w
  }
  console.log(fps,'fps – 單幀最大轉掌角度',peak.toFixed(2))
  assert(peak<=1280/fps)
}

// 相同架勢的初學、純熟和受創版本。動作準備與收勢須可辨，接觸幀須保持原定位。
function styleSample(k,novice,effort){
  const master=k==='old', modelKey=master?'master':'boy'
  const r=new Rig(JSON.parse(asset(modelKey)))
  const p=new Pawn({key:modelKey,rig:r,geos:{},cloth:{reset(){}},face:{}},{idle:master?'i_back':'h_guard',k})
  p.put([0,0,0],0)
  p.back=master
  p.lbT=1
  p.play('h_twostep',{k:0,O:{p:[0,0,0],yaw:0}})
  Object.assign(p.m,{strike:{n:'h_twostep',tc:.8},novice,effort})
  return [.52,.8,1].map(t=>{
    p.m.t=t
    p.solve(-1)
    const pose=[...p.palmAt(),...p.pelvis(),...p.head()]
    assert(pose.every(Number.isFinite))
    return pose
  })
}
const diff=(a,b)=>Math.max(...a.map((x,i)=>Math.abs(x-b[i])))
for(const k of ['boy','old']){
  const ready=styleSample(k,0,0)
  for(const [novice,effort] of k==='boy'?[[1,0],[0,1]]:[[0,1]]){
    const adjusted=styleSample(k,novice,effort)
    assert(diff(ready[0],adjusted[0])>.004)
    assert(diff(ready[1],adjusted[1])<.001)
    assert(diff(ready[2],adjusted[2])>.004)
  }
}

// 守勢的刀尖、肘位與實際握柄點。檢查整段呼吸，不能只量起手那一幀。
globalThis.surface=()=>0
for(const key of ['t1','t2','t3','f3']){
  const r=new Rig(JSON.parse(asset(key)))
  const p=new Pawn({key,rig:r,geos:{},cloth:{reset(){}},face:{}},{idle:'e_'+key,k:key})
  p.put([0,0,0],0)
  p.w={k:'dao',mode:'one',L:.81}
  p.play('e_'+key,{k:0,yaw:0,loop:1})
  for(let i=0;i<120;i++){
    p.step(1/60)
    const grip=r.wpnAt(),axis=qr(grip.q,[0,1,0])
    const shoulder=p.bone('uarmR'),elbow=p.bone('larmR'),hand=p.bone('handR')
    assert(axis[2]>.59 && axis[1]>.26,key+' 刀尖偏離前方')
    assert(elbow[1]<shoulder[1]-.1 && hand[2]>elbow[2]+.12,key+' 肘腕錯位')
    assert(Math.hypot(...hand.map((x,j)=>x-grip.c[j]))<.14,key+' 刀柄脫手')
    assert(Math.abs(r.info.wR)<46 && Math.abs(r.info.qR)<52,key+' 扭腕')
  }
}

// 讓刀落在原位。向左右閃時骨盆離開中線，兩邊都不能衝向刀手。
for(const mir of [false,true]){
  const r=new Rig(JSON.parse(asset('master')))
  const p=new Pawn({key:'master',rig:r,geos:{},cloth:{reset(){}},face:{}},{idle:'i_back',k:'old'})
  p.put([0,0,0],0)
  p.play('h_dleft',{yaw:0,mir,t:.05,k:.10,rate:.30/.235})
  for(let i=0;i<14;i++) p.step(1/60)
  const [x,,z]=p.pelvis()
  assert((mir?-x:x)>.25 && z<-.10,'側閃應離線卸步')
}

// 鐵板橋分為說書鏡頭與回合內的短閃。用實際骨架檢查下腰、起身與支撐腳。
for (const [clip, start, peak, end] of [['o_slip',1.86,2.23,2.78],['h_dlean',.06,.39,.86]]) {
  const r=new Rig(JSON.parse(asset('master')))
  const p=new Pawn({key:'master',rig:r,geos:{},cloth:{reset(){}},face:{}},{idle:'i_back',k:'old'})
  p.put([0,0,0],0)
  p.play(clip,{k:0,O:{p:[0,0,0],yaw:0}})
  p.m.bridge=clip==='h_dlean'
  const sample=t=>{
    p.m.t=t
    p.solve(-1)
    const ground=Math.min(...['L','R'].map(s=>Math.min(p.bone('foot'+s)[1]-r.h[s].ah,p.bone('toe'+s)[1]-.020)))
    return [p.head()[1],p.pelvis()[1],ground]
  }
  const a=sample(start), b=sample(peak), c=sample(end)
  console.log(clip,a,b,c)
  assert(a[0]>b[0]+.12 && c[0]>b[0]+.10,clip+' 應先沉身再起')
  assert(a[1]>b[1] && b[1]<c[1],clip+' 屈膝時骨盆應下移')
  assert(Math.abs(b[2])<.035,clip+' 至少一腳貼地')
}

// 命中停格時表情更新，純暫停與普通定格不能偷跑表情。
{
  const times=[]
  const p=Object.create(Pawn.prototype)
  Object.assign(p,{on:true,rate:0,C:{group:{visible:true},face:{to:'braceHit',step:d=>times.push(d)}}})
  for(const [fx,dt] of [[null,.016],[{},0],[{},.016],[{},.1]]) {
    p.po=[0,null]; p.fxA=fx
    p.post(dt)
  }
  assert.deepEqual(times,[0,0,.016,.045])
}

// 橫斬從握刀的手腕壓刀。驗證刀柄仍繫在手裡，並檢查低幀率跨越刀尖最近點。
for(const fps of [30,60]){
  const sample=drop=>{
    const r=new Rig(JSON.parse(asset('t3')))
    const p=new Pawn({key:'t3',rig:r,geos:{},cloth:{reset(){}},face:{}},{idle:'e_t3',k:'t3'})
    p.put([0,0,0],0)
    p.w={k:'dao',mode:'one',L:.81}
    p.play('f_wrap',{k:0,O:{p:[0,0,0],yaw:0},t:.8})
    if(drop)p.m.edgeDrop={tc:1,depth:.116}
    for(let i=0;i<fps/5;i++)p.step(1/fps)
    const grip=r.wpnAt()
    assert(diff(grip.c,p.bone('handR'))<.14,'橫斬時刀柄離手')
    for(let i=1;i<=5;i++){
      const a=p.bone('f'+i+'1R'),b=p.bone('f'+i+'2R')
      assert(diff(a,b)<.069,'壓刀時指節脫位')
    }
    return p.tipE()[1]
  }
  const original=sample(false), low=sample(true)
  assert(original-low>.08,'纏頭刀沒有隨沉身壓低')
}

// 擋住之後，刀手及接腕者都可以在停擊時更新表情，恢復時關掉額外時間。
for(const [m,guardBeat] of [[{bind:{}},false],[{},true]]){
  const times=[],p=Object.create(Pawn.prototype)
  Object.assign(p,{on:true,m,guardBeat,rate:0,C:{group:{visible:true},face:{to:'shock',step:d=>times.push(d)}}})
  p.po=[0,null];p.post(.017)
  p.m={};p.guardBeat=false;p.po=[0,null];p.post(.017)
  assert.deepEqual(times,[.017,0])
}
