// 寨主九環刀隨角色一起蒙皮。沿刀背至刃切開原網格，保留刀環、原材質、陰影和描邊。
// 斷片佔用骨骼紋理最後的空列。離開說書場景時還原原裝備。
import * as THREE from 'three';
const splitBone=63;
export function splitDao(actor){
  const r=actor.r, g=actor.C.geos.solid, bone=r.ix.wpn, joint=r.jp[bone];
  const attrs=g.attributes,src=g.index, n=attrs.position.count;
  const kept=[], part=[], extra=[];
  const sides=new Map();
  const dist=i=>{
    const p=attrs.position,x=p.getX(i)-joint[0];
    // 倒數第三、四枚刀環相隔 25 mm，斷線穿過其間，保留整環。
    const seam=x<-.029?.696:.699+.12*x+.012*Math.sin(129*x);
    return p.getY(i)-joint[1]-seam;
  };
  function corner(i,j,t,broken){
    const key=i+','+j+','+broken;
    if(sides.has(key))return sides.get(key);
    const k=n+extra.length;
    sides.set(key,k);extra.push({i,j,t,broken});return k;
  }
  // 三角形逐邊裁剪，兩邊共用同一斷線，避免原刀殘影。
  for(let k=0;k<src.count;k+=3){
    const a=[src.getX(k),src.getX(k+1),src.getX(k+2)];
    if(attrs.bi.getX(a[0])!==bone){kept.push(...a);continue;}
    const d=a.map(dist);
    if(d.every(x=>x<=0)){kept.push(...a);continue;}
    for(const broken of [false,true]){
      const poly=[];
      for(let b=0;b<3;b++){
        const c=(b+1)%3;
        if((d[b]>0)===broken)poly.push(broken?corner(a[b],a[b],0,true):a[b]);
        if((d[b]>0)!==(d[c]>0))poly.push(corner(a[b],a[c],d[b]/(d[b]-d[c]),broken));
      }
      for(let j=2;j<poly.length;j++)(broken?part:kept).push(poly[0],poly[j-1],poly[j]);
    }
  }
  const out=new THREE.BufferGeometry();
  for(const [name,a] of Object.entries(attrs)){
    const stride=a.itemSize, buf=new a.array.constructor((n+extra.length)*stride);
    buf.set(a.array);
    extra.forEach(({i,j,t,broken},k)=>{
      for(let u=0;u<stride;u++){
        const x=a.array[i*stride+u],y=a.array[j*stride+u];
        buf[(k+n)*stride+u]=name==='bi'&&broken&&u===0?splitBone:x+(y-x)*t;
      }
    });
    out.setAttribute(name,new THREE.BufferAttribute(buf,stride,a.normalized));
  }
  out.setIndex(kept.concat(part));
  const mesh=actor.C.meshes.find(m=>m.geometry===g);
  const start=new THREE.Vector3(...r.P[bone]), rot=new THREE.Quaternion(...r.Q[bone]);
  const grip=new THREE.Vector3(.046,.80,0),center=new THREE.Vector3(.034,.858,0);
  const anchor=grip.clone().applyQuaternion(rot).add(start);
  const pose=new THREE.Matrix4(), C=new THREE.Vector3(...joint).add(center);
  const angle=new THREE.Quaternion(), ax=new THREE.Vector3(1,0,0).applyQuaternion(rot);
  const flat=new THREE.Quaternion().setFromEuler(new THREE.Euler(-Math.PI/2,0,-.93,'YXZ'));
  const released=new THREE.Quaternion(),base=new THREE.Vector3(),pos=new THREE.Vector3();
  const landing=anchor.clone().add(new THREE.Vector3(-.39,0,.46));
  landing.y=.028;
  mesh.geometry=out;
  function write(){
    pose.makeRotationFromQuaternion(angle);
    pose.setPosition(pos.clone().sub(C.clone().applyQuaternion(angle)));
    const e=pose.elements;
    for(let i=0;i<3;i++)for(let j=0;j<4;j++)r.tex[splitBone*12+i*4+j]=e[j*4+i];
  }
  function hold(k){
    angle.setFromAxisAngle(ax,-.21*k).multiply(rot);
    pos.copy(center).sub(grip).applyQuaternion(angle).add(anchor);
    released.copy(angle);base.copy(pos);write();
  }
  hold(0);
  return {
    tip:()=>pos.toArray(), landing:landing.toArray(), hold,
    fall(t){
      const duration=Math.sqrt(2*(base.y-landing.y)/9.81);
      const a=Math.min(1,t/duration),b=Math.max(0,t-duration);
      pos.lerpVectors(base,landing,a);
      pos.y=base.y-(base.y-landing.y)*a*a;
      angle.slerpQuaternions(released,flat,a);
      if(b>0){
        const hop=Math.min(1,b/.187);
        pos.y+=.171*hop*(1-hop);
        pos.x-=.115*(1-Math.exp(-b*10));
        angle.multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1,0,0),.20*Math.sin(hop*Math.PI)));
      }
      write();return b;
    },
    restore(){mesh.geometry=g;out.dispose();}
  };
}
