import * as THREE from 'three';

// 同一組八個姿勢各烘兩種精度，第一排保留面部與衣褶。站位朝寨心，鏡頭移過去也看得到背影。
// 兩腳輪流走 4 步，支撐腳抵銷重心的前移。震波按距離傳到各排。
const base = `
uniform vec3 uO,uPulse; uniform vec2 uWatch;
uniform float uT,uQ;
uniform vec4 uK,soles;
in vec4 stand;
out vec3 tone;
mat2 turn(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
float stepZ(float t,float side){
  return .65*(smoothstep(side,side+1.,t)+smoothstep(side+2.,side+3.,t));
}
void main(){
 float phase=stand.z, r=length(stand.xy), size=stand.w;
 vec2 front=-stand.xy/r, right=vec2(front.y,-front.x);
 // 有人先探身，有人落後一步。受驚時撤後腳，另一隻腳留在地上。
 float seed=fract(phase*.731), time=uT*(.82+.34*seed);
 float dur=uT-uPulse.z-length(stand.xy-uPulse.xy)/24.-.23*seed;
 float brace=smoothstep(0.,.16,dur)*(1.-smoothstep(.28,1.03,dur));
 float duck=brace*(.38+seed);
 float retreat=smoothstep(.03,.31,dur)*(1.-smoothstep(.67,1.09,dur))*step(.52,seed);
 float glance=smoothstep(.56,.94,sin(time*1.17+phase))*(1.-brace);
 float t=clamp(uK.z/1.3*4.6-.6*fract(phase),0.,4.);
 float walk=t*.325, halfStep=sin(t*3.14159);
 float delay=(r-walk)/16.+.14*fract(phase*2.7);
 float age=uQ-delay, dt=.38+.31*fract(phase*1.7);
 float air=clamp((age-.08)/dt,0.,1.);
 float height=4.905*dt*dt*air*(1.-air);
 float roll=smoothstep(.02,dt+.08,age);
 float back=(.64+.42*fract(phase*1.3))*(1.-pow(1.-air,2.))+.22*smoothstep(dt+.08,dt+.38,age);
 vec2 pivot=stand.xy+front*(walk-back);
 float retreatFoot=-.285*retreat;
 float glanceSide=sign(sin(phase*17.));
 float look=clamp(dot(uWatch,right)/max(2.,r-dot(uWatch,-front)),-.73,.73);

 vec3 v=position;
`;
const figure = base.replace('void main()', 'in vec4 pigment; out vec3 N,V; void main()')+`
 float shift=sin(time*1.68+phase), breath=sin(time*3.21+phase);
 float load=smoothstep(-.04,.08,age)*(1.-smoothstep(.08,.24,age));
 float waist=smoothstep(.09,.92,v.y), shoulder=smoothstep(.84,1.34,v.y);
 float stepSide=smoothstep(-.075,.075,v.x-(soles.x+soles.z)*.5);
 float stepDelta=mix(stepZ(t,0.),stepZ(t,1.),stepSide)-walk;
 v*=size;
 v.z+=stepDelta*(1.-waist);
 v.y+=.112*max(0.,halfStep*(1.-2.*stepSide))*(1.-waist);
 float leaving=stepSide*(1.-waist);
 v.z+=retreatFoot*(leaving+.48*waist);
 v.y+=leaving*.092*sin(retreat*3.14159);
 v.x+=waist*(.063*shift-.066*halfStep);
 v.y+=waist*(.014*breath-.032*abs(halfStep)-.135*duck-.146*load);
 v.z+=shoulder*(.035*shift+.116*glance-.142*duck-.18*load);
 float arm=(.081*breath+(.58-.8*seed)*brace+.46*air+.19*uK.x*shift+.31*glance)*pigment.a;
 v.yz=turn(-arm)*(v.yz-vec2(1.31,0.))+vec2(1.31,0.);
 float head=smoothstep(1.36,1.58,v.y);
 float yaw=.19*sin(phase)+shoulder*(.10*shift+.21*glanceSide*brace)-look*(.42*shoulder+.58*head)
   +head*(.52*glance*glanceSide+.078*sin(time*2.1+phase));
 float nod=head*(.18*duck-.08*glance+.03*breath);
 v.yz=turn(nod)*(v.yz-vec2(1.44,.06))+vec2(1.44,.06);

 v.xz=turn(yaw)*v.xz;
 float tilt=roll*1.53;
 v.yz=turn(-tilt)*(v.yz-vec2(.84,0.))+vec2(.84-.645*roll+height,0.);
 v.y=max(.001,v.y);
 vec3 w=uO+vec3(0.,v.y,0.);
 w.xz+=pivot+v.x*right+v.z*front;
 vec3 n=normal;
 n.yz=turn(-arm)*n.yz; n.xz=turn(yaw)*n.xz; n.yz=turn(-tilt)*n.yz;
 N=vec3(0.,n.y,0.);N.xz=n.x*right+n.z*front; V=cameraPosition-w;
 tone=mix(pigment.rgb*vec3(1.15+.115*sin(phase),1.22,1.25-.13*sin(phase)),vec3(.77,.82,.81),.019*max(0.,r-8.7));
 gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);
}`;
const shade = `in vec3 tone,N,V; void main(){
 vec3 n=normalize(N),v=normalize(V);
 float light=.59+.51*smoothstep(-.27,.62,dot(n,vec3(-.58,.79,-.2)));
 float edge=smoothstep(.07,.39,abs(dot(v,n)));
 o=vec4(mix(vec3(.06,.068,.09),tone*light,edge*.91+.09)*(1.-.34*uDk),1.);
}`;
const shadow = base.replace('out vec3 tone;', 'out vec4 footDist; out vec4 shadePos;')+`
 vec2 q=v.xz*vec2(.99,1.50);
 vec2 feet=soles.yw*size, other=soles.xz*size;
 feet.y+=stepZ(t,1.)-walk+retreatFoot; other.y+=stepZ(t,0.)-walk;
 vec3 w=uO+vec3(0.,.014,0.);
 w.xz+=pivot+right*q.x+front*q.y;
 footDist=vec4(q-feet,q-other);
 shadePos=vec4(q,roll,height);
 gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);
}`;

