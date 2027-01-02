// 角色：讀檔、材質、布料、頭髮的顯示
import { get } from './net.js'; import * as THREE from 'three';
import { U, COMMON, LIT, SKINV, SHEETV } from './glsl.js';
// 遮罩：r 有沒有人、g 身體哪一塊、ba 表面朝哪（水墨的輪廓和濃淡靠它）
const OCT = 'vec2 oc_(vec3 n){ n/=abs(n.x)+abs(n.y)+abs(n.z); vec2 e=n.z>=0.?n.xy:(1.-abs(n.yx))*vec2(n.x>=0.?1.:-1.,n.y>=0.?1.:-1.); return e*.5+.5; } vec4 mk_(vec3 n,vec3 p,float id){ n=normalize(n); if(dot(n,cameraPosition-p)<0.) n=-n; return vec4(1.,id/255.,oc_(n)); }';
const TANGENT = `mat3 cotan(vec3 N,vec3 p,vec2 uv){ vec3 dp1=dFdx(p),dp2=dFdy(p); vec2 du1=dFdx(uv),du2=dFdy(uv); vec3 a=cross(dp2,N),b=cross(N,dp1); vec3 T=a*du1.x+b*du2.x,B=a*du1.y+b*du2.y; float m=inversesqrt(max(max(dot(T,T),dot(B,B)),1e-20)); return mat3(T*m,B*m,N); }`;
function depOf(vs, dfs, pid, fl = 0) { const nrm = /out vec3 [^;]*\bvN\b/.test(vs) && /out vec3 [^;]*\bvP\b/.test(vs), i = vs.lastIndexOf('gl_Position='), sk = vs.includes('mat4x3 bone()'), j = vs.indexOf('void main()'); if (!nrm) return { vertexShader: vs, fragmentShader: dfs || 'precision highp float; layout(location=0) out vec4 o; void main(){o=vec4(1.);}' };
  const v = vs.slice(0, j) + 'flat out float vId; ' + (sk ? 'uniform float uPid[64]; ' : '') + vs.slice(j, i) + (pid || !sk ? `vId=${(pid || 18).toFixed(1)}; ` : '{ int k_=0; for(int i_=1;i_<4;i_++) if(bw[i_]>bw[k_]) k_=i_; vId=uPid[int(bi[k_]+.5)]+' + fl.toFixed(1) + '; } ') + vs.slice(i);
  const has = dfs ? t => new RegExp('in [^;]*\\b' + t + '\\b').test(dfs) : () => 0, dc = ['vN', 'vP'].filter(t => !has(t)).map(t => `in vec3 ${t}; `).join('') + 'flat in float vId; ' + OCT;
  // 同一張法線貼圖也供水墨遮罩取樣，細小皺褶不再被骨架的粗法線抹掉。
  const hand=fl===128 && vs.includes('out float vWk'), wear=fl===64 && vs.includes('vWu') && sk;
  if(!dfs && (hand || wear)) {
    const uv=hand?'vUv':'vWu', map=hand?'uHn':'uWn';
    return {vertexShader:v,fragmentShader:`precision highp float;
      ${dc} ${TANGENT}
      in vec2 ${uv}; uniform sampler2D ${map};
      layout(location=0) out vec4 o;
      void main(){
        vec3 n=normalize(vN);
        vec2 xy=(texture(${map},${uv}).xy*2.-1.)*${hand?'vec2(.78)':'vec2(.68,-.68)'};
        xy*=1.-.72*smoothstep(1.5,5.,distance(vP,cameraPosition));
        vec3 n1=cotan(n,vP,${uv})*vec3(xy,sqrt(max(.08,1.-dot(xy,xy))));
        // 手掌網格延至前臂。整片按手部著色，避免手腕骨權重邊界形成鋸齒。
        o=mk_(dot(n1,n1)>.01?n1:n,vP,${hand?'(vId<148.?(vId<136.?148.:168.):vId)':'vId'});
      }`};
  }
  if (!dfs) return { vertexShader: v, fragmentShader: 'precision highp float; ' + dc + ' layout(location=0) out vec4 o; void main(){ o=mk_(vN,vP,vId); }' };
  const m = dfs.indexOf('void main()'); return { vertexShader: v, fragmentShader: dfs.slice(0, m) + dc + dfs.slice(m).replace(/o=vec4\(1\.\);/, 'o=mk_(vN,vP,vId);') }; }
