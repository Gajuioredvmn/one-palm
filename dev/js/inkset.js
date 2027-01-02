import { buildCrowd } from './ink-crowd.js';
// 水墨舞台：紙上畫出來的山、崖、松、石、雲霧、山寨、三十六個人；地會裂、山會崩。顏色＝墨在紙上透多少光，最後由調色那一步乘到宣紙上
import * as THREE from 'three'; import { U } from './glsl.js'; import { E, G, W, BASE, MAP, $, snd } from './core.js'; import { clamp, lerp, ss, rnd, norm, cross, sub, add, mul, len } from './m.js';
export const O = [300, 0, 900]; const V3 = a => new THREE.Vector3(...a), D2 = Math.PI / 180, R = rnd(3636);
const NZ = `float nz(vec2 p){ return texture(uNz,p).r; } float fb(vec2 p){ return nz(p)*.55+nz(p*2.3+.31)*.28+nz(p*5.1+.67)*.17; } float fi(vec2 p){ return nz(p)*.55+nz(p*2.+.31)*.28+nz(p*5.+.67)*.17; }`;
const US = { uNz: W.uNz, uT: { value: 0 }, uQ: { value: -1 }, uDk: { value: 0 }, uSole:{value:Array.from({length:12},()=>new THREE.Vector4())}, uSh: { value: [...Array(6)].map(() => new THREE.Vector4(0, 0, 0, 0)) }, uPr: { value: 0 }, uWv: { value: new THREE.Vector4(0, 0, 0, 0) }, uO: { value: V3(O) }, uRk: { value: 0 } };
const mat = (vs, fs, u = {}, o = {}) => new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { ...US, ...u }, vertexShader: vs, fragmentShader: `precision highp float; layout(location=0) out vec4 o; uniform sampler2D uNz; uniform float uT,uQ,uDk; ${NZ} ` + fs, ...o });
let L = null, TX = {}, load_ = null; const IMG = ['far', 'm1', 'm2', 'm3', 'm4', 'm5', 'cliff', 'pine', 'rock', 'splat', 'sweep', 'fort', 'ground', 'print'];
/** 先把畫載進來（進茶棚的時候就開始載，演到的時候不用等） */
export const load = () => load_ ||= (async () => { const tl = new THREE.TextureLoader(); await Promise.all(IMG.map(k => tl.loadAsync(BASE + 'ink/' + k + '.webp').then(t => { t.colorSpace = THREE.NoColorSpace; t.anisotropy = 4; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.premultiplyAlpha = false; if (k === 'far') t.wrapS = THREE.RepeatWrapping; if (k === 'ground') t.wrapS = t.wrapT = THREE.MirroredRepeatWrapping; TX[k] = t; }))); TX.watch = await (await fetch(BASE + 'ink/watch.json')).json(); TX.q = await (await fetch(BASE + 'ink/quake.json')).json(); })().catch(e => { load_ = null; throw e; });
// 立牌：uP 底部中心、uZ 寬高、uA 圖裡哪一塊、uF 1＝跟著鏡頭轉、uR 倒下的角度、uL 淡多少
const BV = `uniform vec3 uP,uO; uniform vec4 uZ,uA; uniform float uF,uR,uSk; uniform vec2 uPv; out vec2 q,v0; out float yy; void main(){ vec3 b=uO+uP; vec3 f=mix(uO-b,cameraPosition-b,uF); f.y=0.; f=normalize(f+1e-5); vec3 r=vec3(f.z,0.,-f.x); vec2 p=vec2((uv.x-.5)*uZ.x,uv.y*uZ.y)-uPv*uZ.xy; float c=cos(uR),s=sin(uR); p=mat2(c,s,-s,c)*p+uPv*uZ.xy; v0=uv; q=mix(uA.xy,uA.zw,uv); vec3 w=b+r*(p.x+uZ.z)+vec3(0.,p.y+uZ.w,0.); yy=w.y; gl_Position=projectionMatrix*viewMatrix*vec4(w,1.); }`;
const BF = `uniform sampler2D tX; uniform float uL,uAl; uniform vec4 uC; in vec2 q,v0; in float yy; void main(){
#ifdef CUT
  float jx=.5+uC.y+(v0.y-.45)*.34+(nz(vec2(v0.y*.9,.3))-.5)*.20+(nz(vec2(v0.y*4.1,.7))-.5)*.05; float sd=(v0.x-jx)*uC.x; if(sd<0.) discard; float ck=smoothstep(.014,.0,sd)*step(v0.y,uC.z*1.15);
#endif
  vec4 t=texture(tX,q); if(t.a<.012) discard; vec3 c=mix(t.rgb,vec3(1.),uL);
#ifdef CUT
  c=mix(c,vec3(.02),ck*.95); t.a=max(t.a,ck);
#endif
  o=vec4(c,t.a*uAl*smoothstep(-7.5,-1.5,yy)); }`;