// 陰影要逐像素算距離，四角頂點都落在腳印外，插值會讓整片透明。
const footShadow = `
in vec4 footDist,shadePos;
void main(){
 vec2 df=footDist.xy*vec2(1.,.66), db=footDist.zw*vec2(1.,.66);
 float sole=1.-smoothstep(.052,.236,min(length(df),length(db)));
 float blob=1.-smoothstep(.067,.86,length(shadePos.xy*vec2(1.22,1.12-.34*shadePos.z)));
 float alpha=(.58*sole*(1.-shadePos.z)+blob*(.25+.46*shadePos.z))/(1.+shadePos.w*6.);
 o=vec4(.097,.078,.068,alpha);
}`;
function bytes(s){return Uint8Array.from(atob(s),c=>c.charCodeAt(0));}
export function buildCrowd(models,mat,u,random) {
  const group=new THREE.Group(), offsets=models.map(()=>[]);
  for(let row=0;row<3;row++)for(let j=0;j<12;j++){
    const angle=((j-5.5)*11.6+(row%2?2.8:-2)+2*random())*Math.PI/180;
    const r=8.2+2.13*row+.59*random();
    const pose=(j*3+row*5+Math.floor(j/4))%8;
    offsets[pose+(row===0 && models.length>=16?8:0)].push(r*Math.sin(angle),r*Math.cos(angle),random()*25,.97+.11*random());
  }
  models.forEach(({p,c,i,feet},n)=>{
    if(!offsets[n].length)return;
    const pos=new Int16Array(bytes(p).buffer);
    const instances=new THREE.InstancedBufferAttribute(new Float32Array(offsets[n]),4);
    // 站姿資料給的是踝骨。用鞋底的落點對齊腳印和換步的分界。
    const sole=feet.map(([x,z])=>{
      let sx=0,sz=0,count=0;
      for(let j=0;j<pos.length;j+=3){
        const dx=pos[j]/5000-x,dz=pos[j+2]/5000-z;
        if(pos[j+1]<165 && dx*dx+dz*dz<.084){sx+=dx;sz+=dz;count++;}
      }
      return count?[x+sx/count,z+sz/count]:[x,z];
    });
    const uniforms={...u,soles:{value:new THREE.Vector4(...sole.flat())}};
    for(const body of [false,true]){
      const g=new THREE.InstancedBufferGeometry();
      g.instanceCount=instances.count;
      g.setAttribute('stand',instances);
      if(body){
        g.setAttribute('position',new THREE.BufferAttribute(Float32Array.from(pos,x=>x/5000),3));
        g.setAttribute('pigment',new THREE.BufferAttribute(bytes(c),4,true));
        g.setIndex(new THREE.BufferAttribute(new Uint16Array(bytes(i).buffer),1));
        g.computeVertexNormals();
      }else{
        g.setAttribute('position',new THREE.Float32BufferAttribute([-1,0,-1,1,0,-1,-1,0,1,1,0,1],3));
        g.setIndex([0,1,2,1,3,2]);
      }
      const m=body?mat(figure,shade,uniforms,{depthWrite:true}):mat(shadow,footShadow,uniforms);
      m.forceSinglePass=true;
      const mesh=new THREE.Mesh(g,m);
      mesh.frustumCulled=false;mesh.renderOrder=body?-10:-14;
      group.add(mesh);
    }
  });
  return group;
}