import { FACE_VERT, FACE_UV, FACE_PAINT, FACE_HURT, Face } from './face.js'; import { Rig } from './rig.js'; import { qr } from './m.js'; import { Cloth } from './cloth.js'; import { HCAP } from './caps.js';
const V3 = (r, g, b) => new THREE.Vector3(r, g, b), V4 = (a, b, c, d) => new THREE.Vector4(a, b, c, d);
//            底色               花紋色            粗糙 花紋粗糙 金屬 花紋金屬  貼圖層 每公尺幾格 絨光 透光
const MT = {
  robe: [[.118, .172, .200], [.185, .262, .295], .66, .36, 0, 0, 1, 6.2, .55, .42], trim: [[.012, .020, .042], [.62, .62, .63], .60, .34, 0, .75, 2, 9.5, .3, .05], white: [[.52, .505, .465], [.52, .505, .465], .8, .8, 0, 0, 0, 24, .4, .5], brocade: [[.014, .022, .046], [.17, .19, .24], .55, .32, 0, .6, 3, 9, .3, 0],
  silver: [[.74, .74, .76], [.40, .40, .43], .27, .5, 1, 1, 5, 12, 0, 0], leather: [[.040, .020, .011], [.075, .038, .020], .52, .42, 0, 0, 4, 7, 0, 0], jade: [[.12, .40, .25], [.2, .5, .33], .12, .12, 0, 0, 0, 1, 0, .8], trouser: [[.017, .021, .029], [.02, .025, .034], .85, .8, 0, 0, 0, 20, .4, 0],
  boot: [[.013, .012, .013], [.022, .020, .020], .5, .42, 0, 0, 4, 5, .1, 0], sole: [[.42, .39, .33], [.42, .39, .33], .9, .9, 0, 0, 0, 20, 0, 0], lacquer: [[.012, .007, .008], [.02, .01, .01], .16, .16, 0, 0, 0, 1, 0, 0], wrap: [[.030, .048, .070], [.07, .10, .135], .8, .55, 0, 0, 6, 16, .2, 0],
  coat: [[.024, .018, .015], [.048, .035, .026], .88, .8, 0, 0, 7, 6, .35, .12], vest: [[.052, .016, .012], [.088, .026, .018], .82, .7, 0, 0, 7, 8, .4, .1], sash: [[.105, .020, .011], [.155, .036, .017], .75, .6, 0, 0, 7, 10, .5, .2], iron: [[.42, .41, .40], [.20, .19, .18], .36, .62, 1, 1, 5, 7, 0, 0], fur: [[.017, .012, .009], [.030, .021, .015], .95, .9, 0, 0, 4, 9, 1, .2], steel: [[.60, .61, .63], [.52, .53, .55], .24, .34, 1, 1, 5, 1.2, 0, 0], cord: [[.13, .02, .012], [.2, .04, .02], .7, .6, 0, 0, 6, 30, .3, .1]
}, MN = Object.keys(MT);
let TA = null, HT = null;
export const matU = () => ({ mA: { value: MN.map(k => V4(...MT[k][0], MT[k][2])) }, mB: { value: MN.map(k => V4(...MT[k][1], MT[k][3])) }, mC: { value: MN.map(k => V4(MT[k][4], MT[k][5], MT[k][6], MT[k][7])) }, mD: { value: MN.map(k => V4(MT[k][8], MT[k][9], 0, 0)) } });
async function bin(u) { const s = atob((await get(u)).b64), n = s.length, o = new Uint8Array(n); for (let i = 0; i < n; i++) o[i] = s.charCodeAt(i); return o.buffer; }
export async function img(u) { return createImageBitmap(await get(u, 'blob'), { premultiplyAlpha: 'none', colorSpaceConversion: 'none' }); }
export async function tex(u, o = {}) { const t = new THREE.Texture(await img(u)); t.flipY = false; t.colorSpace = o.srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.wrapS = t.wrapT = o.clamp ? THREE.ClampToEdgeWrapping : THREE.RepeatWrapping; t.anisotropy = o.an || 4; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.needsUpdate = true; return t; }
export async function fabrics(base) {
  const n = 8, S = 512, d = new Uint8Array(S * S * 4 * n), I = await Promise.all([...Array(n)].map((_, i) => img(`${base}t${i}.webp`))), c = document.createElement('canvas'); c.width = c.height = S; const g = c.getContext('2d', { willReadFrequently: true }); I.forEach((im, i) => { g.drawImage(im, 0, 0, S, S); d.set(g.getImageData(0, 0, S, S).data, i * S * S * 4); });
  TA = new THREE.DataArrayTexture(d, S, S, n); TA.wrapS = TA.wrapT = THREE.RepeatWrapping; TA.minFilter = THREE.LinearMipmapLinearFilter; TA.magFilter = THREE.LinearFilter; TA.generateMipmaps = true; TA.anisotropy = 8; TA.needsUpdate = true; return TA;
}
const GASH = /*glsl*/`uniform vec4 uGa[6],uGb[6]; float gashD(out float st){ float g=0.; st=0.; for(int i=0;i<6;i++){ if(uGb[i].w<=0.) continue; if(vB0.z<.0) continue; vec3 a=vec3(uGa[i].xy,0.),b=vec3(uGb[i].xy,0.),q=b-a,r=vec3(vB0.xy,0.)-a; float t=clamp(dot(r,q)/max(dot(q,q),1e-6),0.,1.); float d=length(r-q*t),w=uGa[i].w*(.25+.9*sin(3.14159*clamp(t*.96+.02,0.,1.)))*(.75+.5*vn(vB0.xy*90.+float(i)*7.)); g=max(g,uGb[i].w*smoothstep(w*1.12,w*.72,d)); float e=w*3.4+.012+.03*vn(vB0.xy*38.+3.)*step(.2,t); vec3 dr=r-q*t; float dd=length(dr*vec3(1.,dr.y<0.?.42:1.,1.)); st=max(st,uGb[i].w*smoothstep(e,e*.25,dd)); } return g; }
`;
// 掌壓在身上：以掌為中心往外拉出去的褶線、掌邊的暗影
const CREASE = /*glsl*/`uniform vec4 uDn[2]; uniform vec4 uDd; float crease(vec3 vP){ float s=0.; for(int i=0;i<2;i++){ float k=min(1.,uDn[i].w/.040); if(k<=0.) continue; vec3 q=vP-uDn[i].xyz; float al=dot(q,uDd.xyz); if(al>.14) continue; q-=uDd.xyz*al; float r=length(q); if(r>.34) continue; vec3 e=normalize(cross(uDd.xyz,vec3(0.,1.,0.))); float a=atan(q.y,dot(q,e)),w=a*5.5+1.7*sin(a*2.+1.)+r*5.; float l=pow(1.-abs(sin(w)),5.)*smoothstep(.060,.095,r)*smoothstep(.31,.12,r); float c=smoothstep(.125,.070,r)*.55; s=max(s,k*max(l*.85,c)); } return s; }
`;
// 人身上的立體感：身體各部位互相擋掉的天光（手臂貼著身體、下巴底下、兩腿之間），還有背後一道把輪廓切出來的光
const FORM = /*glsl*/`uniform vec4 uCa[13],uCb[13]; float gCt=1.; float capAO(vec3 p,vec3 n){ float a=1.; for(int i=0;i<13;i++){ vec4 A=uCa[i],B=uCb[i]; if(A.w<=0.) continue; vec3 e=B.xyz-A.xyz,d=p-A.xyz; float t=clamp(dot(d,e)/max(dot(e,e),1e-6),0.,1.); vec3 v=A.xyz+e*t-p; float l2=dot(v,v),r=mix(A.w,B.w,t); if(l2>r*r*20.) continue; float l=sqrt(l2),c=dot(n,v)/max(l,1e-4); a*=1.-.90*clamp(c*1.15-.06,0.,1.)*min(1.,r*r/l2)*smoothstep(20.,8.,l2/(r*r)); gCt*=1.-.62*clamp(c*1.3,0.,1.)*exp(-max(l-r,0.)/.022)*step(r,l+.03); } gCt=max(gCt,.30); return max(a,.34); }
vec3 rimL(vec3 N,vec3 V,vec3 al,float ao){ float f=1.-max(dot(N,V),0.),k=smoothstep(.10,.80,dot(N,uRim.xyz))*smoothstep(.42,.98,f); vec3 c=amb(vec3(uRim.x,.55,uRim.z))*1.25+uSunC*.030*uDim; return (al*1.9+.030)*c*k*uRim.w*mix(.25,1.,ao); }
`;
const CLOTHF = /*glsl*/`
#ifndef SHEET
in vec3 vB0;
${GASH}
${CREASE}
#endif
uniform vec4 uKey; uniform vec3 uKeyC; vec3 keyL(vec3 n){ float d=max(dot(n,uKey.xyz)*.66+.34,0.); return uKeyC*uKey.w*d*d*1.42; }
uniform sampler2DArray uTA; uniform vec4 mA[${MN.length}],mB[${MN.length}],mC[${MN.length}],mD[${MN.length}]; uniform float uTear;
in vec3 vP,vN; in vec2 vUv; flat in int vM; in float vAO; in vec4 vE;
#ifdef SHEET
in float vPl;
#endif
#ifdef WEAR
uniform sampler2D uWb,uWn; uniform vec3 uWt; in vec2 vWu; uniform vec3 uElb,uChin; uniform vec4 uHr,uShoe,uLeg,uSkn,uNk; uniform vec2 uLegY; float skn=0.,nk=0.;
#endif
#ifdef FACE
uniform vec4 uF[11]; uniform vec4 uE[6]; uniform vec3 uLid; uniform float uBd; uniform vec4 uIr; in vec3 vBP;
#endif
layout(location=0) out vec4 o;
${TANGENT}
void main(){
  int m=vM; vec2 uv=vUv; vec3 n=normalize(vN); bool back=!gl_FrontFacing;
#ifdef WEAR
#ifndef SHEET
#ifdef NPCW
  back=false;   // 整件是封閉的模型：彎到底翻過去的小三角，照外面的布算，才不會破一個灰洞
#endif
#endif
#endif
#ifdef WEAR
#ifndef SHEET
  float elb=gl_FrontFacing?0.:1.-smoothstep(.075,.105,distance(vec3(abs(vB0.x),vB0.yz),uElb)),chn=gl_FrontFacing?0.:1.-smoothstep(.10,.13,distance(vB0,uChin)); if(chn>.5) back=true; if(elb>.5) back=false;   // 手肘摺進去的小三角照外面的布算，不要露出黑洞
#endif
#endif
  float side=back?-1.:1.;
#ifdef SHEET
  float pl=0.,plA=0.; if(vPl>.5){ float w=vUv.x+.012*sin(vUv.y*5.+vUv.x*9.)+.02*vn(vUv*vec2(3.,1.5)); float f=mix(1.,.22,smoothstep(0.,.62,vUv.y)); float ph=w*112.+1.8*sin(w*23.); pl=cos(ph)*.42*f; plA=(.5-.5*sin(ph))*.30*f; }
  // 布邊鑲滾邊：vE＝到左邊、右邊、下襬的距離（公尺）
  float eb=min(min(vE.x,vE.y),vE.z); float bw=vE.w; 
  if(uTear>0.){ float q=vn(vUv*13.)+.45*vn(vUv*41.); if(q<uTear*1.5*smoothstep(.75,.15,length(vUv-vec2(.62,.42)*vec2(1.,1.))/.55)) discard; }
  if(back){ n=-n; if(m==0&&vUv.y>(vPl>.5?.05:.30)) m=${MN.indexOf('white')}; }
  if(eb<bw||(vE.y<.014&&vE.x>8.)){ m=${MN.indexOf('trim')}; bool hem=vE.z<min(vE.x,vE.y); uv=vec2(hem?vUv.x:vUv.y,1.-eb/bw); if(vE.y<.014&&vE.x>8.) uv=vec2(vUv.x,.93); if(back) m=${MN.indexOf('trim')}; }
#else
  if(back) n=-n;
#ifndef NPCW
  { vec3 gn=normalize(cross(dFdx(vP),dFdy(vP))),v0=normalize(cameraPosition-vP); if(dot(gn,v0)<0.) gn=-gn; float k=smoothstep(.80,.40,dot(n,gn)); if(k>0.&&!any(isnan(gn))) n=normalize(mix(n,gn,k)); }   // 手肘彎到底，內插的法線會歪掉、整片亮白：太歪就改用真正的面
#endif
#endif
  vec4 A=mA[m],B=mB[m],C=mC[m],Dd=mD[m]; vec2 tu=uv*C.w; if(int(C.z)==2) tu=vec2(uv.x*C.w,clamp(uv.y,.004,.996)); vec3 t=texture(uTA,vec3(tu,C.z)).xyz; float k=t.z; vec3 tn=vec3(t.xy*2.-1.,0.); tn.z=sqrt(max(.05,1.-dot(tn.xy,tn.xy)));
  vec3 V=normalize(cameraPosition-vP); float far=smoothstep(2.,9.,length(cameraPosition-vP)); tn.xy*=mix(.55,.10,far)*(int(C.z)==1||int(C.z)==0?.55:1.)*(C.x>.5&&C.w<2.?.22:1.); vec3 N=normalize(cotan(n,-V*1.,tu)*normalize(tn)); if(any(isnan(N))) N=n; if(dot(N,V)<.0) N=normalize(N+V*(.02-dot(N,V)));
  vec3 al=mix(A.rgb,B.rgb,k); float inn=0.; float ro=mix(A.a,B.a,k),me=mix(C.x,C.y,k),sh=Dd.x,tr=Dd.y; float ao=vAO;
#ifdef SHEET
  if(vPl>.5){ mat3 Mc=cotan(n,-V,vUv); N=normalize(N+Mc[0]*pl*(back?-1.:1.)); if(any(isnan(N))) N=n; ao*=1.-plA; }
#endif
#ifdef WEAR
  al=pow(texture(uWb,vWu).rgb,vec3(2.2)); me=0.; sh=.35; tr=.10;
#ifdef FACE
  { vec2 vMapUv=vWu; ${FACE_UV} vec4 diffuseColor=vec4(al,1.); ${FACE_PAINT} al=diffuseColor.rgb; }
#endif
#ifndef SHEET
  if(uHr.w>0.) al*=mix(vec3(1.),vec3(1.14,.58,.52),uHr.w*smoothstep(.085,.012,length(vB0-uHr.xyz)));
#endif
  if(uSkn.w>.5) skn=smoothstep(.86,.95,texture(uWn,vWu).z);   /* 貼圖上是皮膚的地方：不跟著衣服染色 */
#ifdef SHEET
  al*=uWt;
#else
  al*=mix(uWt,uSkn.rgb*mix(vec3(1.),vec3(.88,.94,.89),smoothstep(.10,.22,abs(vB0.x))),skn); if(uNk.w>0.){ nk=skn*smoothstep(uNk.w-.045,uNk.w-.003,vB0.y)*(1.-smoothstep(.09,.12,abs(vB0.x))); al=mix(al,uNk.rgb,nk); }   /* 脖子接縫：顏色慢慢接到頭的膚色 */
#endif
#ifndef SHEET
  if(uLeg.w>.5&&vB0.y>uLegY.x&&vB0.y<uLegY.y&&abs(vB0.x)<.30) al=mix(al,uLeg.rgb*(.8+.4*k),smoothstep(1.7,2.7,dot(al,vec3(.33))/dot(uLeg.rgb,vec3(.33)))*smoothstep(uLegY.x,uLegY.x+.03,vB0.y));
  if(uShoe.w>.5&&vB0.y<.112){ float sk=smoothstep(.112,.096,vB0.y),l=dot(al,vec3(.33)); vec3 cl=uShoe.rgb*(.55+2.6*l); cl=mix(vec3(.50,.45,.36)*(.7+.9*l),cl,smoothstep(.010,.017,vB0.y)); al=mix(al,cl,sk); }
#endif
#ifdef SHEET
  ro=.86; tr=.22; al*=(.86+.28*k)*(back?.62:1.);
#else
  { vec3 q=texture(uWn,vWu).xyz; ro=mix((uSkn.w>.5?clamp(q.z/.84,.82,.96):clamp(q.z,.68,.96)),.60,skn); tr=mix(tr,.16,skn); q.xy=(q.xy*2.-1.)*vec2(1.,-1.)*mix(1.25,.7,far)*(1.-nk); mat3 Mw=cotan(n,-V,vWu); N=normalize(Mw*vec3(q.xy,sqrt(max(.06,1.-dot(q.xy,q.xy))))); if(any(isnan(N))) N=n; if(dot(N,V)<0.) N=normalize(N+V*(.02-dot(N,V))); if(!gl_FrontFacing){ al*=mix(.58,.90,max(elb,chn)); inn=1.; } }
#endif
#endif
  al*=mix(1.,.93+.14*vn(uv*7.),.8*(1.-me));
#ifndef SHEET
  { float st,g=gashD(st); al=mix(al,al*vec3(.40,.09,.07)+vec3(.030,.001,.001),st*.80); ro=mix(ro,.42,st*.6); al=mix(al,vec3(.060,.004,.003),g); ao*=1.-.55*g; me*=1.-g; float cr=crease(vP); ao*=1.-.75*cr; al*=1.-.45*cr; }
#endif
  float ca=capAO(vP,n); ao*=ca; if(inn>.5) ao=max(ao,.52);
  vec3 L=uSun; vec3 S=sunAt(vP,n); float nl=max(dot(N,L),0.); vec3 F0=mix(vec3(.04),al,me); float fr=pow(1.-max(dot(N,V),0.),5.); vec3 df=al*(1.-me);
  vec3 c=df*((amb(N)*(uMap>.5?1.:.86)+keyL(N))*ao+S*nl/PI*1.15); c+=keyL(N)*F0*.25*ao; c+=min(S*nl*ggx(N,V,L,ro)*F0,vec3(1.05)); vec3 R=reflect(-V,N); c+=envc(R,ro)*(F0+(max(vec3(1.-ro),F0)-F0)*fr)*ao*mix(.7,1.25,me);
  float rim=pow(1.-max(dot(N,V),0.),3.); c+=al*sh*rim*(amb(N)*1.1+S*.10)*ao;                          // 布面的絨光
  c+=(al*.8+.03)*S*pow(1.-max(dot(n,V),0.),2.6)*smoothstep(-.55,.35,dot(n,L))*max(dot(-V,L),0.)*.42*mix(.5,1.,ao); // 逆光勾邊
  c+=rimL(N,V,al,ao);
  float bl=max(dot(-N,L),0.); c+=df*tr*S*bl*.36*(.6+.6*pow(max(dot(-V,L),0.),3.));                     // 逆光透過薄布
#ifdef WEAR
#ifndef SHEET
  // 衣服貼圖上露出來的脖子、胸口、小腿：用跟臉一樣的皮膚算法，接起來才看不到線
  if(skn>.01){ float ar=smoothstep(.10,.22,abs(vB0.x)),d=dot(N,L); vec3 w=mix(vec3(.16,.09,.065),vec3(.15,.075,.05),ar),dq=max((vec3(d)+w)/(1.+w)/(1.+w),0.); float a2=mix(ao,1.,ar*.85); vec3 a=amb(N)*a2; a=mix(a,amb(normalize(N+V*.6))*a2,mix(.35,.30,ar));
    vec3 q=al*((a+keyL(N)*a2)*mix(vec3(1.08,1.,.96),vec3(1.06,1.,.965),ar)+S*dq/PI*1.1); q+=S*max(d,0.)*ggx(N,V,L,.50)*.026; float f=pow(1.-max(dot(N,V),0.),5.); q+=envc(reflect(-V,N),mix(.45,.55,ar))*(mix(.028,.022,ar)+.32*f)*a2;
    q+=(al*vec3(1.,.72,.55)+.02)*S*pow(1.-max(dot(n,V),0.),2.6)*smoothstep(-.55,.35,dot(n,L))*max(dot(-V,L),0.)*mix(.40,.24,ar)*a2; q+=al*vec3(1.,.31,.155)*S*pow(max(dot(-V,L),0.),2.)*max(dot(-n,L),0.)*mix(.03,.05,ar); { float L_=max(q.r,max(q.g,q.b)); if(L_>.55) q*=(.55+(1.-exp(-(L_-.55)*1.25))*.42)/L_; } c=mix(c,q,skn); }
#endif
#endif
  
#ifdef FACE
  { float L_=max(c.r,max(c.g,c.b)); if(L_>.40) c*=(.40+(1.-exp(-(L_-.40)*1.3))*.34)/L_; }   // 村民的臉曬到太陽不要白成一片
#endif
  c*=gCt; c=fog(c,vP,cameraPosition); o=vec4(c,1.); }`;