const PL = new THREE.PlaneGeometry(1, 1);
function bill(k, p, z, o = {}) { const u = { tX: { value: TX[k] }, uP: { value: V3(p) }, uZ: { value: new THREE.Vector4(z[0], z[1], 0, 0) }, uA: { value: new THREE.Vector4(...(o.a || [0, 0, 1, 1])) }, uF: { value: o.f ?? 0 }, uR: { value: 0 }, uPv: { value: new THREE.Vector2(...(o.pv || [0, 0])) }, uL: { value: o.l ?? 0 }, uAl: { value: 1 }, uC: { value: new THREE.Vector4(1, 0, 0, 0) } }, m = new THREE.Mesh(PL, mat(BV, BF, u, o.cut ? { defines: { CUT: 1 } } : {})); m.frustumCulled = false; m.renderOrder = o.r ?? -50; m.u = u; L.g.add(m); return m; }
const az = (a, r, y = 0) => [Math.sin(a * D2) * r, y, Math.cos(a * D2) * r];
/** 搭起來 */
export function build() {
  if (L) return L; L = { g: new THREE.Group(), pk: [], near: [], fx: [] }; L.g.name = 'inkset'; const add_ = (geo, m, r) => { const q = new THREE.Mesh(geo, m); q.frustumCulled = false; q.renderOrder = r; L.g.add(q); return q; };
  // 天：宣紙上一點雲氣；寨子後面一輪朱砂的日頭
  L.sun = { value: new THREE.Vector4(...norm([Math.sin(-7 * D2), Math.tan(21 * D2), Math.cos(-7 * D2)]), .125) };
  add_(new THREE.SphereGeometry(900, 32, 20), mat(`out vec3 d; uniform vec3 uO; void main(){ d=position; gl_Position=projectionMatrix*viewMatrix*vec4(position+vec3(cameraPosition.x,0.,cameraPosition.z),1.); }`, `uniform vec4 uS; in vec3 d; void main(){ vec3 n=normalize(d); float a=atan(n.x,n.z)*.159+.5,e=asin(clamp(n.y,-1.,1.)); vec2 p=vec2(a*3.,e*.55); float c=fi(p+vec2(uT*.0012,0.)),c2=fi(p*2.+.4-vec2(uT*.002,0.)); float k=smoothstep(.50,.78,c*.7+c2*.3)*.20*smoothstep(.10,.40,e); k+=smoothstep(.45,1.3,e)*.10; k=mix(k,clamp(.30+k*2.4+smoothstep(.15,1.0,e)*.5,0.,.86)*(.75+.5*c),uDk); vec3 x=vec3(1.-k); float q=acos(clamp(dot(n,uS.xyz),-1.,1.)),w=uS.w*(1.+(c2-.5)*.05); float s=smoothstep(w,w-.006,q); float rim=smoothstep(w-.020,w-.002,q)*.22; x=mix(x,mix(vec3(.84,.225,.15),vec3(.72,.14,.09),clamp(rim+(c-.5)*.9+.1,0.,1.))*(1.-.35*uDk),s*(.90+.14*c2)); o=vec4(x,1.); }`, { uS: L.sun }, { side: THREE.BackSide, transparent: false }), -100);
  { const g = new THREE.CylinderGeometry(430, 430, 205, 48, 1, true); g.translate(0, 205 * .5 - 24, 0); add_(g, mat(`out vec2 q; uniform vec3 uO; void main(){ q=uv; gl_Position=projectionMatrix*viewMatrix*vec4(position+uO,1.); }`, `uniform sampler2D tX; in vec2 q; void main(){ vec4 t=texture(tX,vec2(q.x*2.+.13,q.y)); o=vec4(mix(t.rgb,vec3(1.),.36),t.a); }`, { tX: { value: TX.far } }), -90); }
  // 群山：近的濃、遠的淡。0 度是山寨背後的主峰，最後崩的就是它
  const P = [['m3', -32, 170, 92, 84, .30], ['m5', 26, 185, 128, 84, .34], ['m2', 58, 150, 72, 92, .22], ['m4', 84, 120, 46, 76, .06], ['m5', 118, 180, 120, 80, .34], ['m1', 146, 140, 68, 92, .14], ['m3', 172, 165, 96, 84, .30], ['m4', 198, 128, 44, 82, .10], ['m2', 224, 160, 70, 92, .24], ['m5', 250, 180, 124, 84, .34], ['m1', 278, 128, 58, 84, .10], ['m4', 304, 150, 52, 88, .20], ['m2', 330, 125, 54, 74, .10], ['m4', 13, 116, 34, 60, .02]]; P.sort((a, b) => b[2] - a[2]);
  for (const [k, a, r, w, h, l] of P) { const m = bill(k, az(a, r, -7), [w, h], { l, r: -80 + (200 - r) * .1, a: R() < .5 || k === 'm4' ? [0, 0, 1, 1] : [1, 0, 0, 1] }); m.h0 = h; m.az = a; L.pk.push(m); }
  L.main = [1, -1].map(s => { const m = bill('m1', az(-1.5, 112, -7), [74, 98], { r: -71, cut: 1, pv: [.5, 0], l: .0 }); m.u.uC.value.set(s, 0, 0, 0); return m; });
  // 雲霧：一層一層橫過去，把山腰留白
  L.mist = [[230, 62, .95, -76, .10], [122, 40, 1.0, -70.6, .16], [64, 17, .92, -66, .24], [33, 6.5, .80, -44, .40]].map(([r, h, a, ro, sp], i) => { const g = new THREE.CylinderGeometry(r, r, h, 40, 1, true); g.rotateY(Math.PI); g.translate(0, h / 2 - 1.5 - r * .035, 0); const u = { uM: { value: new THREE.Vector4(a, sp, i * 1.7, r) } }; const m = add_(g, mat(`out vec2 q; uniform vec3 uO; void main(){ q=uv; gl_Position=projectionMatrix*viewMatrix*vec4(position+uO,1.); }`, `uniform vec4 uM; in vec2 q; void main(){ vec2 p=vec2(q.x*floor(3.5+uM.w*.02),q.y*.35+uM.z); float n=fi(p+vec2(uT*.004*uM.y*4.,0.)),n2=nz(p*vec2(1.,1.7)+.4-vec2(uT*.003,0.)); float a=smoothstep(.02,.16,q.y)*smoothstep(1.,.28,q.y+(n-.5)*1.0); a*=smoothstep(.30,.62,n*.75+n2*.35+(.55-q.y)*.5); float k=smoothstep(.5,.8,n2)*.10; o=vec4(vec3(1.-k-uDk*.28),a*uM.x); }`, u), ro); m.u = u; return m; });
  // 近處：崖、松、石頭，都在打鬥的圈子外面
  for (const [a, r, w, h, fl] of [[62, 27, 17, 19, 0], [-66, 29, 18, 20, 1], [128, 26, 16, 18, 1], [-130, 27, 17, 19, 0], [180, 33, 20, 22, 0]]) L.near.push(bill('cliff', az(a, r, -1.6), [w, h], { f: .35, r: -60 + (40 - r) * .1, a: fl ? [1, 0, 0, 1] : [0, 0, 1, 1] }));
  for (const [a, r, w, h, fl] of [[38, 17.5, 9.5, 9.5, 0], [-42, 18.5, 10.5, 10.5, 1], [96, 15.5, 9, 9.5, 1], [-98, 15, 9, 9.3, 0], [156, 16, 10, 10, 0], [-158, 17, 10, 10.5, 1]]) { const m = bill('pine', az(a, r, -.25), [w, h], { f: .6, r: -30 + (20 - r) * .5, a: fl ? [1, 0, 0, 1] : [0, 0, 1, 1] }); m.tree = 1; L.near.push(m); }
  for (const [i, a, r, s] of [[0, 72, 9.6, 1], [2, 110, 10.4, .9], [1, 140, 9.4, 1.1], [2, -74, 9.8, 1], [1, -106, 9.6, 1.1], [0, -140, 10.2, 1], [1, 176, 10.6, 1.2]]) L.near.push(bill('rock', az(a, r, -.10), [[5.0, 4.4, 4.9][i] * s, 4.5 * s], { f: .7, r: -20 + (12 - r), a: [i / 3 + .002, 0, (i + 1) / 3 - .002, 1] }));
  // 黑風寨：切成一條一條，崩的時候一截一截倒
  L.fort = [...Array(9)].map((_, i) => { const n = 9, w = 34, m = bill('fort', az(0, 18.6, -2.55), [w / n + .02, 18.4], { f: 0, r: -40, a: [i / n, 0, (i + 1) / n, 1], pv: [0, .14] }); m.u.uZ.value.z = (i + .5 - n / 2) * w / n; return m; });
  L.cu={uWatch:{value:new THREE.Vector2()},uK:{value:new THREE.Vector4(0,0,0,1)},uPulse:{value:new THREE.Vector3(0,0,-50)}};
  L.crowd=buildCrowd(TX.watch,mat,L.cu,rnd(4636));
  L.g.add(L.crowd);
  // 地：圈裡真的會裂開
  const GS = `uniform sampler2D tG,tP; uniform vec4 uSh[6],uWv,uSole[12];
    float soles(vec2 p){
      float s=0.;
      for(int j=0;j<12;j++){
        vec4 foot=uSole[j]; vec2 q=p-foot.xy;
        if(dot(q,q)>.11 || dot(foot.zw,foot.zw)<.00001)continue;
        float t=clamp(dot(q,foot.zw)/dot(foot.zw,foot.zw),0.,1.);
        float d=length(q-foot.zw*t);
        s=max(s,.54*(1.-smoothstep(.018,.102,d))+.32*(1.-smoothstep(.04,.21,d)));
      }
      return s;
    }
     uniform float uPr; float gI(vec2 p){ float k=1.-texture(tG,p/40.+.5).r,k2=1.-texture(tG,p/13.+.21).r; return max(k*1.12,k2*.52*smoothstep(.45,.62,nz(p*.021+.3))); }
    float shd(vec2 p){ float s=0.; for(int i=0;i<6;i++){ if(uSh[i].z<=0.) continue; vec2 d=p-uSh[i].xy; d.x-=.16; float r=length(d*vec2(1.,1.25))/uSh[i].z+(nz(p*.35)-.5)*.5; s=max(s,(1.-smoothstep(.25,1.05,r))*uSh[i].w); } return s; }
    uniform highp sampler2DShadow uShA,uShB; uniform mat4 uShMA,uShMB; uniform vec3 uO3; float sd1(highp sampler2DShadow T,mat4 M,vec2 w2){ vec4 s=M*vec4(vec3(w2.x,.0,w2.y)+uO3,1.); vec3 c=s.xyz*.5+.5; if(c.x<.004||c.x>.996||c.y<.004||c.y>.996||c.z>1.) return 0.; vec2 t=2.2/vec2(textureSize(T,0)); float r=0.; for(int y=-1;y<2;y++) for(int x=-1;x<2;x++) r+=texture(T,vec3(c.xy+vec2(x,y)*t,c.z-.0015)); return 1.-r/9.; } float sdw(vec2 p){ vec2 w2=p+(vec2(nz(p*2.3),nz(p*2.3+.5))-.5)*.055; return max(sd1(uShA,uShMA,w2),sd1(uShB,uShMB,w2)); }
    vec3 gnd(vec2 p){ float r=length(p),k=gI(p)*.94; k=max(k,shd(p)*.50*(.75+.5*nz(p*.9))); k=max(k,sdw(p)*(.40+.34*nz(p*1.7+.2))); if(uWv.z>0.){ float w=abs(r-uWv.x+(nz(p*.12)-.5)*2.2)/uWv.y; float a=(1.-smoothstep(.2,1.,w))*(.55+.9*nz(vec2(atan(p.x,p.y)*1.6,r*.05))); k=max(k,clamp(a*uWv.z,0.,.95)); } if(uWv.w>0.){ float an=atan(p.x,p.y); float n=nz(vec2(an*2.3,r*.03))*.65+nz(vec2(an*6.1,r*.06+.4))*.35; float e=smoothstep(.46,.62,n)*smoothstep(.2,1.4,r)*smoothstep(12.,7.,r+(1.-uWv.w)*11.); k=max(k,e*.72*uWv.w); } float pr=0.; if(uPr>0.){ vec2 t=(p-vec2(0.,2.4))/20.+.5; if(t.x>0.&&t.x<1.&&t.y>0.&&t.y<1.) pr=(1.-texture(tP,t).r)*uPr; } k=max(k,pr);
      // 近鏡中先由掌根分裂，掌印逐漸浮現，再交給外圈石塊。
      if(uQ>=0. && uQ<1.2){
        vec2 d=p-vec2(-.13,.65);
        float l=length(d), a=atan(d.y,d.x);
        float jag=abs(fract(l*12.)-.5)*.47+abs(fract(l*31.+.27)-.5)*.17;
        float branch=abs(sin(3.5*a+jag+.65*nz(p*2.6)));
        float crack=1.-smoothstep(.004,.011,branch*l);
        k=max(k,.83*crack*(1.-smoothstep(uQ*3.5,uQ*3.5+.025,l))*(1.-smoothstep(.6,1.2,uQ)));
      }
      k=max(k,soles(p));
      float dirt=.32+.42*nz(p*.36)+.26*nz(p*1.9);
      vec3 sand=mix(vec3(1.,.977,.90),vec3(.83,.724,.60),dirt);
      return mix(sand,vec3(.025,.055,.084),clamp(k,0.,1.)); }`, gu = { tG: { value: TX.ground }, tP: { value: TX.print }, uShA: U.uSh, uShMA: U.uShM, uShB: U.uSh2, uShMB: U.uShM2, uO3: { value: new THREE.Vector3(...O) } };
  { const g = new THREE.BufferGeometry(), p = [], ix = [], NR = [0, .6, 1.4, 2.6, 4, 6, 8, 10, 12, 15, 19, 24, 30, 38, 48, 62], NA = 64; for (const r of NR) for (let i = 0; i <= NA; i++) p.push(Math.sin(i / NA * 6.28318) * r, 0, Math.cos(i / NA * 6.28318) * r); for (let j = 0; j < NR.length - 1; j++) for (let i = 0; i < NA; i++) { const a = j * (NA + 1) + i; ix.push(a, a + NA + 1, a + 1, a + 1, a + NA + 1, a + NA + 2); } g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); const qk = TX.q;
    const gv = `out vec2 p; uniform vec3 uO; void main(){ p=position.xz; gl_Position=projectionMatrix*viewMatrix*vec4(position+uO,1.); }`; L.ground = add_(g, mat(gv, GS + `uniform vec4 uHo; in vec2 p; void main(){ if(uHo.w>.5&&length(p-uHo.xy)<uHo.z) discard; float r=length(p); float a=1.-smoothstep(22.,54.,r+(nz(p*.012)-.5)*22.); o=vec4(gnd(p),a); }`, { ...gu, uHo: L.ho = { value: new THREE.Vector4(qk.cx, qk.cz, qk.r - .02, 0) } }, { depthWrite: true }), -48);
    // 掌印的底
    const sh = new THREE.Shape(); for (let i = 0; i < qk.hand.length; i += 2) { const x = qk.hand[i] / 100, y = qk.hand[i + 1] / 100; i ? sh.lineTo(x, y) : sh.moveTo(x, y); } const hg = new THREE.ShapeGeometry(sh), hp = hg.attributes.position; for (let i = 0; i < hp.count; i++) hp.setXYZ(i, hp.getX(i), 0, hp.getY(i)); L.hand = add_(hg, mat(gv, GS + `in vec2 p; void main(){ o=vec4(gnd(p),1.); }`, gu, { depthWrite: true }), -46);
    L.pit = add_(new THREE.CircleGeometry(qk.r, 48).rotateX(-Math.PI / 2).translate(qk.cx, -1.0, qk.cz), mat(gv, `in vec2 p; void main(){ o=vec4(vec3(.05),1.); }`, {}, { depthWrite: true }), -47);
    // 地塊：先彈起來，再一塊壓一塊落下
    const P_ = [], C_ = [], I_ = []; qk.cells.forEach((c, k) => { const q = []; for (let i = 0; i < c.p.length; i += 2) q.push(new THREE.Vector2(c.p[i] / 100, c.p[i + 1] / 100)); const b = P_.length / 3, rn = R(), rn2 = R(), h = Math.max(0, 1 - Math.hypot(c.c[0] - qk.cx, c.c[1] - qk.cz) / qk.r); const put = (x, y, z) => { P_.push(x, y, z); C_.push(c.c[0], c.c[1], c.d, rn, c.o[0], c.o[1], rn2, ss(0, .32, h)); }; for (const v of q) put(v.x, 0, v.y); for (const t of THREE.ShapeUtils.triangulateShape(q, [])) I_.push(b + t[0], b + t[1], b + t[2]); for (let i = 0; i < q.length; i++) { const a = q[i], d = q[(i + 1) % q.length], s = P_.length / 3; put(a.x, -.001, a.y); put(d.x, -.001, d.y); put(a.x, -1.1, a.y); put(d.x, -1.1, d.y); I_.push(s, s + 2, s + 1, s + 1, s + 2, s + 3); } });
    const sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.Float32BufferAttribute(P_, 3)); const ib = new THREE.InterleavedBuffer(new Float32Array(C_), 8); sg.setAttribute('a', new THREE.InterleavedBufferAttribute(ib, 4, 0)); sg.setAttribute('b', new THREE.InterleavedBufferAttribute(ib, 4, 4)); sg.setIndex(I_);
    L.slab = add_(sg, mat(`in vec4 a,b; uniform vec3 uO; uniform float uQ,uRk; out vec2 p; out float sd,tl,yy; vec3 rt(vec3 v,vec3 k,float t){ float c=cos(t),s=sin(t); return v*c+cross(k,v)*s+k*dot(k,v)*(1.-c); } void main(){ vec3 q=position; p=q.xz; sd=q.y<-.0005?1.:0.; yy=q.y; if(q.y>-.01) q.y=0.; float r=length(a.xy),tt=uQ-.28-r/24.; float near=exp(-a.z/1.5); float rim=smoothstep(1.8,6.4,r); float rest=(.062+.47*near+.16*a.w*exp(-a.z/4.))*b.w*rim,ti=(.05+.42*near+(a.w-.5)*.30*exp(-a.z/4.))*b.w; float y=0.,t=0.; if(uQ>0.&&tt>0.){ float v=(1.6+3.4*a.w)*exp(-a.z/5.)*b.w*rim+.36*b.w,T=2.*v/9.8+.001; float u=min(tt/T,1.); y=v*tt*step(tt,T)-4.9*tt*tt*step(tt,T)+rest*smoothstep(0.,.45,u); t=ti*smoothstep(0.,.6,u)+sin(tt*13.+a.w*20.)*.10*b.w*(1.-u); float s2=tt-T; if(s2>0.) y+=abs(sin(s2*16.))*exp(-s2*7.)*.10*b.w; } else y=uRk*(a.w-.3)*.10*b.w*sin(uRk*40.+a.w*50.);
      vec3 ax=normalize(vec3(-b.y,0.,b.x)+1e-4); vec3 d=q-vec3(a.x,0.,a.y); d=rt(d,ax,t); d=rt(d,normalize(vec3(b.x,0.,b.y)+1e-4),(b.z-.5)*t*.9); q=vec3(a.x,y,a.y)+d; tl=t*(b.x*.6+b.y*.4); gl_Position=projectionMatrix*viewMatrix*vec4(q+uO,1.); }`, GS + `in vec2 p; in float sd,tl,yy; void main(){ vec3 c=gnd(p); c*=clamp(1.-tl*.9,.35,1.15); float st=nz(vec2((p.x-p.y)*.55,yy*.10+p.x*.05)),s2=nz(vec2((p.x+p.y)*1.7,yy*.22)); c=mix(c,vec3(.05+.62*smoothstep(.44,.70,st*.6+s2*.4)*smoothstep(-1.15,-.05,yy)),sd); o=vec4(min(c,1.),1.); }`, gu, { depthWrite: true }), -45); L.slab.visible = L.pit.visible = L.hand.visible = false; }
  // 往主峰裂過去的那條大縫
  { const p = [], t = [], ix = []; let n = 0; const line = (x, z, a, zE, w0, k) => { const b = n; let m = 0; while (z < zE && m < 90) { const u = clamp((z - 8.9) / 97), w = (w0 + u * 4.4) * k * (.45 + R() * .95) * (m ? 1 : .2) * clamp((zE - z) / 3 + .1); for (const s of [-1, 1]) { p.push(x + s * w * .5 * (.6 + R() * .8), .014 + u * .04, z); t.push(s, u, z); } if (m) { const q = b + m * 2; ix.push(q - 2, q - 1, q, q - 1, q + 1, q); } n += 2; m++; const st = .30 + z * .030; a = clamp(a + (R() - .5) * 2.1 - x * .012, -1.1, 1.1); if (k > .9 && R() < .34) kids.push([x, z, a > 0 ? -1 : 1, z + 2 + R() * (5 + z * .22), w0 * .6]); x += Math.sin(a) * st * 1.15; z += Math.cos(a) * st; } }, kids = []; line(.12, 8.9, 0, 106, .42, 1); for (const c of kids) line(...c, .45); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('a', new THREE.Float32BufferAttribute(t, 3)); g.setIndex(ix); L.ck = { uG: { value: 0 } }; L.crack = add_(g, mat(`in vec3 a; out vec3 v; uniform vec3 uO; void main(){ v=a; gl_Position=projectionMatrix*viewMatrix*vec4(position+uO,1.); }`, `uniform float uG; in vec3 v; void main(){ if(v.z>uG) discard; float e=1.-smoothstep(.72,1.,abs(v.x)); o=vec4(vec3(.03),max(e,.12)*smoothstep(0.,1.5,uG-v.z+.3)); }`, L.ck), -43); }
  // 主峰崩下來的大石頭
  { const n = 34, g = new THREE.InstancedBufferGeometry(); g.index = PL.index; g.setAttribute('position', PL.attributes.position); g.setAttribute('uv', PL.attributes.uv); const a = new Float32Array(n * 4), b = new Float32Array(n * 4); for (let i = 0; i < n; i++) { a.set([(R() - .5) * 30, 18 + R() * 62, 2.6 + R() * R() * 9, R() * 2.2], i * 4); b.set([(R() - .5) * 15, 3 + R() * 9, (R() - .5) * 3.4, Math.floor(R() * 3)], i * 4); } g.setAttribute('a', new THREE.InstancedBufferAttribute(a, 4)); g.setAttribute('b', new THREE.InstancedBufferAttribute(b, 4)); g.instanceCount = n; L.ru = { tX: { value: TX.rock }, uB: { value: -1 } };
    L.rocks = add_(g, mat(`in vec4 a,b; uniform vec3 uO; uniform float uB; out vec2 q; out float al; void main(){ float t=uB-a.w; vec3 c=uO+vec3(a.x,a.y,106.); al=step(0.,uB-a.w); t=max(t,0.); c+=vec3(b.x*t,b.y*t-8.6*t*t,-t*9.); al*=smoothstep(-3.,4.,c.y); vec3 f=normalize(cameraPosition-c),r=normalize(cross(vec3(0.,1.,0.),f)),u=cross(f,r); float w=b.z*t+a.x,C=cos(w),S=sin(w); vec2 p=mat2(C,S,-S,C)*position.xy*a.z; q=vec2((b.w+uv.x)/3.,uv.y); gl_Position=projectionMatrix*viewMatrix*vec4(c+r*p.x+u*p.y,1.); }`, `uniform sampler2D tX; in vec2 q; in float al; void main(){ vec4 t=texture(tX,q); t.a*=al; if(t.a<.02) discard; o=t; }`, L.ru), -69); L.rocks.visible = false; }
  // 驚起來的鳥
  { const n = 22, g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute([-1, 0, 0, -.5, .10, 0, 0, 0, 0, -.45, .02, 0, .5, .10, 0, 1, 0, 0, .45, .02, 0], 3)); g.setIndex([0, 1, 3, 1, 2, 3, 2, 4, 6, 4, 5, 6]); const a = new Float32Array(n * 4); for (let i = 0; i < n; i++) { const A = lerp(-75, 75, R()), r = 15 + R() * 34; a.set([Math.sin(A * D2) * r, 6 + R() * 6, Math.cos(A * D2) * r, R()], i * 4); } g.setAttribute('a', new THREE.InstancedBufferAttribute(a, 4)); g.instanceCount = n; L.bu = { uB: { value: -1 } }; L.birds = add_(g, mat(`in vec4 a; uniform vec3 uO; uniform float uB,uT; void main(){ float t=max(uB-a.w*.5,0.); vec3 c=uO+a.xyz+vec3((a.w-.5)*14.*t,3.4*t+sin(t*2.+a.w*9.)*.5,t*(6.+a.w*5.)); float fl=sin(uT*(13.+a.w*6.)+a.w*40.); vec3 f=normalize(cameraPosition-c),r=normalize(cross(vec3(0.,1.,0.),f)),u=cross(f,r); vec2 p=position.xy*vec2(.62,1.); p.y+=abs(position.x)*fl*.42; p*=.75+a.w*.5; gl_Position=projectionMatrix*viewMatrix*vec4(c+r*p.x+u*p.y,uB>a.w*.5?1.:0.); }`, `void main(){ o=vec4(vec3(.05),1.); }`, L.bu), -42); L.birds.visible = false; }
  fxInit(add_); E.sc.add(L.g); return L;
}
// ================= 墨：筆掃、潑墨 =================
let FX = null; const NS = 7, NP = 40, NB = 64;
function fxInit(add_) {
  FX = { s: [], b: [], bi: 0, si: 0 };
  for (let i = 0; i < NS; i++) { const g = new THREE.BufferGeometry(), p = new THREE.BufferAttribute(new Float32Array(NP * 2 * 3), 3).setUsage(THREE.DynamicDrawUsage), t = new Float32Array(NP * 2 * 2), ix = []; for (let k = 0; k < NP; k++) { t.set([k / (NP - 1), 0, k / (NP - 1), 1], k * 4); if (k < NP - 1) { const a = k * 2; ix.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } } g.setAttribute('position', p); g.setAttribute('uv', new THREE.BufferAttribute(t, 2)); g.setIndex(ix); const u = { tX: { value: TX.sweep }, uK: { value: new THREE.Vector4(0, 0, 0, 0) }, uCo: { value: V3([1, 1, 1]) } }; const m = add_(g, mat(`out vec2 q; void main(){ q=uv; gl_Position=projectionMatrix*viewMatrix*vec4(position,1.); }`, `uniform sampler2D tX; uniform vec4 uK; uniform vec3 uCo; in vec2 q; void main(){ float u=q.x; if(u>uK.x) discard; vec2 t=vec2(mix(.012,.985,clamp(u/max(uK.x,.02),0.,1.)*mix(1.,1.,uK.x)),1.-(uK.z+mix(.06,.94,q.y))/3.); vec4 c=texture(tX,t); float dry=nz(vec2(q.x*1.9+uK.w,q.y*.55+uK.w*.3)); float a=c.a*(1.-smoothstep(dry-.18,dry+.10,uK.y*1.25-.12)); if(a<.01) discard; o=vec4(mix(c.rgb*.38,vec3(1.)-(1.-uCo)*(1.-c.rgb*.5),step(uCo.r,.999)),a); }`, u, { depthTest: true }), 20 + i); m.visible = false; m.u = u; FX.s.push({ m, p, on: 0 }); }
  { const g = new THREE.InstancedBufferGeometry(); g.index = PL.index; g.setAttribute('position', PL.attributes.position); g.setAttribute('uv', PL.attributes.uv); FX.a = new Float32Array(NB * 4); FX.c = new Float32Array(NB * 4); const I = (x) => { const q = new THREE.InstancedBufferAttribute(x, 4); q.setUsage(THREE.DynamicDrawUsage); return q; }; g.setAttribute('a', I(FX.a)); g.setAttribute('c', I(FX.c)); g.instanceCount = NB; FX.g = g; for (let i = 0; i < NB; i++) FX.b.push(null);
    add_(g, mat(`in vec4 a,c; out vec2 q; out vec2 k; void main(){ float s=sin(c.y),C=cos(c.y); vec2 p=mat2(C,s,-s,C)*position.xy*a.w; vec3 w=a.xyz; if(c.w>.5) w+=vec3(p.x,.02,p.y); vec4 v=viewMatrix*vec4(w,1.); if(c.w<.5) v.xy+=p; float i=mod(c.x,4.); q=(vec2(mod(i,2.),floor(i/2.))+uv)*.5; k=vec2(c.z,c.x); gl_Position=projectionMatrix*v; }`, `uniform sampler2D tX; in vec2 q,k; void main(){ if(k.x<=0.) discard; if(k.y>7.5){ vec2 u=fract(q*2.)*2.-1.; float r=length(u); float n=fb(q*.9+k.y*.137),n3=nz(q*3.1+k.y*.31); float b=1.-smoothstep(.15,.98,r+(n-.5)*1.5); float a=b*clamp(k.x,0.,1.)*.86; if(a<.01) discard; float e=smoothstep(.0,.5,b)*(1.-smoothstep(.45,1.,b)); o=vec4(vec3(mix(.70,.20,smoothstep(.35,.66,n*.7+n3*.3))-e*.10),a); return; } vec4 t=texture(tX,q); float a=t.a*clamp(k.x,0.,1.); if(k.y>3.5) t.rgb=mix(vec3(.80,.20,.13),vec3(1.),t.r*.4); if(a<.012) discard; o=vec4(t.rgb,a); }`, { tX: { value: TX.splat } }), 18); }
}
/** 潑墨：p 世界座標、s 大小（公尺）、o.T 多久乾掉、o.g 1＝潑在地上、o.v 往外飛、o.red 朱砂 */
export const splat = (p, s, o = {}) => { if (!FX) return; FX.bi = (FX.bi + 1) % NB; FX.b[FX.bi] = { p: [...p], s, t: 0, T: o.T ?? .9, g: o.g ? 1 : 0, r: R() * 6.28, i: Math.floor(R() * 4) + (o.sm ? 8 + 4 * Math.floor(R() * 9) : o.red ? 4 : 0), v: o.v || [0, 0, 0], gr: o.gr ?? .25, a: o.a ?? 1, k: o.k ?? .07 }; };
export const burst = (p, n, s, sp, o = {}) => { for (let i = 0; i < n; i++) { const a = R() * 6.283, e = R() * .9 - .1, q = sp * (.4 + R() * .9); splat(p, s * (.45 + R() * .8), { ...o, T: (o.T ?? .9) * (.7 + R() * .6), v: [Math.cos(a) * Math.cos(e) * q + (o.d?.[0] || 0), Math.sin(e) * q + (o.d?.[1] || 0), Math.sin(a) * Math.cos(e) * q + (o.d?.[2] || 0)] }); } };
/** 一筆：f(0..1) 給筆走到哪裡（世界座標）；w 筆寬、T 畫多久、life 留多久；side 固定筆寬方向（不給就面對鏡頭） */
export const stroke = (f, w, o = {}) => { if (!FX) return null; const q = FX.s[FX.si = (FX.si + 1) % NS]; Object.assign(q, { on: 1, f, w, t: 0, T: o.T ?? .18, L: o.life ?? .55, row: o.row ?? 0, side: o.side, live: 0, P: null }); q.m.u.uK.value.set(0, 0, q.row, R() * 9); q.m.u.uCo.value.set(...(o.red ? [.82, .20, .13] : [1, 1, 1])); return q; };
/** 跟著手（或刀）畫的一筆：get() 每一格給位置 */
export const trace = (get, w, o = {}) => { const q = stroke(() => [0, 0, 0], w, { ...o, T: 9 }); if (q) { q.live = 1; q.get = get; q.P = []; } return q; }; export const lift = q => { if (q && q.live) { q.live = 0; q.t = 0; q.T = .0001; } };
const camP = () => { const c = E.cam.position; return [c.x, c.y, c.z]; };
function ribbon(q, P, k) { const n = P.length, A = q.p.array, C = camP(); for (let i = 0; i < NP; i++) { const u = i / (NP - 1) * (n - 1), a = Math.min(n - 2, Math.floor(u)), t = u - a, p = [0, 1, 2].map(j => lerp(P[a][j], P[a + 1][j], t)), a0 = P[Math.max(0, a - 1)], b0 = P[Math.min(n - 1, a + 2)], d = sub(b0, a0); let s = q.side ? q.side : cross(d, sub(C, p)); const l = len(s); s = l > 1e-6 ? mul(s, 1 / l) : [0, 1, 0]; const w = q.w * .5; for (const e of [-1, 1]) { const o = (i * 2 + (e > 0 ? 1 : 0)) * 3; A[o] = p[0] + s[0] * w * e; A[o + 1] = p[1] + s[1] * w * e; A[o + 2] = p[2] + s[2] * w * e; } } q.p.needsUpdate = true; }
function fxStep(d) {
  for (const q of FX.s) { if (!q.on) { q.m.visible = false; continue; } q.t += d; const K = q.m.u.uK.value; if (q.live) { const p = q.get(), P = q.P; if (!P.length || len(sub(p, P[P.length - 1])) > .03) P.push([...p]); else P[P.length - 1] = [...p]; if (P.length > 48) P.shift(); q.m.visible = P.length > 2; if (P.length > 2) ribbon(q, P); K.x = 1; K.y = 0; continue; }
    if (q.P) { if (q.P.length < 3) { q.on = 0; q.m.visible = false; continue; } } else if (!q.B) { } const u = clamp(q.t / q.T), a = clamp((q.t - q.T) / q.L); if (!q.P) { const P = []; for (let i = 0; i <= 24; i++) P.push(q.f(i / 24)); ribbon(q, P); } else ribbon(q, q.P); K.x = q.P ? 1 : 1 - (1 - u) * (1 - u); K.y = a; q.m.visible = true; if (a >= 1) { q.on = 0; q.m.visible = false; } }
  for (let i = 0; i < NB; i++) { const b = FX.b[i], o = i * 4; if (!b) { FX.c[o + 2] = 0; continue; } b.t += d; const u = b.t / b.T; if (u >= 1) { FX.b[i] = null; FX.c[o + 2] = 0; continue; } const e = Math.exp(-d * 3.4); for (let j = 0; j < 3; j++) { b.p[j] += b.v[j] * d; b.v[j] *= e; } if (!b.g && b.i < 8 && b.p[1] > .1) b.v[1] -= 3.4 * d; const s = b.s * (1 - Math.exp(-b.t / b.k)) * (1 + b.gr * u); FX.a.set([b.p[0], b.p[1], b.p[2], s], o); FX.c.set([b.i, b.r, b.a * (1 - ss(.55, 1, u)) * 1.0, b.g], o); } FX.g.attributes.a.needsUpdate = FX.g.attributes.c.needsUpdate = true; }
