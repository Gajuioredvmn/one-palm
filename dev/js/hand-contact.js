// 在雙方完成關節限制與避讓之後，以持刀腕為軸，求掌緣剛好離開前臂的位置。
import { sub, mad, dot, len, mul, norm, cross, ss, clamp } from './m.js';

const cache=new WeakMap();
function handVertices(r,g){
  if(cache.has(g))return cache.get(g);
  const bi=g.attributes.bi.array, ids=[];
  for(let i=0;i<bi.length;i+=4)
    if(/^(handR|f[1-5][1-3]R)$/.test(r.names[bi[i]]))ids.push(i/4);
  cache.set(g,ids);
  return ids;
}

// 沿外法線移動。對每個頂點解它到前臂軸的最短距離，取最外層解。
// 手掌可順著手腕的弧面包過去，手指也必須留在皮膚外側。
export function forearmClearance(hand,attacker,normal){
  const r=hand.r,g=hand.C.geos?.hand;
  if(!g)return 0;
  const w=attacker.bone('handR'), dir=sub(attacker.bone('larmR'),w), L=len(dir);
  if(L<.01)return 0;
  const u=mul(dir,1/L), side=cross(u,normal);
  const {position,bi,bw}=g.attributes, point=[];
  let shift=0;
  for(const i of handVertices(r,g)){
    r.skin(point,0,position.array,i*3,bi.array,bw.array,i*4);
    const x=point[0]-w[0],y=point[1]-w[1],z=point[2]-w[2];
    const along=x*u[0]+y*u[1]+z*u[2];
    if(along<-.045||along>L)continue;
    const radius=attacker.s*(.027+.008*ss(.055,.154,along)+.008*(1-ss(-.025,.013,along)));
    const across=x*side[0]+y*side[1]+z*side[2];
    const sq=radius*radius-across*across;
    if(sq<=0)continue;
    const depth=x*normal[0]+y*normal[1]+z*normal[2];
    if(depth>-.07)shift=Math.max(shift,Math.sqrt(sq)-depth);
  }
  return shift;
}

export function catchWrist(t,a,bind){
  const x=a.m.t-bind.tc, y=t.m.t-bind.stop;
  const k=ss(-.107,-.016,x)*(1-ss(.042,.165,y));
  if(k<=0)return;
  const w=a.bone('handR'), arm=sub(a.bone('larmR'),w),u=norm(arm);
  const inward=t.palm.R.n;
  // 固定從掌心這側接刀，切勿在掌心穿過軸線後反向求解。
  const n=norm(sub(mul(inward,-1),mul(u,-dot(u,inward))));
  if(len(n)<.9)return;
  const center=mad(w,arm,.30), aim=mad(center,n,.032*a.s);
  const delta=sub(aim,t.palmAt()), d=len(delta);
  if(d>.31)return;
  const r=t.r;
  r.arm('R',mad(t.bone('handR'),delta,k*clamp(.13/Math.max(.001,d))));
  r.write();
  const amount=forearmClearance(t,a,n);
  if(amount>.0001){
    r.arm('R',mad(t.bone('handR'),n,Math.min(.082,amount)*k));
    r.write();
  }
}

// 回身掌：沿掌勁方向投影，保留各小格內最靠近背部的掌面頂點。
// 只在接觸的幾幀取樣，背面三角形跟隨骨架，不使用站直時的碰撞體。
const patches=new WeakMap();
function backPatch(r,g){
  if(patches.has(g))return patches.get(g);
  const bi=g.attributes.bi.array,I=g.index.array;
  const map=new Int32Array(bi.length/4).fill(-1),ids=[],faces=[];
  for(let i=0;i<map.length;i++){
    if(/^(spine.|neck|clav.|uarm.)$/.test(r.names[bi[i*4]])) {
      map[i]=ids.length; ids.push(i);
    }
  }
  for(let i=0;i<I.length;i+=3){
    const a=map[I[i]],b=map[I[i+1]],c=map[I[i+2]];
    if(a>=0&&b>=0&&c>=0)faces.push(3*a,3*b,3*c);
  }
  const patch={ids,faces,xyz:new Float32Array(3*ids.length)};
  patches.set(g,patch);
  return patch;
}