const SKINF = /*glsl*/`uniform vec4 uKey; uniform vec3 uKeyC; vec3 keyL(vec3 n){ float d=max(dot(n,uKey.xyz)*.66+.34,0.); return uKeyC*uKey.w*d*d*1.42; }

#ifdef HURT
uniform sampler2D uW1,uW2; uniform vec3 uWd; uniform vec3 uHB[3];
#endif
uniform sampler2D uB,uNm; uniform vec3 uTint,uSk; uniform vec4 uArm; uniform vec4 uHu; uniform vec4 uF[11]; uniform vec4 uE[6]; uniform vec3 uLid; uniform float uBd; uniform vec4 uIr; in vec3 vP,vN,vR,vBP; in vec2 vUv; in vec4 vC; layout(location=0) out vec4 o;
vec3 lin(vec3 c){ return pow(c,vec3(2.2)); }
${TANGENT}

#define vB0 vR
${GASH}
${CREASE}
void main(){ if(!gl_FrontFacing&&vC.r>.9&&abs(vR.x)>.30) discard; /* 手肘彎到底，皮膚背面會從摺痕露出來 */ vec3 n=normalize(vN); if(!gl_FrontFacing) n=-n; gSh2=vC.r<.5?.62:0.; if(vC.r>.9) { vec3 gn=normalize(cross(dFdx(vP),dFdy(vP))),v0=normalize(cameraPosition-vP); if(dot(gn,v0)<0.) gn=-gn; float k=smoothstep(.80,.40,dot(n,gn)); if(k>0.&&!any(isnan(gn))) n=normalize(mix(n,gn,k)); } vec3 V=normalize(cameraPosition-vP); vec2 vMapUv=vUv; ${FACE_UV} vec4 diffuseColor=vec4(lin(texture(uB,fUv).rgb),1.); float hWet=0.; vec2 hG=vec2(0.); if(vC.r<.9){ ${FACE_PAINT} ${FACE_HURT} } vec3 tc=diffuseColor.rgb,tn=texture(uNm,vUv).xyz*2.-1.; float tb=clamp(vC.r,0.,1.); vec3 al=mix(tc,mix(lin(uTint),uArm.rgb,uArm.w*smoothstep(.20,.40,abs(vR.x))),tb)*uSk;
  float fr_=vn(vR.xy*260.)*.5+vn(vR.zy*520.)*.5; al*=.95+.10*fr_; float am_=uArm.w*tb*smoothstep(.20,.40,abs(vR.x)); al*=mix(vec3(1.),vec3(1.06,.93,.88),tb*vC.g*(1.-am_));
  tn.xy*=(1.-tb)*.8; vec3 N=n; if(tb<.98){ mat3 M=cotan(n,-V,vUv); N=normalize(M*vec3(tn.xy,max(tn.z,.2))); if(any(isnan(N))) N=n; } if(dot(N,V)<0.) N=normalize(N+V*(.02-dot(N,V)));
  
#ifdef HURT
  if(hWet>0.||dot(hG,hG)>0.){ mat3 Mh=mat3(uHB[0],uHB[1],uHB[2]); N=normalize(N-(Mh*vec3(hG,0.))*1.5); if(dot(N,V)<0.) N=normalize(N+V*(.02-dot(N,V))); }
#endif
  vec3 L=uSun,S=sunAt(vP,n); float d=dot(N,L); vec3 w=vec3(.16,.09,.065),df=max((vec3(d)+w)/(1.+w)/(1.+w),0.); float ao=mix(vC.b*vC.a,1.,am_*.9)*capAO(vP,n); { float cr=crease(vP); ao*=1.-.6*cr; al*=1.-.35*cr; } vec3 a=amb(N)*ao; a=mix(a,amb(normalize(N+V*.6))*ao,.35);
  vec3 c=al*((a+keyL(N)*ao)*vec3(1.08,1.,.96)+S*df/PI*1.1); float ro=mix(mix(.57,.56,tb),.20,hWet); c+=S*max(d,0.)*(ggx(N,V,L,ro)*.80+ggx(N,V,L,.30)*.20*(1.-tb))*mix(.017,.016,tb); c+=keyL(N)*ggx(N,V,normalize(uKey.xyz),ro)*mix(.013,.09,hWet)*ao; c+=rimL(N,V,al,ao); float f=pow(1.-max(dot(N,V),0.),5.); c+=envc(reflect(-V,N),mix(.45,.18,hWet))*(.028+.03*hWet+.35*f)*ao;
  c+=(al*vec3(1.,.72,.55)+.02)*S*pow(1.-max(dot(n,V),0.),2.6)*smoothstep(-.55,.35,dot(n,L))*max(dot(-V,L),0.)*.40*ao;
  c+=al*vec3(1.,.32,.16)*S*pow(max(dot(-V,L),0.),2.)*max(dot(-n,L),0.)*.03; { float L_=max(c.r,max(c.g,c.b)); if(L_>.55) c*=(.55+(1.-exp(-(L_-.55)*1.25))*.42)/L_; } c*=gCt; c=fog(c,vP,cameraPosition); o=vec4(c,1.); }`;