// ================= 開場、收場 =================
let sv = null; export const on = () => !!sv, at = (x, z, y = 0) => [O[0] + x, y, O[2] + z], set = () => L, U_ = US;
/** 換到紙上：藏掉原本的世界，地變平；回傳之前的樣子，收場時還原 */
export function enter() {
  build(); const keep = new Set([L.g, E.DU.m, E.BI.m, ...E.L.map(p => p.C.group)]), hid = []; for (const c of E.sc.children) if (!keep.has(c) && c.visible) { c.visible = false; hid.push(c); } sv = { hid, map: { ...MAP }, after: E.after, sky: [...E.cam.layers.mask ? [] : []], rock: E.ROCK.splice(0, E.ROCK.length), ink: E.gfx.P.inkS.value.clone() }; Object.assign(MAP, { gh: () => 0, sh: () => 0, bound: null, clampIn: null }); L.g.visible = true; reset(); E.gfx.P.inkS.value.set(1, 0, 0, 0); const a0 = E.after; E.after = (d, r) => { a0?.(d, r); step(d, r); }; E.DU.reset(); E.BI.reset(); }
export function leave() { if (!sv) return; for (const c of sv.hid) c.visible = true; for (const k of Object.keys(MAP)) if (!(k in sv.map)) delete MAP[k]; Object.assign(MAP, sv.map); E.ROCK.push(...sv.rock); E.after = sv.after; L.g.visible = false; E.gfx.P.inkS.value.set(0, 0, 0, 0); E.DU.reset(); E.BI.reset(); sv = null; for (const q of FX.s) q.on = 0, q.m.visible = false; FX.b.fill(null); document.querySelector('#inkT')?.remove(); }
/** 最後一掌之後再演一次也要能復原 */
export function reset() { US.uQ.value = -1; US.uDk.value = 0; US.uPr.value = 0; US.uRk.value = 0; US.uWv.value.set(0, 1, 0, 0); L.ho.value.w = 0; L.slab.visible = L.pit.visible = L.hand.visible = L.crack.visible = false; L.ck.uG.value = 0; for (const m of L.main) { m.u.uR.value = 0; m.u.uZ.value.z = m.u.uZ.value.w = 0; m.u.uC.value.z = 0; m.u.uC.value.y = 0; m.visible = true; } for (const m of [...L.fort, ...L.near, ...L.pk]) { m.u.uR.value = 0; m.u.uZ.value.w = 0; m.visible = true; } L.cu.uWatch.value.set(0,0); L.cu.uPulse.value.z=-50; L.lastHit=G.hitP; L.cu.uK.value.set(0, 0, 0, 1); L.crowd.visible = true; L.rocks.visible = L.birds.visible = false; L.ru.uB.value = L.bu.uB.value = -1; L.bm = 0; L.tk = -1; }
const shL = []; function step(d, rd) {
  const watch=L.cu.uWatch.value, old=E.pw.old;
  if(old?.on) {
    const actor=old.pelvis(), other=G.vo?.impact?.on?G.vo.impact.pelvis():actor;
    const s=1-Math.exp(-6*d);
    watch.x+=((actor[0]+other[0])*.5-O[0]-watch.x)*s;
    watch.y+=((actor[2]+other[2])*.5-O[2]-watch.y)*s;
  }
  if(G.hitP && G.hitP!==L.lastHit) {
    L.lastHit=G.hitP;
    L.cu.uPulse.value.set(G.hitP[0]-O[0],G.hitP[2]-O[2],US.uT.value);
  }
  US.uT.value += d; if (US.uQ.value >= 0) { US.uQ.value += d; US.uPr.value=ss(.14,.67,US.uQ.value); fall(US.uQ.value); } if (L.bu.uB.value >= 0) L.bu.uB.value += d; let i = 0, feet=0;
  for (const p of E.L) {
    if (!p.on || i > 5) continue;
    for(const side of 'LR'){
      const ankle=p.bone('foot'+side),toe=p.bone('toe'+side);
      const y=ankle[1]-p.r.h[side].ah;
      if(y>.095 && toe[1]>.105) continue;
      const dx=toe[0]-ankle[0],dz=toe[2]-ankle[2];
      const heel=lerp(-.28,.92,ss(.02,.1,y)), end=lerp(1.17,.22,ss(.065,.145,toe[1]));
      if(end<=heel)continue;
      US.uSole.value[feet++].set(ankle[0]-O[0]+heel*dx,ankle[2]-O[2]+heel*dz,(end-heel)*dx,(end-heel)*dz);
    }
     const q = p.pelvis(), y = Math.max(0, q[1] - .9), lay = q[1] < .5; US.uSh.value[i++].set(q[0] - O[0], q[2] - O[2], lay ? 1.0 : .62 + y * .12, 1 / (1 + y * .9)); } for(;feet<12;feet++)US.uSole.value[feet].set(0,0,0,0); for (; i < 6; i++) US.uSh.value[i].set(0, 0, 0, 0); const t = US.uT.value; for (const m of L.near) if (m.tree && US.uQ.value < 0) m.u.uR.value = Math.sin(t * .9 + m.u.uP.value.x) * .008 * (1 + (G.inkW || 0) * 6); fxStep(d); }