const N=64, scale=200, bins=new Float32Array(3*N*N);
const cell=x=>Math.floor(N/2+x*scale);
function project(p,origin,x,y,n,out,j){
  const a=p[0]-origin[0],b=p[1]-origin[1],c=p[2]-origin[2];
  out[j]=x[0]*a+x[1]*b+x[2]*c;
  out[j+1]=y[0]*a+y[1]*b+y[2]*c;
  out[j+2]=n[0]*a+n[1]*b+n[2]*c;
}

// 掌面相對於三角形的深度。以實際取樣點的重心座標內插，不用格子中心。
function overlap(v,faces){
  let deep=-Infinity;
  for(let i=0;i<faces.length;i+=3){
    const a=faces[i],b=faces[i+1],c=faces[i+2];
    const x=v[a],y=v[a+1],z=v[a+2];
    if(Math.min(z,v[b+2],v[c+2])>.14||Math.max(z,v[b+2],v[c+2])<-.14)continue;
    const l=Math.max(0,cell(Math.min(x,v[b],v[c]))),r=Math.min(N-1,cell(Math.max(x,v[b],v[c])));
    if(l>r)continue;
    const lo=Math.max(0,cell(Math.min(y,v[b+1],v[c+1]))),hi=Math.min(N-1,cell(Math.max(y,v[b+1],v[c+1])));
    if(lo>hi)continue;
    const dx=v[b]-x,dy=v[b+1]-y,ex=v[c]-x,ey=v[c+1]-y,det=dx*ey-dy*ex;
    if(Math.abs(det)<1e-10)continue;
    for(let row=lo;row<=hi;row++)for(let col=l;col<=r;col++){
      const j=3*(row*N+col);
      if(bins[j+2]===-Infinity)continue;
      const px=bins[j]-x,py=bins[j+1]-y;
      const u=(px*ey-py*ex)/det,w=(py*dx-px*dy)/det;
      if(u>=0&&w>=0&&u+w<=1)deep=Math.max(deep,bins[j+2]-z-u*(v[b+2]-z)-w*(v[c+2]-z));
    }
  }
  return deep;
}

export function settleBack(p,t){
  const dt=p.m.t-p.m.strike.tc, hand=p.C.geos?.hand;
  if(dt<-.09||dt>.115||!hand||!p.palm?.R)return;
  const o=t.zone('back'), n=p.palm.R.n, x=norm(cross(n,[0,1,0])), y=cross(n,x);
  if(len(sub(p.palmAt(),o))>.20)return;
  bins.fill(-Infinity);
  const pt=[],q=[],h=hand.attributes;
  for(const i of handVertices(p.r,hand)){
    p.r.skin(pt,0,h.position.array,3*i,h.bi.array,h.bw.array,4*i);
    project(pt,o,x,y,n,q,0);
    const u=cell(q[0]),w=cell(q[1]),j=3*(N*w+u);
    if(u>=0&&w>=0&&u<N&&w<N&&q[2]>bins[j+2])bins.set(q,j);
  }
  const dent=t.C.dn.value[0],dir=t.C.dd.value;
  let depth=-Infinity;
  for(const g of [t.C.geos.skin,t.C.geos.wear]){
    if(!g?.index)continue;
    const {ids,faces,xyz}=backPatch(t.r,g),{position,bi,bw}=g.attributes;
    for(let j=0;j<ids.length;j++){
      const i=ids[j];
      t.r.skin(pt,0,position.array,3*i,bi.array,bw.array,4*i);
      // 同 glsl.dent 的主凹面，另留布紋的起伏餘量。
      if(dent.w>0){
        const a=pt[0]-dent.x,b=pt[1]-dent.y,c=pt[2]-dent.z,v=(b-.03)*.7;
        const d=dent.w*ss(.175,.05,Math.sqrt(a*a+v*v+c*c))*ss(.15,.08,a*dir.x+b*dir.y+c*dir.z)*ss(.17,.11,v);
        pt[0]+=d*dir.x;pt[1]+=d*dir.y;pt[2]+=d*dir.z;
      }
      project(pt,o,x,y,n,xyz,3*j);
    }
    depth=Math.max(depth,overlap(xyz,faces));
  }
  if(!Number.isFinite(depth))return;
  // 未接觸前不能吸向對手，離掌時也不能拖著走。
  const reach=.021*ss(-.036,0,dt)*(1-ss(0,.024,dt));
  const shift=clamp(depth+.0025,-reach,.065)*ss(-.09,-.04,dt)*(1-ss(.055,.115,dt));
  if(Math.abs(shift)<.0001)return;
  p.r.arm('R',mad(p.bone('handR'),n,-shift));
  p.r.write();
}