// 手：掌紋、指節皺褶、青筋、指甲都在貼圖裡；指甲亮、掌心微微透紅
const HANDF = /*glsl*/`uniform vec4 uKey; uniform vec3 uKeyC; vec3 keyL(vec3 n){ float d=max(dot(n,uKey.xyz)*.66+.34,0.); return uKeyC*uKey.w*d*d*1.42; }
uniform sampler2D uHb,uHn; uniform vec3 uSk; uniform vec4 uAw; in float vWk; in vec3 vP,vN; in vec2 vUv; layout(location=0) out vec4 o;
${TANGENT}
void main(){ vec3 n=normalize(vN),V=normalize(cameraPosition-vP); vec3 al=pow(texture(uHb,vUv).rgb,vec3(2.2))*uSk,t=texture(uHn,vUv).xyz; vec2 q=t.xy*2.-1.; { float k=vWk*uAw.w; al=mix(al,uAw.rgb*uSk,k); q*=1.-k; t.z=mix(t.z,.60,k); } float ro=clamp(t.z,.22,.75);
  float nail=smoothstep(.42,.30,t.z); q*=mix(1.12,.5,nail); vec3 N=n; mat3 M=cotan(n,-V,vUv); N=normalize(M*vec3(q,sqrt(max(.06,1.-dot(q,q))))); if(any(isnan(N))) N=n; if(dot(N,V)<0.) N=normalize(N+V*(.02-dot(N,V)));
  vec3 L=uSun,S=sunAt(vP,n); float d=dot(N,L); vec3 w=vec3(.15,.075,.05),df=max((vec3(d)+w)/(1.+w)/(1.+w),0.); vec3 a=amb(N); a=mix(a,amb(normalize(N+V*.6)),.30); float ca=mix(1.,capAO(vP,n),.6); a*=ca;
  vec3 c=al*((a+keyL(N))*vec3(1.06,1.,.965)+S*df/PI*1.1); float r2=mix(max(ro,.40),.24,nail); c+=S*max(d,0.)*ggx(N,V,L,r2)*mix(.026,.045,nail); c+=keyL(N)*ggx(N,V,normalize(uKey.xyz),r2)*mix(.02,.05,nail); float f=pow(1.-max(dot(N,V),0.),5.); c+=envc(reflect(-V,N),r2)*(mix(.022,.05,nail)+.30*f);
  c+=(al*vec3(1.,.72,.55)+.02)*S*pow(1.-max(dot(n,V),0.),2.8)*smoothstep(-.55,.35,dot(n,L))*max(dot(-V,L),0.)*.24;
  c+=rimL(N,V,al,ca)*.8; c+=al*vec3(1.,.30,.15)*S*pow(max(dot(-V,L),0.),2.)*max(dot(-n,L),0.)*.05; { float L_=max(c.r,max(c.g,c.b)); if(L_>.55) c*=(.55+(1.-exp(-(L_-.55)*1.25))*.42)/L_; } c*=gCt; c=fog(c,vP,cameraPosition); o=vec4(c,1.); }`;