/** 地崩：把地換成會裂的那一塊 */
export const quake = () => { L.ho.value.w = 1; L.slab.visible = L.pit.visible = L.hand.visible = L.crack.visible = true; US.uQ.value = 0; };
export const world = p => [p[0] - O[0], p[1], p[2] - O[2]];
/** 崩：t＝掌落下之後幾秒。寨子一截一截倒、松樹倒、崖滑下去，裂縫跑到主峰，主峰從中間裂開垮下來 */
export const MT = 3.62;   // 主峰開始裂的時刻
function fall(t) {
  L.ck.uG.value = t < .36 ? 0 : 8.9 + 98 * Math.pow(clamp((t - .36) / (MT - .3)), 1.3);
  L.fort.forEach((m, i) => { const d = .62 + Math.abs(i - 4) * .13 + (i % 2) * .10, u = Math.max(0, t - d), s = i < 4 ? 1 : i > 4 ? -1 : .25; m.u.uR.value = s * Math.min(1.5, .30 * u + 1.5 * u * u) + (u > 0 ? Math.sin(u * 30) * .02 * Math.exp(-u * 3) : 0); m.u.uZ.value.w = (u > 0 ? Math.sin(Math.min(u * 9, 3.14)) * .8 : 0) - Math.min(7, 2.4 * u * u); m.visible = u < 2.4; });
  L.near.forEach((m, i) => { const p = m.u.uP.value, r = Math.hypot(p.x, p.z), u = Math.max(0, t - r / 24 - .1); if (m.tree) m.u.uR.value = (p.x > 0 ? -1 : 1) * Math.min(1.42, .25 * u + 1.3 * u * u); else if (r < 12) { m.u.uZ.value.w = Math.max(-.2, 5.4 * u - 6.5 * u * u) * (u > 0 ? 1 : 0); m.u.uR.value = (i % 2 ? 1 : -1) * Math.min(.75, u * 1.1); } else { m.u.uR.value = (p.x > 0 ? -1 : 1) * Math.min(.42, .10 * u * u); m.u.uZ.value.w = -Math.min(13, 1.9 * u * u); } });
  { const u = t - MT; if (u > 0) { const c = clamp(u / .55), e = Math.max(0, u - .55), q = e * e; for (const m of L.main) { const s = m.u.uC.value.x; m.u.uC.value.z = c; m.u.uZ.value.z = s * (c * .5 + (s > 0 ? 1.9 : 1.1) * q); m.u.uZ.value.w = -(s > 0 ? 6.4 : 3.2) * q; m.u.uR.value = -s * Math.min(.9, (s > 0 ? .052 : .034) * q); } if (e > 0 && !L.bm) { L.bm = 1; L.rocks.visible = true; L.ru.uB.value = 0; } if (L.bm) L.ru.uB.value = e; } }
  for (const m of L.pk) { const a = m.az > 180 ? m.az - 360 : m.az, u = t - MT - .8 - Math.abs(a) * .016; if (Math.abs(a) < 70 && u > 0) { m.u.uR.value = (a > 0 ? -1 : 1) * .022 * u * u; m.u.uZ.value.w = -2.1 * u * u; } else m.u.uZ.value.z = t > .3 && t < 7 ? Math.sin(t * 41 + a) * .25 * Math.min(1, t) : 0; }
  // 一圈一圈的墨浪，還有山腳噴起來的墨
  US.uWv.value.x = .6 + t * 24; US.uWv.value.y = 1.2 + t * 3; US.uWv.value.z = ss(.05,.28,t)*Math.max(0, 1.1 - t * .7); const k = Math.floor(t * 14); if (k !== L.tk) { L.tk = k; const r = 1 + t * 24; if (r < 46) for (let i = 0; i < 3; i++) { const a = R() * 6.283; splat([O[0] + Math.sin(a) * r, .3 + R(), O[2] + Math.cos(a) * r], (i ? 2.2 : 1.1) + r * .11, { T: i ? 1.5 : .8, v: [Math.sin(a) * 5, 2 + R() * 4, Math.cos(a) * 5], sm: i ? 1 : 0, gr: .6 }); } const u = t - MT - .5; if (u > 0 && u < 3.4 && k % 2 === 0) { splat([O[0] + (R() - .5) * 52, 1 + R() * 8, O[2] + 99], 24 + R() * 22, { T: 3.0, v: [(R() - .5) * 20, 12 + R() * 16, -8], k: .5, gr: .7, sm: 1 }); if (k % 4 === 0) splat([O[0] + (R() - .5) * 40, 6 + R() * 14, O[2] + 98], 9 + R() * 12, { T: 1.3, v: [(R() - .5) * 22, 16 + R() * 14, -6], k: .2 }); } }
}
export const birds = () => { L.birds.visible = true; L.bu.uB.value = 0; };
/** 日頭挪位置、變大小（拍人影用） */
export const sun = (a = -7, e = 21, r = .125) => { const v = norm([Math.sin(a * D2), Math.tan(e * D2), Math.cos(a * D2)]); L.sun.value.set(v[0], v[1], v[2], r); };