const HAIRF = /*glsl*/`uniform vec4 uKey; uniform vec3 uKeyC; vec3 keyL(vec3 n){ float d=max(dot(n,uKey.xyz)*.66+.34,0.); return uKeyC*uKey.w*d*d*1.42; }
uniform sampler2D uH; uniform vec3 uHair; in vec3 vP,vN,vTg; in vec2 vUv; in vec4 vC; in float vSp; layout(location=0) out vec4 o;
void main(){ vec3 h=texture(uH,vUv).rgb; float a=h.b; float sol=step(vC.b,-.5),rootf=mix(1.,smoothstep(-.02,.16,vC.g),max(vC.b,0.)); a=mix(a*rootf,1.,sol); 
#ifdef DEPTH
  if(a<.45) discard; o=vec4(1.);
#else
  float w=fwidth(a); a=clamp((a-.42)/max(w,.02)+.5,0.,1.); if(a<.02) discard; vec3 N=normalize(vN),T=normalize(vTg),V=normalize(cameraPosition-vP); if(dot(N,V)<0.) N=normalize(N-V*dot(N,V)*1.2);
  float sh=(h.r-.5)*.16; vec3 S=sunAt(vP,N); vec3 H=normalize(uSun+V); float t1=dot(normalize(T+N*(.06+sh)),H),t2=dot(normalize(T+N*(-.10+sh)),H); float s1=pow(sqrt(max(0.,1.-t1*t1)),190.),s2=pow(sqrt(max(0.,1.-t2*t2)),38.); float nl=clamp(dot(N,uSun)*.55+.45,0.,1.); float dv=mix(mix(mix(.42,1.55,h.r*h.r),mix(.62,1.28,h.r),sol),mix(.80-.02*sol,1.14,h.r),step(.1,uHair.r))*vC.r; vec3 al=uHair*dv;
  vec3 c=al*((amb(N)+keyL(N))*1.5*vC.a+S*nl*.30); c+=S*nl*(s1*.011+s2*al*.60)*vSp; vec3 e=normalize(uSun*.0+vec3(0.,1.,0.)+V*.7); float t3=dot(normalize(T+N*(.05+sh)),e); c+=amb(vec3(0.,1.,0.))*pow(sqrt(max(0.,1.-t3*t3)),60.)*.045*vC.a*(.4+h.r)*vSp;
  float bk=pow(max(dot(-V,uSun),0.),6.); float tk=1.-smoothstep(.1,.9,abs(dot(N,V))); c+=S*vec3(1.,.64,.38)*bk*(.004+.012*tk)*dv; c+=rimL(N,V,al,vC.a)*(.35+.9*h.r); c*=gCt; c=fog(c,vP,cameraPosition); o=vec4(c,a);
#endif
}`;
const clampW = x => x < 0 ? 0 : x > 1 ? 1 : x;
// 原本只有骨架的衣料。按綁定姿勢分配活動量，避開腰帶、手、臉和鞋。
// 位移在蒙皮後、寫出世界座標前完成，主圖、陰影與水墨輪廓共用同一層衣料。
const DRAPE = /*glsl*/`
  float x=abs(position.x), y=position.y-uFit.x;
  float body=1.-smoothstep(.16,.244,x);
  float skirt=body*smoothstep(-uFit.y,-uFit.y+.14,y)*(1.-smoothstep(-.25,.016,y));
  float waist=body*smoothstep(.00,.10,y)*(1.-smoothstep(.19,.315,y));
  float sleeve=uFit.z*smoothstep(.208,.31,x)*(1.-smoothstep(.406,.478,x))
              *smoothstep(-.03,.075,y)*(1.-smoothstep(.31,.42,y));
  float slack=skirt+waist*.19+sleeve*.60;
  if(slack>.001){
    float fold=sin(position.x*67.+position.z*37.+y*6.+sin(18.*y)*.55+uTrail.w*slack);
    float crease=sin(83.*y+position.z*22.+x*14.);
    vec3 radial=vec3(position.x,0.,position.z);
    vec3 outDir=mat3(M)*(radial/max(.08,length(radial)));
    p+=outDir*skirt*(uFit.w+.007*fold)+n*(waist*(.004+.0025*crease)+sleeve*(.013+.005*crease));
    p+=uTrail.xyz*slack;
    p.y-=sleeve*(.019+.006*fold);
    p.xz+=vec2(-outDir.z,outDir.x)*uTrail.w*skirt*.028;
  }
`;
function fitRobe(C,M,name) {
  const old=name==='master', long=old || name==='t2';
  if(!long && !['t1','t3','g1'].includes(name)) return '';
  C.fit={value:V4(M.jp[0][1],old?.68:long?.47:.39,old?1:0,old?.031:long?.017:.008)};
  C.trail={value:V4(0,0,0,0)};
  return DRAPE;
}
// 斗笠與頭髮共用頭骨空間。從實際笠面下緣做高度表，換戴法時才切換髮型。
function fitHair(C) {
  const hat=C.geos.wear, {position:p,bi}=hat.attributes, id=C.rig.ix.hat;
  const n=129, scale=(n-1)/.52, half=(n-1)*.5;
  const ceiling=new Float32Array(n*n).fill(Infinity);
  const grid=v=>v*scale+half;
  const I=hat.index.array;
  for(let i=0;i<I.length;i+=3) {
    const a=I[i],b=I[i+1],c=I[i+2];
    if(bi.getX(a)!==id || bi.getX(b)!==id || bi.getX(c)!==id) continue;
    const x=grid(p.getX(a)), z=grid(p.getZ(a)), bx=grid(p.getX(b)), bz=grid(p.getZ(b)),
      cx=grid(p.getX(c)), cz=grid(p.getZ(c)), det=(bx-x)*(cz-z)-(bz-z)*(cx-x);
    if(Math.abs(det)<1e-6) continue;
    for(let v=Math.ceil(Math.min(z,bz,cz));v<=Math.max(z,bz,cz);v++)
      for(let u=Math.ceil(Math.min(x,bx,cx));u<=Math.max(x,bx,cx);u++){
        const f=((u-x)*(cz-z)-(v-z)*(cx-x))/det, g=((v-z)*(bx-x)-(u-x)*(bz-z))/det;
        if(f<0 || g<0 || f+g>1) continue;
        const y=p.getY(a)*(1-f-g)+p.getY(b)*f+p.getY(c)*g;
        ceiling[v*n+u]=Math.min(ceiling[v*n+u],y);
      }
  }
  const hair=C.geos.hair.attributes.position, full=hair.array.slice(), tucked=full.slice();
  for(let i=0;i<hair.count;i++){
    const x=Math.floor(grid(hair.getX(i))), z=Math.floor(grid(hair.getZ(i))), k=z*n+x;
    const limit=Math.min(ceiling[k],ceiling[k+1],ceiling[k+n],ceiling[k+n+1])-.005;
    if(hair.getY(i)>limit) tucked[3*i+1]=limit;
  }
  let worn;
  return ()=>{
    const on=(C.rig.hat??1)===1;
    if(worn===on) return;
    worn=on; hair.array.set(on?tucked:full); hair.needsUpdate=true;
  };
}
export class Char {
  // 腰先動，衣襬與袖管遲半拍。跨鏡換位清零，避免角色瞬移把衣料扯長。
  drape(p,d) {
    if(!this.trail || d===0) return;
    const h=p.pelvis(), yaw=p.bodyYaw()*Math.PI/180, u=this.trail.value;
    const last=this.lastHem ||= [h[0],h[1],h[2],yaw];
    const x=h[0]-last[0], y=h[1]-last[1], z=h[2]-last[2], a=yaw-last[3];
    last[0]=h[0];last[1]=h[1];last[2]=h[2];last[3]=yaw;
    if(d<0 || d>.16 || x*x+y*y+z*z>.12) {u.set(0,0,0,0);return;}
    const k=1-Math.exp(-d*9), bound=t=>Math.max(-1,Math.min(1,t/d));
    u.x+=k*(-.044*bound(x*.55)-u.x);
    u.z+=k*(-.044*bound(z*.55)-u.z);
    u.y+=k*(-.026*bound(y*.75)-u.y);
    u.w+=k*(-bound(Math.sin(a)*.29)-u.w);
  }
  // 身體正面 (x, y) 那一點的表面：記住它落在哪個三角形，之後跟著骨架走
  front(x, y) {
    let best = null, bz = -9; const fur = MN.indexOf('fur'); for (const nm of ['solid', 'skin', 'wear']) { const G = this.geos[nm]; if (!G) continue; const P = G.attributes.position.array, I = G.index.array, mi = G.attributes.mi.array; for (let i = 0; i < I.length; i += 3) { const a = I[i], b = I[i + 1], c = I[i + 2]; if (nm === 'solid' && mi[a] === fur) continue; const ax = P[a * 3] - x, ay = P[a * 3 + 1] - y, bx = P[b * 3] - x, by = P[b * 3 + 1] - y, cx = P[c * 3] - x, cy = P[c * 3 + 1] - y; if (Math.max(ax, bx, cx) < 0 || Math.min(ax, bx, cx) > 0 || Math.max(ay, by, cy) < 0 || Math.min(ay, by, cy) > 0) continue; const D_ = (bx - ax) * (cy - ay) - (cx - ax) * (by - ay); if (Math.abs(D_) < 1e-12) continue; const u = (bx * cy - cx * by) / D_, v = (cx * ay - ax * cy) / D_, w = 1 - u - v; if (u < 0 || v < 0 || w < 0) continue; const z = P[a * 3 + 2] * u + P[b * 3 + 2] * v + P[c * 3 + 2] * w; if (z > bz) { bz = z; best = { G, id: [a, b, c], w: [u, v, w] }; } } }
    return best;
  }
  // 綁定姿勢裡從 o 往 d 射過去，第一個碰到的表面
  ray(o, d) {
    let best = null, bt = 1e9; for (const nm of ['solid', 'skin', 'wear']) { const G = this.geos[nm]; if (!G) continue; const P = G.attributes.position.array, I = G.index.array; for (let i = 0; i < I.length; i += 3) { const a = I[i] * 3, b = I[i + 1] * 3, c = I[i + 2] * 3, e1 = [P[b] - P[a], P[b + 1] - P[a + 1], P[b + 2] - P[a + 2]], e2 = [P[c] - P[a], P[c + 1] - P[a + 1], P[c + 2] - P[a + 2]], h = [d[1] * e2[2] - d[2] * e2[1], d[2] * e2[0] - d[0] * e2[2], d[0] * e2[1] - d[1] * e2[0]], A = e1[0] * h[0] + e1[1] * h[1] + e1[2] * h[2]; if (Math.abs(A) < 1e-12) continue; const f = 1 / A, q = [o[0] - P[a], o[1] - P[a + 1], o[2] - P[a + 2]], u = f * (q[0] * h[0] + q[1] * h[1] + q[2] * h[2]); if (u < 0 || u > 1) continue; const g = [q[1] * e1[2] - q[2] * e1[1], q[2] * e1[0] - q[0] * e1[2], q[0] * e1[1] - q[1] * e1[0]], v = f * (d[0] * g[0] + d[1] * g[1] + d[2] * g[2]); if (v < 0 || u + v > 1) continue; const t = f * (e2[0] * g[0] + e2[1] * g[1] + e2[2] * g[2]); if (t > 0 && t < bt) { bt = t; best = { G, id: [I[i], I[i + 1], I[i + 2]], w: [1 - u - v, u, v] }; } } }
    return best;
  }
  /** 換一種料子的顏色：k 料子, a 底, b 花, ro 粗糙, me 金屬 */
  pal(k, a, b, ro, me) { const i = MN.indexOf(k), u = this.mu; Object.assign(u.mA.value[i], { x: a[0], y: a[1], z: a[2], w: ro }); Object.assign(u.mB.value[i], { x: b[0], y: b[1], z: b[2], w: Math.min(1, ro + .15) }); u.mC.value[i].x = u.mC.value[i].y = me; if (me) { u.mC.value[i].z = 5; u.mC.value[i].w = 9; } else if (k === 'wrap') { u.mC.value[i].z = 6; u.mC.value[i].w = 16; } }
  at(t) { const r = this.rig, P = t.G.attributes.position.array, bi = t.G.attributes.bi.array, bw = t.G.attributes.bw.array, o = [0, 0, 0]; t.id.forEach((i, j) => { for (let k = 0; k < 4; k++) { const w = bw[i * 4 + k] / 255 * t.w[j]; if (!w) continue; const b = bi[i * 4 + k], q = qr(r.Q[b], [P[i * 3] - r.jp[b][0], P[i * 3 + 1] - r.jp[b][1], P[i * 3 + 2] - r.jp[b][2]]); for (let m = 0; m < 3; m++) o[m] += w * (q[m] + r.P[b][m]); } }); return o; }
  // 二當家的鬍子原本是一片一片的髮片，嘴一張開就跟臉分家：拿掉，改成長在皮膚上的鬍渣（跟著下巴動）
  shave() { const G = this.geos && this.geos.hair, f = this.u.uF.value, T = this.u.uFT.value; if (!G) return; const P = G.attributes.position.array, I = G.index.array, y1 = f[4].y + .022 * f[0].y; for (let i = 0; i < I.length; i += 3) { const k = I[i] * 3; if ((P[k + 1] - T.y) / T.x < y1 && (P[k + 2] - T.z) / T.x > .02) I[i] = I[i + 1] = I[i + 2] = I[0]; } G.index.needsUpdate = true; this.u.uBd.value = 1; }
  // 眼皮邊緣往裡折的那一圈，法線被折進去的面拉歪了，光一照就變成一根一根的黑刺；拿附近眼皮的方向抹平
  lidNormals() { const f = this.u.uF.value, T = this.u.uFT.value; if (!(f[1].y > 0) || !(T.x > 0)) return; for (const g of ['skin', 'wear']) { const G = this.geos && this.geos[g]; if (!G) continue; const P = G.attributes.position.array, N = G.attributes.normal.array, L = []; for (let i = 0; i < P.length / 3; i++) { const x = P[i * 3] / T.x, y = (P[i * 3 + 1] - T.y) / T.x, z = (P[i * 3 + 2] - T.z) / T.x; if (z < .02) continue; for (const e of [f[1], f[2]]) { const u = (x - e.x) / e.z, v = y - e.y - e.w * (x - e.x); if (Math.abs(u) < 1.75 && v > -.020 && v < .030) { const n = [N[i * 4] / 127, N[i * 4 + 1] / 127, N[i * 4 + 2] / 127]; L.push({ i, x, y, z, n, u, v, k: n[2] > .92 || Math.abs(u) > 1 && n[2] > .8 ? 1 : 0 }); } } } if (L.length < 20) continue; const S2 = 2 * .0050 * .0050; for (const a of L) { let sx = 0, sy = 0, sz = 0, w = 0; for (const b of L) { if (!b.k) continue; const d = (a.x - b.x) ** 2 + (a.y - b.y) ** 2; if (d > .0003) continue; const q = Math.exp(-d / S2); sx += b.n[0] * q; sy += b.n[1] * q; sz += b.n[2] * q; w += q; } if (w < .05) continue; const l = Math.hypot(sx, sy, sz) || 1, k = clampW(1.6 - Math.max(Math.abs(a.u) / 1.1, Math.max(-a.v / .0125, a.v / .019))) * .96; const n = [a.n[0] + (sx / l - a.n[0]) * k, a.n[1] + (sy / l - a.n[1]) * k, a.n[2] + (sz / l - a.n[2]) * k], m = Math.hypot(...n) || 1; for (let j = 0; j < 3; j++) N[a.i * 4 + j] = Math.round(n[j] / m * 127); } G.attributes.normal.needsUpdate = true; } }
  // 袖緣與前臂同軸。布料在屈腕前收住，避免跟著掌骨折出尖角。
  cuffs(){
    const {position,bi}=this.geos.wear.attributes;
    for(const side of 'LR'){
      const r=this.rig, fore=r.ix['larmT'+side], wrist=r.ix['hand'+side];
      const end=new THREE.Vector3(...r.jp[wrist]);
      const axis=end.clone().sub(new THREE.Vector3(...r.jp[r.ix['larm'+side]])).normalize();
      const d=new THREE.Vector3(),radial=new THREE.Vector3();
      for(let j=0;j<position.count;j++){
        if(bi.getX(j)!==fore)continue;
        d.fromBufferAttribute(position,j).sub(end);
        const t=d.dot(axis),w=THREE.MathUtils.smoothstep(t,-.105,-.018);
        radial.copy(d).addScaledVector(axis,-t);
        if(bi.getY(j)===wrist)bi.setY(j,fore);
        d.addScaledVector(axis,-.028*w).addScaledVector(radial,.16*w).add(end);
        position.setXYZ(j,d.x,d.y,d.z);
      }
    }
  }
  /** 手腕：前臂和手掌是兩層疊在一起的皮，深度一樣就會互相咬出破口。前臂那層收進手掌裡面，顏色在手腕漸漸接過去 */
  wrists() {
    const H = this.geos && this.geos.hand; if (!H) return; const r = this.rig, HP = H.attributes.position.array, n = HP.length / 3, wk = new Float32Array(n), S0 = (a, b, x) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
    for (const s of 'LR') { const A = r.jp[r.ix['larm' + s]], B = r.jp[r.ix['hand' + s]], L = Math.hypot(B[0] - A[0], B[1] - A[1], B[2] - A[2]), k = L / .254, u = [0, 1, 2].map(i => (B[i] - A[i]) / L), sg = Math.sign(B[0]); let e1 = [u[1], -u[0], 0]; { const l = Math.hypot(...e1) || 1; e1 = e1.map(x => x / l); } const e2 = [u[1] * e1[2] - u[2] * e1[1], u[2] * e1[0] - u[0] * e1[2], u[0] * e1[1] - u[1] * e1[0]], pol = (P, i) => { const v = [P[i * 3] - A[0], P[i * 3 + 1] - A[1], P[i * 3 + 2] - A[2]], t = v[0] * u[0] + v[1] * u[1] + v[2] * u[2], x = v[0] * e1[0] + v[1] * e1[1] + v[2] * e1[2], y = v[0] * e2[0] + v[1] * e2[1] + v[2] * e2[2]; return [t, Math.hypot(x, y), Math.atan2(y, x), x, y]; };
      let t0 = 9; const Q = []; for (let i = 0; i < n; i++) if (Math.sign(HP[i * 3]) === sg) { const q = pol(HP, i); Q.push([i, q]); t0 = Math.min(t0, q[0]); } const NB = 28, tb = new Float32Array(NB).fill(9); for (const [, q] of Q) if (q[0] < L + .03 * k) { const b = Math.floor((q[2] + Math.PI) / 6.28319 * NB) % NB; tb[b] = Math.min(tb[b], q[0]); } for (let z = 0; z < 6; z++) for (let b = 0; b < NB; b++) if (tb[b] > 8) tb[b] = Math.min(tb[(b + 1) % NB], tb[(b + NB - 1) % NB]); const TB = a => { const x = (a + Math.PI) / 6.28319 * NB - .5, b = Math.floor(x), f = x - b, A_ = tb[(b + NB) % NB], B_ = tb[(b + 1) % NB]; return A_ + (B_ - A_) * f; }; for (const [i, q] of Q) wk[i] = 1 - S0(TB(q[2]) + .004 * k, TB(q[2]) + .036 * k, q[0]); const near = Q.filter(([, q]) => q[0] < t0 + .050 * k).map(x => x[1]), rh = (t, a) => { let w = 0, v = 0; for (const q of near) { let d = Math.abs(q[2] - a); if (d > Math.PI) d = 6.2832 - d; const e = Math.exp(-((q[0] - t) ** 2) / (.006 * k) ** 2 - d * d / .09); w += e; v += e * q[1]; } return w > 1e-4 ? v / w : 9; };
      for (const g of ['skin', 'wear', 'solid']) { if(g==='wear' && this.fit?.value.z===1)continue; const G = this.geos[g]; if (!G) continue; const P = G.attributes.position.array, I = G.index.array, m = P.length / 3, deep = new Uint8Array(m); let ch = 0; for (let i = 0; i < m; i++) { if (Math.sign(P[i * 3]) !== sg) continue; const q = pol(P, i); if (q[0] < t0 - .006 * k || q[0] > L + .06 * k || q[1] > .05 * k) continue; const R = rh(Math.max(q[0], t0), q[2]); if (q[1] > R + .0045 * k) continue; const T0 = TB(q[2]), R2 = Math.min(q[1], R - .0032 * k * S0(T0 - .001 * k, T0 + .012 * k, q[0])), f = R2 / q[1]; for (let j = 0; j < 3; j++) P[i * 3 + j] = A[j] + u[j] * q[0] + e1[j] * q[3] * f + e2[j] * q[4] * f; deep[i] = q[0] > T0 + .022 * k ? 1 : 0; ch++; } if (!ch) continue; for (let i = 0; i < I.length; i += 3) if (deep[I[i]] && deep[I[i + 1]] && deep[I[i + 2]]) I[i + 1] = I[i + 2] = I[i]; G.attributes.position.needsUpdate = true; G.index.needsUpdate = true; } }
    H.setAttribute('wk', new THREE.BufferAttribute(wk, 1)); const t = this.tint0, a = this.M.extra.arm, ac = this.M.extra.awc; if (this.aw && ac && !this.geos.skin) { const k = this.sk0.value; this.aw.value.set(ac[0] / k.x, ac[1] / k.y, ac[2] / k.z, 1); } if (this.aw && this.geos.skin && (a || t)) { const c = a ? a.slice(0, 3) : t.map(x => x ** 2.2), g = a ? 0 : .35; this.aw.value.set(c[0] * (1 + .06 * g), c[1] * (1 - .07 * g), c[2] * (1 - .12 * g), 1); } }
  static async load(base, name, caps, opt = {}) { const M = await (await fetch(`${base}${name}.json`)).json(), buf = await bin(`${base}${name}_mesh.json`), E = M.extra.npc, [b, n, h] = E ? await Promise.all([null, null, M.geo.hair ? HT ||= tex(`${base}hair.webp`, { an: 8 }) : null]) : await Promise.all([tex(`${base}${name}_b.webp`, { an: 8 }), tex(`${base}${name}_n.webp`), HT ||= tex(`${base}hair.webp`, { an: 8 })]), hd_ = E ? M.extra.hand : name, [hb, hn] = !hd_ ? [] : await Promise.all([tex(`${base}${hd_}_hb.webp`, { an: 8 }), tex(`${base}${hd_}_hn.webp`, { an: 8 })]); const [wb, wn, wh] = await Promise.all([M.geo.wear ? tex(`${base}${name}_wb.webp`, { an: 8 }) : null, M.geo.wear ? tex(`${base}${name}_wn.webp`, { an: 4 }) : null, M.sheets.some(s => s.ex.bake != null) ? tex(`${base}${name}_h.webp`, { an: 8, clamp: 1 }) : null]); const [w1, w2] = name === 'boy' ? await Promise.all([tex(`${base}boy_w1.webp`, { an: 8, clamp: 1 }), tex(`${base}boy_w2.webp`, { an: 4, clamp: 1 })]) : [], C = new Char(M, buf, b, n, h, M.extra.cap ? HCAP(...M.extra.cap) : caps, { ...opt, name, hb, hn, wb, wn, wh, w1, w2, robe: /^(master|he|woman)$/.test(name) }); C.lidNormals(); C.wrists(); if(name==='master'){C.cuffs(); C.hatHair=fitHair(C);} if (name === 'f2') C.shave(); return C; }
  constructor(M, buf, tb, tn, th, caps, opt) {
    this.M = M; this.robe = opt.robe; this.ca = { value: new Float32Array(52) }; this.cb = { value: new Float32Array(52) }; this.dn = { value: [V4(0, 0, 0, 0), V4(0, 0, 0, 0)] }; this.dd = { value: V4(0, 0, 1, 0) }; this.ga = { value: [...Array(6)].map(() => V4(0, 0, 0, 0)) }; this.gb = { value: [...Array(6)].map(() => V4(0, 0, 0, 0)) }; this.gn = 0; this.bg = { value: V4(0, 0, 0, 0) }; this.fill = { value: opt.fill ?? .085 }; this.rig = new Rig(M); this.group = new THREE.Group(); this.meshes = []; const S = M.sheets, nm = Object.fromEntries(S.map((s, i) => [s.name, i])); for (const s of S) { if (s.name === 'skirtL') s.ex.sew = [[0, s.nu - 1, nm.skirtB, 0, 8]]; if (s.name === 'skirtB') s.ex.sew = [[0, s.nu - 1, nm.skirtR, 0, 8]]; if (s.name === 'skirtL') s.ex.th = .010; if (s.name === 'skirtB') s.ex.th = .003; } { const L = S[nm.skirtL], R = S[nm.skirtR]; if (L && R) { const n = 7, o = []; for (let i = 0; i < n; i++) { const th = L.ex.ta + (L.ex.tb - L.ex.ta) * i / (L.nu - 1) + 2 * Math.PI, h = (th - R.ex.ta) / (R.ex.tb - R.ex.ta) * (R.nu - 1); if (h >= 0 && h <= R.nu - 1) o.push([i, nm.skirtR, Math.round(h)]); } for (let h = 0; h < R.nu; h++) { const th = R.ex.ta + (R.ex.tb - R.ex.ta) * h / (R.nu - 1) - 2 * Math.PI, i = (th - L.ex.ta) / (L.ex.tb - L.ex.ta) * (L.nu - 1); if (i >= 0) o.push([Math.min(L.nu - 1, Math.round(i)), nm.skirtR, h]); } L.ex.over = o; } } if (opt.prep) opt.prep(M);
    this.cloth = new Cloth(M, buf, this.rig, caps); this.rig.tc = (caps || []).filter(c => /^(pelvis|spine\d)$/.test(c.a) && /^(pelvis|spine\d)$/.test(c.b) && c.g.includes('arm')).map(c => ({ i: this.rig.ix[c.a], j: this.rig.ix[c.b], ao: c.ao, bo: c.bo, ra: c.ra, rb: c.rb })); if (!this.rig.tc.length) this.rig.tc = null; const A = (s, T) => new T(buf, s[0], s[1]), DQ = o => { const q = new Uint16Array(buf, o.q[0], o.q[1]), f = new Float32Array(q.length), k = o.k; for (let i = 0; i < q.length; i++) f[i] = o.lo[i % k] + q[i] * o.st[i % k]; return f; };
    this.tBone = new THREE.DataTexture(this.rig.tex, 3, 64, THREE.RGBAFormat, THREE.FloatType); this.tBone.needsUpdate = true; this.tPos = new THREE.DataTexture(this.cloth.tex, this.cloth.tw, this.cloth.rows, THREE.RGBAFormat, THREE.FloatType); this.tPos.needsUpdate = true;
    const V = (body, decl = '') => COMMON + SKINV + `in vec4 col; ${decl} void main(){ mat4x3 M=bone(); vec3 p=M*vec4(position,1.); vec3 n=mat3(M)*normal; fill(p,n,mat3(M)); dent(p,n); ${body} gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`;
    /* 每根骨頭屬於身體哪一塊：畫輪廓的時候，手臂跟身體、一根一根手指才分得開 */ this.pid = { value: new Float32Array(64) }; for (const [n, i] of Object.entries(this.rig.ix)) { const S = n.endsWith('L') ? 0 : 1, f = /^f(\d)\d[LR]$/.exec(n); this.pid.value[i] = f ? 20 + S * 20 + +f[1] * 3 : /^(uarm|larm)/.test(n) ? 6 + S * 3 : /^hand/.test(n) ? 20 + S * 20 : /^(thigh|shin|foot|toe)/.test(n) ? 12 + S * 3 : /^(neck|head)/.test(n) ? 4 : n === 'wpn' ? 60 : 1; }
    const mk = (geo, vs, fs, u, o = {}) => { const mat = new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, vertexShader: vs, fragmentShader: fs, uniforms: { ...U, uBone: { value: this.tBone }, uDn: this.dn, uDd: this.dd, uBg: this.bg, uFill: this.fill, uGa: this.ga, uGb: this.gb, uCa: this.ca, uCb: this.cb, uPos: { value: this.tPos }, ...u }, side: THREE.DoubleSide, defines: o.def || {}, alphaToCoverage: !!o.a2c }), dep = new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, ...depOf(vs, o.dfs, o.pid, o.fl), uniforms: { ...mat.uniforms, uPid: this.pid }, side: THREE.DoubleSide, defines: { ...(o.def || {}), DEPTH: 1 } }), m = new THREE.Mesh(geo, mat); m.frustumCulled = false; m.userData = { mat, dep, cast: o.cast !== false }; this.group.add(m); this.meshes.push(m); return m; };
    const geo = g => { const q = M.geo[g], G = new THREE.BufferGeometry(); (this.geos ??= {})[g] = G; const P0 = DQ(q.pos), nr = A(q.nor, Int8Array); if (opt.tuck && g === 'solid') { const [y0, y1, y2, dz] = opt.tuck, tr = MN.indexOf('trouser'); for (let i = 0; i < q.n; i++) { const y = P0[i * 3 + 1]; if (y < y0 || y > y2 || Math.abs(P0[i * 3]) > .30 || nr[i * 4 + 3] !== tr) continue; const t = Math.min(1, (y - y0) / (y1 - y0)), x_ = P0[i * 3], ix = Math.min(1, Math.max(0, (Math.abs(x_) - .015) / .06)), d = dz * t * t * (3 - 2 * t) * ix * (1 - Math.max(0, -Math.sign(x_) * nr[i * 4] / 127)); for (let j = 0; j < 3; j++) P0[i * 3 + j] -= nr[i * 4 + j] / 127 * d; } } G.setAttribute('position', new THREE.BufferAttribute(P0, 3)); const nn = new Int8Array(q.n * 4), mi = new Uint8Array(q.n); for (let i = 0; i < q.n; i++) { nn[i * 4] = nr[i * 4]; nn[i * 4 + 1] = nr[i * 4 + 1]; nn[i * 4 + 2] = nr[i * 4 + 2]; mi[i] = nr[i * 4 + 3]; } G.setAttribute('normal', new THREE.BufferAttribute(nn, 4, true)); G.setAttribute('mi', new THREE.BufferAttribute(mi, 1)); G.setAttribute('uv', new THREE.BufferAttribute(DQ(q.uv), 2)); G.setAttribute('bi', new THREE.BufferAttribute(A(q.bi, Uint8Array), 4)); G.setAttribute('bw', new THREE.BufferAttribute(A(q.bw, Uint8Array), 4, true)); G.setAttribute('col', new THREE.BufferAttribute(A(q.col, Uint8Array), 4, true)); G.setAttribute('tan', new THREE.BufferAttribute(A(q.tan, Int8Array), 4, true)); if (q.fd) { G.setAttribute('fd', new THREE.BufferAttribute(A(q.fd, Int16Array), 4, true)); G.setAttribute('fn', new THREE.BufferAttribute(A(q.fn, Int8Array), 4, true)); } G.setIndex(new THREE.BufferAttribute(A(q.idx, q.idx[2] === 'u2' ? Uint16Array : Uint32Array), 1)); return G; };
    { const h = S.find(s => s.name === 'flapF'), hy = M.extra.hipY; if (h) { const P = new Float32Array(buf, h.P[0], h.P[1]); let y0 = 9, y1 = 0; for (let i = 1; i < P.length; i += 3) { y0 = Math.min(y0, P[i]); y1 = Math.max(y1, P[i]); } opt.tuck = [y0 - .14, y0, y1, .014]; } if (hy) { opt.leg = M.extra.pant.map(x => x ** 2.2 * .92); opt.legY = [hy[0] - .16, hy[2] + .004]; } }
    const mu = this.mu = matU(); if (M.extra.pant && M.extra.pant[0]) { const c = M.extra.pant.map(x => x ** 2.2 * .80); opt.pal = { trouser: [c, c.map(x => x * 1.25)], ...(M.extra.pal || {}), ...(opt.pal || {}) }; } else if (M.extra.pal) opt.pal = { ...M.extra.pal, ...(opt.pal || {}) }; if (opt.pal) for (const k in opt.pal) { const i = MN.indexOf(k), [a, b] = opt.pal[k]; Object.assign(mu.mA.value[i], { x: a[0], y: a[1], z: a[2] }); Object.assign(mu.mB.value[i], { x: b[0], y: b[1], z: b[2] }); } this.u = { uTear: { value: 0 }, uF: { value: [...Array(11)].map((_, i) => V4(...M.extra.face.f.slice(i * 4, i * 4 + 4))) }, uE: { value: [...Array(6)].map(() => V4(0, 0, 0, 0)) }, uFT: { value: V3(M.extra.face.k, M.extra.face.y, M.extra.face.z) }, uLid: { value: new THREE.Color('#' + M.extra.face.lid) }, uBd: { value: 0 }, uIr: { value: V4(...(M.extra.face.ir || [.0061, 1, .72, 1])) } }; this.face = new Face(this.u);
    if (M.geo.solid) mk(geo('solid'), V(`vP=p; vN=n; vUv=uv; vM=int(mi+.5); vAO=col.a; vE=vec4(9.); vB0=position;`, `in float mi; out vec3 vB0,vP,vN; out vec2 vUv; flat out int vM; out float vAO; out vec4 vE;`), COMMON + LIT + FORM + CLOTHF, { uTA: { value: TA }, ...mu, uTear: { value: 0 } });
    const sk = this.sk0 = { value: V3(...(M.extra.skin || opt.skin || [1, 1, 1])) }, wt = this.wt = { value: V3(...(opt.wt || M.extra.wt || [1, 1, 1])) }; if (M.geo.wear) {
      const drape=fitRobe(this,M,opt.name);
      const nf = M.extra.npc && M.extra.face.f[1] > 0, v0 = V(`${drape}vP=p; vN=n; vUv=uv*3.; vWu=uv; vM=7; vAO=col.a; vE=vec4(9.); vB0=position;`, `${drape?'uniform vec4 uFit,uTrail;':''}in float mi; out vec3 vB0,vP,vN; out vec2 vUv,vWu; flat out int vM; out float vAO; out vec4 vE;` + (nf ? `uniform vec3 uFT; out vec3 vBP;` + FACE_VERT : '')); mk(geo('wear'), nf ? v0.replace('vec3 p=M*vec4(position,1.);', 'vBP=(position-vec3(0.,uFT.yz))/uFT.x; vec3 p=M*vec4(faceMove(vBP)*uFT.x+vec3(0.,uFT.yz),1.);') : v0, COMMON + LIT + FORM + CLOTHF, { uTA: { value: TA }, ...mu, uTear: { value: 0 }, ...(drape ? {uFit:this.fit,uTrail:this.trail} : {}), uWb: { value: opt.wb }, uWn: { value: opt.wn }, uWt: wt, uHr: this.red = { value: V4(0, 0, 0, 0) }, uShoe: this.shoe = { value: V4(0, 0, 0, 0) }, uLeg: { value: opt.leg ? V4(...opt.leg, 1) : V4(0, 0, 0, 0) }, uChin: { value: M.extra.npc && M.extra.solidHair ? V3(0, M.jp[M.names.indexOf('head')][1] - .02, .065) : V3(0, 9, 0) }, uElb: { value: V3(...M.jp[M.names.indexOf('larmL')].map((x, i) => i ? x : Math.abs(x))) }, uLegY: { value: opt.legY || [0, 0] }, uSkn: this.skn = { value: M.extra.skn ? V4(...M.extra.skn, 1) : V4(0, 0, 0, 0) }, uNk: { value: M.extra.nk ? V4(...M.tint.map((x, i) => Math.pow(x / 255, 2.2) * [sk.value.x, sk.value.y, sk.value.z][i]), M.extra.nk) : V4(0, 0, 0, 0) }, ...(nf ? { uF: this.u.uF, uE: this.u.uE, uFT: this.u.uFT, uLid: this.u.uLid, uBd: this.u.uBd, uIr: this.u.uIr } : {}) }, { fl: 64, def: { WEAR: 1, ...(M.extra.npc ? { NPCW: 1 } : {}), ...(nf ? { FACE: 1 } : {}) } }); }
    const tint = M.tint.map(x => x / 255); if (M.geo.skin) this.skin = mk(geo('skin'), V(`vP=p; vN=n; vUv=uv; vC=col; vR=position;`, `uniform vec3 uFT; out vec3 vP,vN,vR,vBP; out vec2 vUv; out vec4 vC;` + FACE_VERT).replace('vec3 p=M*vec4(position,1.);', 'vec3 q0=position; vBP=(position-vec3(0.,uFT.yz))/uFT.x; if(col.r<.9) q0=faceMove(vBP)*uFT.x+vec3(0.,uFT.yz); vec3 p=M*vec4(q0,1.);'), COMMON + LIT + FORM + SKINF, { uB: { value: tb }, uNm: { value: tn }, uTint: { value: V3(...(this.tint0 = tint)) }, uArm: { value: M.extra.arm ? V4(...M.extra.arm, 1) : V4(0, 0, 0, 0) }, uSk: sk, uF: this.u.uF, uE: this.u.uE, uFT: this.u.uFT, uLid: this.u.uLid, uBd: this.u.uBd, uIr: this.u.uIr, uHu: this.hurt ||= { value: [0, 0, 0, 0] }, ...(opt.w1 ? { uW1: { value: opt.w1 }, uW2: { value: opt.w2 }, uWd: { value: V3(-.1, 1.79897, 5) }, uHB: { value: this.hB = new Float32Array(9) } } : {}) }, { fl: 128, def: opt.w1 ? { HURT: 1 } : {} });
    if (!M.geo.solid) 0; if (M.geo.hand) mk(geo('hand'), (M.fist ? q => q.replace('mat4x3 M=bone(); vec3 p=M*vec4(position,1.); vec3 n=mat3(M)*normal;', 'mat4x3 M=bone(); float hf=fd.w>0.?uFst.x:uFst.y; vec3 p=M*vec4(position+fd.xyz*uFst.z*hf,1.); vec3 n=mat3(M)*mix(normal,fn.xyz,hf);').replace('in vec4 col;', 'in vec4 col; in vec4 fd,fn; uniform vec3 uFst;').replace('fill(p,n,mat3(M));', '{ vec3 p1=p; fill(p1,n,mat3(M)); p=mix(p,p1,(1.-hf)*.10); }') : q => q)(V(`vP=p; vN=n; vUv=uv; vWk=wk;`, `in float wk; out float vWk; out vec3 vP,vN; out vec2 vUv;`)), COMMON + LIT + FORM + HANDF, { uFst: this.fst = { value: new THREE.Vector3(0, 0, M.fist?.st || 0) }, uSk: sk, uHb: { value: opt.hb }, uHn: { value: opt.hn }, uAw: this.aw = { value: V4(1, 1, 1, 0) } }, { fl: 128 });
    const hu = { uH: { value: th }, uHair: { value: V3(...(M.extra.hair || opt.hair || [.020, .0165, .0150])) } };
    if (M.geo.hair) mk(geo('hair'), V(`vP=p; vN=n; vUv=uv; vC=vec4(col.r,col.g,col.a<.5?-1.:1.,1.); vSp=col.b; vTg=mat3(M)*tan.xyz;`, `in vec4 tan; out vec3 vP,vN,vTg; out vec2 vUv; out vec4 vC; out float vSp;`), COMMON + LIT + FORM + HAIRF, hu, { a2c: true, cast: !!M.extra.solidHair, dfs: COMMON + 'layout(location=0) out vec4 o;' + `uniform sampler2D uH; in vec2 vUv; in vec4 vC; void main(){ if(vC.b>-.5&&texture(uH,vUv).b<.45) discard; o=vec4(1.);}` });
    // 布片
    const P = [], I = [], add = (s, f) => { }; const AC = [0, 1].map(() => ({ gv: [], ga: [], ge: [], uv: [], mi: [], idx: [], wu: [], O: 0 })); const hv = { g: [], s: [], off: [], uv: [], c: [], idx: [], n: 0 };
    for (const s of this.cloth.S) {
      const W = s.ex.wrap ? 1 : 0; if (s.mat === 'hair') { const SH = M.extra.solidHair; for (const [u0, u1, v0, v1, w, off, slot, shd] of s.ex.cards) { const seg = 18, b = hv.n, wu = w; for (let k = 0; k <= seg; k++) { const t = k / seg, g = [(u0 + (u1 - u0) * t) * (s.nu - 1), (v0 + (v1 - v0) * t) * (s.nv - 1)]; for (const q of [-1, 1]) { hv.g.push(...g, q * .5 * wu * (s.kind === 'lock' ? (.16 + .42 * Math.min(1, t * 2.2)) * (1 - (SH ? .96 : .72) * t * t) : (.75 + .5 * Math.sin(Math.PI * Math.min(1, t * 1.3))) * (SH ? (1 - .97 * Math.pow(Math.max(0, (t - .42) / .58), 1.5)) * (v0 > .02 ? Math.min(1, .04 + t * 4) : 1) : 1)), off + .004 * Math.sin(t * 7 + u0 * 40)); hv.s.push(s.nu, s.nv, s.row, W); hv.uv.push((slot + .5 + .5 * q * .96) / 4, t); hv.c.push(shd * (.8 + .2 * Math.min(1, off / .012)), t, SH ? -1 : v0 < .02 || s.kind === 'lock' ? 1 : 0, .55 + .45 * Math.min(1, off / .012)); hv.n++; } } for (let k = 0; k < seg; k++) { const a = b + k * 2; hv.idx.push(a, a + 2, a + 3, a, a + 3, a + 1); } } continue; }
      const ac = AC[s.ex.bake != null ? 1 : 0], { gv, ga, ge, uv, mi, idx, wu } = ac, O = ac.O; const f = s.kind === 'ribbon' || s.kind === 'sash' ? 1 : 2, cu = (W ? s.nu : s.nu - 1) * f, cv = (s.nv - 1) * f, X = s.X, rx = (i, j) => { const a = Math.min(s.nu - 1, Math.floor(i)), b = Math.min(s.nv - 1, Math.floor(j)), a1 = Math.min(s.nu - 1, a + 1), b1 = Math.min(s.nv - 1, b + 1), u = i - a, v = j - b, q = (a, b, k) => X[(b * s.nu + a) * 2 + k]; return [0, 1].map(k => (q(a, b, k) * (1 - u) + q(a1, b, k) * u) * (1 - v) + (q(a, b1, k) * (1 - u) + q(a1, b1, k) * u) * v); };
      for (let j = 0; j <= cv; j++) for (let i = 0; i <= cu; i++) { const gx = i / f, gy = j / f; let u, v, e; if (W) { const k = gx / s.nu * 2, kk = k <= 1 ? k : 2 - k, r = rx(Math.min(gx, s.nu / 2) * 0, gy), hh = X[(Math.min(s.nv - 1, Math.floor(gy)) * s.nu + s.nu / 2) * 2 + 1]; u = k * hh; v = r[0]; e = [9, gy < .5 && s.kind === 'sleeve' ? v : 9, X[((s.nv - 1) * s.nu) * 2] - v, s.ex.bw ?? .045]; } else { const r = rx(gx, gy), l = rx(0, gy)[0], R = rx(s.nu - 1, gy)[0], b = rx(gx, s.nv - 1)[1]; u = r[0]; v = r[1]; const sewL = s.name === 'skirtB' || s.name === 'skirtR', sewR = s.name === 'skirtL' || s.name === 'skirtB', op = gy > 7.5; e = [sewL && !op ? 9 : u - l, sewR && !op ? 9 : R - u, b - v, s.ex.bw ?? (s.kind === 'ribbon' ? -1 : .045)]; }
        ga.push(gx, gy); gv.push(s.nu, s.nv, s.row, W || (s.kind === 'skirt' || s.kind === 'coat' ? 2 : 0)); uv.push(u, v); wu.push(((s.ex.bake || 0) + .006 + .988 * i / cu) / 2, .01 + .98 * j / cv); ge.push(...e); mi.push(Math.max(0, MN.indexOf(s.mat))); }
      const w1 = cu + 1; for (let j = 0; j < cv; j++) for (let i = 0; i < cu; i++) { const a = O + j * w1 + i; idx.push(a, a + w1, a + 1, a + 1, a + w1, a + w1 + 1); } ac.O += w1 * (cv + 1);
    }
    const sg = (o) => { const G = new THREE.BufferGeometry(); G.setAttribute('position', new THREE.BufferAttribute(new Float32Array(o.length / 2 * 3), 3)); return G; };
    AC.forEach(({ gv, ga, ge, uv, mi, idx, wu, O }, B) => { if (!O) return; const G = sg(ga); G.setAttribute('wu', new THREE.Float32BufferAttribute(wu, 2)); G.setAttribute('g', new THREE.Float32BufferAttribute(ga, 2)); G.setAttribute('s', new THREE.Float32BufferAttribute(gv, 4)); G.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); G.setAttribute('e', new THREE.Float32BufferAttribute(ge, 4)); G.setAttribute('mi', new THREE.Float32BufferAttribute(mi, 1)); G.setIndex(idx); const ms = mk(G, COMMON + SHEETV + `in vec2 g; in vec4 s,e; in float mi; out vec3 vP,vN; out vec2 vUv; flat out int vM; out float vAO; out vec4 vE; out float vPl; in vec2 wu; out vec2 vWu; void main(){ vWu=wu;  vec3 P,Du,Dv; float cv; sheet(g,int(s.x),int(s.y),int(s.z),s.w>.5&&s.w<1.5,P,Du,Dv,cv); vPl=s.w>1.5?1.:0.; vP=P; vN=normalize(cross(Dv,Du)); vUv=uv; vM=int(mi+.5); vAO=clamp(.92+cv*.70,.52,1.10)*(s.w>.5&&s.w<1.5?1.:mix(.72,1.,smoothstep(0.,3.,g.y))); vE=e; gl_Position=projectionMatrix*viewMatrix*vec4(P,1.); }`, COMMON + LIT + FORM + CLOTHF, { uTA: { value: TA }, ...mu, uTear: this.u.uTear, ...(B ? { uWb: { value: opt.wh }, uWn: { value: opt.wn }, uWt: wt } : {}) }, { def: B ? { SHEET: 1, WEAR: 1 } : { SHEET: 1 } }); if (!B) this.sheet = ms; });
    if (hv.n) { const G = new THREE.BufferGeometry(); G.setAttribute('position', new THREE.BufferAttribute(new Float32Array(hv.n * 3), 3)); G.setAttribute('g', new THREE.Float32BufferAttribute(hv.g, 4)); G.setAttribute('s', new THREE.Float32BufferAttribute(hv.s, 4)); G.setAttribute('uv', new THREE.Float32BufferAttribute(hv.uv, 2)); G.setAttribute('col', new THREE.Float32BufferAttribute(hv.c, 4)); G.setIndex(hv.idx); mk(G, COMMON + SHEETV + `in vec4 g,s,col; out vec3 vP,vN,vTg; out vec2 vUv; out vec4 vC; out float vSp; void main(){ vec3 P,Du,Dv; float cv; sheet(g.xy,int(s.x),int(s.y),int(s.z),s.w>.5&&s.w<1.5,P,Du,Dv,cv); vec3 T=normalize(Dv),N=normalize(cross(Dv,Du)); N=normalize(N-T*dot(N,T)); vec3 B=normalize(cross(N,T)); if(dot(B,Du)<0.) B=-B; float q=uv.y; vP=P+B*g.z+N*g.w; vN=normalize(N+B*sign(g.z)*.5); vTg=T; vUv=uv; vC=vec4(col.r,col.g,col.b,col.a); vSp=1.; gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.); }`, COMMON + LIT + FORM + HAIRF, hu, { a2c: true, cast: !!M.extra.solidHair, dfs: COMMON + 'layout(location=0) out vec4 o;' + `uniform sampler2D uH; in vec2 vUv; in vec4 vC; void main(){ if(vC.b>-.5&&texture(uH,vUv).b<.45) discard; o=vec4(1.);}` }); }
  }
  /** 給光影用的身體膠囊（世界座標），順便算臉的左右、上下方向給血的厚度用 */
  formCaps() { const r = this.rig, L = this.fc_ ||= (() => { const C = this.cloth.caps, W = [['thighL', 'shinL'], ['thighR', 'shinR'], ['shinL', 'footL'], ['shinR', 'footR'], ['uarmL', 'larmL'], ['uarmR', 'larmR'], ['larmL', 'handL'], ['larmR', 'handR'], ['pelvis', 'pelvis'], ['spine1', 'spine1'], ['spine3', 'spine3'], ['neck', 'head'], ['head', 'head']]; return W.map(([a, b]) => { const c = C.find(q => q.a === a && q.b === b); return c && !(this.robe && /thigh|shin/.test(a)) ? { i: r.ix[a], j: r.ix[b], a: c.ao, b: c.bo, ra: c.ra * (/arm|hand/.test(a) ? .80 : .92), rb: c.rb * (/arm|hand/.test(a) ? .80 : .92) } : null; }); })(), A = this.ca.value, B = this.cb.value, put = (o, k, i, v, w) => { const q = qr(r.Q[i], v || [0, 0, 0]), p = r.P[i]; o[k] = p[0] + q[0]; o[k + 1] = p[1] + q[1]; o[k + 2] = p[2] + q[2]; o[k + 3] = w; };
    for (let n = 0; n < 13; n++) { const c = L[n]; if (!c) { A[n * 4 + 3] = 0; continue; } put(A, n * 4, c.i, c.a, c.ra); put(B, n * 4, c.j, c.b, c.rb); }
    if (this.hB) { const q = r.Q[r.ix.head]; [[1, 0, 0], [0, 1, 0], [0, 0, 1]].forEach((v, i) => { const w = qr(q, v); for (let k = 0; k < 3; k++) this.hB[i * 3 + k] = w[k]; }); } }
  sync() { this.hatHair?.(); if (this.fst) { const w = this.rig.fw; this.fst.value.x = w.R; this.fst.value.y = w.L; } this.formCaps(); this.tBone.needsUpdate = true; this.tPos.needsUpdate = true; }
}
