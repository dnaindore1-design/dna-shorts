import * as THREE from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import MS from './mesh.js';
const V=(x,y,z)=>new THREE.Vector3(x,y,z),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sm=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},lerp=(a,b,u)=>a+(b-a)*u;
let sd=7;const rn=()=>(sd=sd*16807%2147483647)/2147483647;
const R=new THREE.WebGLRenderer({canvas:document.getElementById('gl'),antialias:true,preserveDrawingBuffer:true});
R.setPixelRatio(1);R.setSize(1080,1920,false);R.toneMapping=THREE.ACESFilmicToneMapping;
const env=new THREE.PMREMGenerator(R).fromScene(new RoomEnvironment(),.04).texture;
const cam=new THREE.PerspectiveCamera(60,1080/1920,.05,220);
/* ---------- inside the blood vessel ---------- */
const ves=new THREE.Scene();ves.fog=new THREE.FogExp2(0x5a0410,.034);ves.background=new THREE.Color(0x5a0410);ves.environment=env;ves.environmentIntensity=.22;
const cx=z=>Math.sin(z*.055)*2.6+Math.sin(z*.021)*3,cy=z=>Math.cos(z*.043)*2.1;
const LEN=170;{const g=new THREE.CylinderGeometry(5.4,5.4,LEN,110,420,true);g.rotateX(Math.PI/2);const p=g.attributes.position;
for(let i=0;i<p.count;i++){let x=p.getX(i),y=p.getY(i),z=p.getZ(i)-LEN/2+12;const a=Math.atan2(y,x);
const n=Math.sin(z*1.15+Math.sin(a*3)*1.3)*.22+Math.sin(a*9+Math.sin(z*.5)*2)*.12+Math.sin(a*5+z*.7)*.16+Math.sin(z*3.1+a*4)*.05+Math.sin(a*17+z*1.9)*.035;
const r=5.4+n;p.setXYZ(i,Math.cos(a)*r+cx(z),Math.sin(a)*r+cy(z),z)}g.computeVertexNormals();
ves.add(new THREE.Mesh(g,new THREE.MeshPhysicalMaterial({color:0xb01422,roughness:.5,clearcoat:.5,clearcoatRoughness:.35,side:THREE.BackSide,emissive:0x2a0006})))}
const vl=new THREE.PointLight(0xffd0b8,30,34,1.6),vb=new THREE.PointLight(0xff4a30,90,60,1.5);ves.add(vl,vb,new THREE.HemisphereLight(0xff8a80,0x400010,.5));
const pts=[],N0=26;for(let i=0;i<=N0;i++){const r=i/N0,h=.5*Math.sqrt(Math.max(0,1-r*r))*(.207+2.003*r*r-1.123*r**4);pts.push(new THREE.Vector2(r,-h*1.25))}
for(let i=N0-1;i>=0;i--)pts.push(new THREE.Vector2(pts[i].x,-pts[i].y));
const rg=new THREE.LatheGeometry(pts,40);
const fres=(m,c,p=2.2)=>{m.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <emissivemap_fragment>',`#include <emissivemap_fragment>\n float fr=pow(1.-abs(dot(normalize(vViewPosition),normal)),${p.toFixed(1)});totalEmissiveRadiance+=vec3(${c})*fr;`)};return m};
const rm=()=>fres(new THREE.MeshPhysicalMaterial({color:0xc90f1e,roughness:.34,clearcoat:.55,clearcoatRoughness:.3,emissive:0x3a0006}),'1.0,.22,.16');
const NC=230,cells=new THREE.InstancedMesh(rg,rm(),NC);cells.frustumCulled=false;ves.add(cells);
const C=[...Array(NC)].map(()=>{const a=rn()*6.283,r=Math.sqrt(rn())*4.1+.35;return{a,r,z:rn()*100,v:.55+rn()*.9,s:.42+rn()*.26,q:[rn()*6,rn()*6,rn()*6],w:[rn()-.5,rn()-.5,rn()-.5]}});
/* antibodies (Y) */
const yg=(()=>{const a=new THREE.CapsuleGeometry(.055,.34,4,10);a.translate(0,-.17,0);const b=new THREE.CapsuleGeometry(.05,.27,4,10);b.translate(0,.16,0);b.rotateZ(.62);const c=b.clone();c.rotateY(Math.PI);const t=new THREE.SphereGeometry(.085,12,10);t.translate(-.2,.27,0);const u=t.clone();u.rotateY(Math.PI);return mergeGeometries([a,b,c,t,u].map(x=>x.index?x.toNonIndexed():x))})();
const ym=fres(new THREE.MeshPhysicalMaterial({color:0x35f0ff,roughness:.25,emissive:0x0a8fb0,emissiveIntensity:1.1,clearcoat:1}),'.3,1.,1.',1.6);
const NA=110,ab=new THREE.InstancedMesh(yg,ym,NA);ab.frustumCulled=false;ves.add(ab);
/* hero cells that burst: [time, offset x,y,z] */
const HC=[[1.1,-1.15,1.25,-7],[1.95,1.25,.55,-7.2],[2.7,-1.1,-.15,-6.8],[3.5,1.05,1.75,-7.4],[4.2,0,.85,-6]].map(([t,x,y,z])=>{const m=new THREE.Mesh(rg,rm());m.material.transparent=true;ves.add(m);
const sh=new THREE.InstancedMesh(new THREE.TetrahedronGeometry(.16,1),new THREE.MeshPhysicalMaterial({color:0xe01a28,roughness:.35,clearcoat:.8,emissive:0x50000a}),70);sh.frustumCulled=false;ves.add(sh);
return{t,o:V(x,y,z),m,sh,d:[...Array(70)].map(()=>{const a=rn()*6.28,u=rn()*2-1,k=Math.sqrt(1-u*u);return[V(k*Math.cos(a),k*Math.sin(a),u),1+rn()*3.2,rn()*6,.5+rn()*1.2]}),r:[rn()*3,rn()*3,rn()*3]}});
const puff=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d'),q=g.createRadialGradient(64,64,0,64,64,64);q.addColorStop(0,'rgba(255,150,120,1)');q.addColorStop(.3,'rgba(240,40,40,.6)');q.addColorStop(1,'rgba(160,0,10,0)');g.fillStyle=q;g.fillRect(0,0,128,128);return new THREE.CanvasTexture(c)})();
HC.forEach(h=>{h.p=new THREE.Sprite(new THREE.SpriteMaterial({map:puff,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,fog:false}));ves.add(h.p)});
const dust=(()=>{const g=new THREE.BufferGeometry(),n=500,a=new Float32Array(n*3);for(let i=0;i<n;i++){a[i*3]=(rn()-.5)*9;a[i*3+1]=(rn()-.5)*9;a[i*3+2]=-rn()*40}g.setAttribute('position',new THREE.BufferAttribute(a,3));const p=new THREE.Points(g,new THREE.PointsMaterial({map:puff,size:.13,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,opacity:.7}));p.frustumCulled=false;ves.add(p);return p})();
const _m=new THREE.Matrix4(),_q=new THREE.Quaternion(),_e=new THREE.Euler(),_s=V(1,1,1),_p=V(0,0,0);
function vessel(t,o){const B0=o.b0||0; /* o: speed z position, calm */
 const z0=-o.dist;const z=t2=>t2;cam.fov=o.fov;cam.updateProjectionMatrix();
 const zc=-((o.dist)%60)-6;cam.position.set(cx(zc)+Math.sin(t*.9)*.35,cy(zc)+Math.cos(t*.7)*.3,zc);const za=zc-9;cam.up.set(Math.sin(o.roll||0),Math.cos(o.roll||0),0);cam.lookAt(cx(za),cy(za),za);
 const pulse=.75+.45*Math.exp(-((t*1.9)%1)*5);vl.position.copy(cam.position);vl.intensity=34*pulse*(o.lit||1);const zb=zc-30;vb.position.set(cx(zb),cy(zb),zb);vb.intensity=110*pulse;
 C.forEach((c,i)=>{const L=78;let rel=((c.z+t*(c.v*3)-0+o.dist*.72)%L);const zz=zc+4-L+rel;let r=c.r;const cz=zc-zz;if(o.clear&&cz<8.5&&cz>-2)r=Math.max(r,3.1);else if(cz<3)r=Math.max(r,1.7);
  const a=c.a+t*.12*c.w[0];_p.set(cx(zz)+Math.cos(a)*r,cy(zz)+Math.sin(a)*r,zz);_e.set(c.q[0]+t*c.w[0]*3,c.q[1]+t*c.w[1]*3,c.q[2]+t*c.w[2]*2);_s.setScalar(c.s*1.15);_m.compose(_p,_q.setFromEuler(_e),_s);cells.setMatrixAt(i,_m)});cells.instanceMatrix.needsUpdate=true;
 dust.position.set(cx(zc-8),cy(zc-8),zc+(t*3)%6);
 const B=o.burst;ab.visible=!!B;HC.forEach(h=>{h.m.visible=h.sh.visible=h.p.visible=!!B});if(!B)return;
 cam.updateMatrixWorld();const W=h=>h.o.clone().add(V(Math.sin(t*1.3+h.t)*.1,Math.cos(t*1.1+h.t)*.1,0)).applyMatrix4(cam.matrixWorld);let k=0;
 HC.forEach((h,hi)=>{const w=W(h),T=h.t+B0,d=t-T,inn=sm(B0-.3+hi*.1,B0+.45+hi*.14,t);const swell=1+.38*sm(T-.75,T,t)+(d>-.5&&d<0?.05*Math.sin(t*70):0),al=d<0;
  h.m.visible=al&&inn>.01;h.m.position.copy(w);h.m.scale.set(.86*inn*swell,.86*inn*swell*(1+sm(T-.75,T,t)*.7),.86*inn*swell);h.m.rotation.set(h.r[0]+t*.5,h.r[1]+t*.35,h.r[2]);h.m.material.emissive.setRGB(.05+.4*sm(T-.5,T,t),.005+.03*sm(T-.5,T,t),.008);
  h.sh.visible=d>=0&&d<1.5;if(h.sh.visible)h.d.forEach((f,i)=>{const e=1-Math.exp(-d*3.2);_p.copy(w).addScaledVector(f[0],.55+e*f[1]);_p.y-=d*d*.25;_e.set(f[2]+d*6,f[2]*2+d*5,0);_s.set(f[3],f[3]*.55,f[3]).multiplyScalar(cl(1-d/1.5));_m.compose(_p,_q.setFromEuler(_e),_s);h.sh.setMatrixAt(i,_m)});h.sh.instanceMatrix.needsUpdate=true;
  h.p.visible=d>=0&&d<1.3;h.p.position.copy(w);h.p.scale.setScalar(1.5+6*(1-Math.exp(-d*4)));h.p.material.opacity=cl(1-d/1.3)*.95;
  for(let j=0;j<22;j++,k++){const q=j/22,u=1-2*(j+.5)/22,a=j*2.39996,s=Math.sqrt(1-u*u),n=V(s*Math.cos(a),u,s*Math.sin(a)),at=sm(B0-.1+hi*.35+q*.5,Math.min(T-.25,B0+.6+hi*.5+q*.6),t);
   const surf=n.clone().multiply(V(.9,.42,.9)).multiplyScalar(swell*.98);surf.applyEuler(h.m.rotation);const nn=n.clone().applyEuler(h.m.rotation);const far=nn.clone().multiplyScalar(4.5+q*3).add(V(Math.sin(j*3+t),Math.cos(j*2+t),1.5));
   _p.copy(w).add(far.lerp(surf,at)).addScaledVector(nn,.28*at+(d>0?(1-Math.exp(-d*3))*3:0));_q.setFromUnitVectors(V(0,-1,0),nn);_s.setScalar((d>0?cl(1-d/1.1):1)*.95*sm(B0-.2,B0+.3,t));_m.compose(_p,_q,_s);ab.setMatrixAt(k,_m)}});ab.instanceMatrix.needsUpdate=true}
/* ---------- the ward ---------- */
const ward=new THREE.Scene();ward.background=new THREE.Color(0x050b1c);ward.fog=new THREE.Fog(0x050b1c,9,26);ward.environment=env;ward.environmentIntensity=.55;
const key=new THREE.SpotLight(0xcfe4ff,160,30,.6,.7,1.6);key.position.set(-4,7,7);const red=new THREE.PointLight(0xff1830,60,22,1.5);red.position.set(3.5,2,3);const rim=new THREE.PointLight(0x2f7bff,110,24,1.5);rim.position.set(-4,1,-4);ward.add(key,key.target,red,rim);
const steel=new THREE.MeshStandardMaterial({color:0xdfe6f0,metalness:1,roughness:.18});
const tx=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t};
const add=(g,m,x=0,y=0,z=0,p=ward)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);p.add(o);return o};
/* back wall with glowing panels */
for(let i=0;i<26;i++){const w=add(new THREE.PlaneGeometry(.5+rn()*1.6,.12+rn()*.5),new THREE.MeshBasicMaterial({map:puff,color:[0x3f8cff,0x6fd0ff,0xff4050,0xffc46a][i%4],transparent:true,opacity:.25+rn()*.35,blending:THREE.AdditiveBlending,depthWrite:false}),(rn()-.5)*16,(rn()-.5)*15,-8-rn()*6);w.scale.set(2.2,5,1)}
function mkBag(blood,label){const G=new THREE.Group();const bulge=(w,h,d,r)=>{const g=new RoundedBoxGeometry(w,h,d,10,r),p=g.attributes.position;const s=new THREE.PlaneGeometry(1,1);for(let i=0;i<p.count;i++){const x=p.getX(i)/(w/2),y=p.getY(i)/(h/2),k=Math.sqrt(Math.max(0,(1-x*x*.92)))*Math.pow(Math.max(0,1-Math.abs(y)**3.2*.85),.6)*(1-.16*y);p.setZ(i,p.getZ(i)*(.25+k*1.15)+Math.sin(x*5+y*3)*.012)}g.computeVertexNormals();return g};
 const seg=bulge;const shell=add(seg(2.3,3.1,.9,.3),new THREE.MeshPhysicalMaterial({color:blood?0xffb0b0:0xdff3ff,transparent:true,opacity:blood?.1:.2,roughness:.16,clearcoat:.7,envMapIntensity:.9,depthWrite:false}),0,0,0,G);shell.renderOrder=3;
 const liq=add(seg(2.14,2.72,.8,.28),blood?fres(new THREE.MeshPhysicalMaterial({color:0x8a0512,roughness:.45,clearcoat:.45,clearcoatRoughness:.25,emissive:0x260003,envMapIntensity:.35}),'.55,.02,.03',2.6):fres(new THREE.MeshPhysicalMaterial({color:0x9fdcff,transparent:true,opacity:.45,roughness:.08,clearcoat:1}),'.3,.7,1.'),0,-.14,0,G);
 add(new THREE.TorusGeometry(.17,.035,12,30),steel,0,1.72,0,G);add(new RoundedBoxGeometry(.6,.22,.1,4,.05),new THREE.MeshPhysicalMaterial({color:0xe8eef8,roughness:.3}),0,1.5,0,G);
 const lab=add(new THREE.PlaneGeometry(1.34,1.5,20,1),new THREE.MeshStandardMaterial({map:label,color:0xb9bdc6,roughness:.7,envMapIntensity:.35}),0,.1,.0,G);{const p=lab.geometry.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i)/1.15;p.setZ(i,.5*Math.sqrt(1-x*x*.8)+.055)}lab.geometry.computeVertexNormals()}
 for(const x of[-.4,0,.4])add(new THREE.CylinderGeometry(.075,.075,.34,16),new THREE.MeshPhysicalMaterial({color:blood?0xd22030:0xbfe9ff,roughness:.25,clearcoat:1}),x,-1.66,0,G);return G}
const bl=tx(536,600,(g,w,h)=>{g.fillStyle='#fdfdfb';g.fillRect(0,0,w,h);g.fillStyle='#c8102e';g.fillRect(0,0,w,92);g.fillStyle='#fff';g.font='800 46px P';g.textAlign='center';g.fillText('RED CELLS',w/2,62);g.fillStyle='#111';g.font='250px A';g.fillText('B+',w/2,350);g.font='700 32px P';g.fillText('Rh POSITIVE',w/2,405);for(let x=50;x<486;){const a=2+rn()*7;g.fillRect(x,440,a,100);x+=a+3+rn()*6}g.font='600 24px P';g.fillText('UNIT 0427 1186 20',w/2,576)});
const sl=tx(536,600,(g,w,h)=>{g.fillStyle='#f4fbff';g.fillRect(0,0,w,h);g.fillStyle='#0a5fd0';g.fillRect(0,0,w,92);g.fillStyle='#fff';g.font='800 46px P';g.textAlign='center';g.fillText('IV FLUID',w/2,62);g.fillStyle='#0a2a66';g.font='170px A';g.fillText('0.9%',w/2,290);g.font='800 52px P';g.fillText('NORMAL',w/2,380);g.fillText('SALINE',w/2,440);g.font='600 30px P';g.fillText('NaCl  500 ml',w/2,520)});
const bag=mkBag(1,bl),sal=mkBag(0,sl);ward.add(bag,sal);
/* pole */
const pole=new THREE.Group();ward.add(pole);add(new THREE.CylinderGeometry(.07,.07,16,20),steel,0,-3,-.9,pole);{const c=new THREE.CatmullRomCurve3([V(0,4.9,-.9),V(0,5.1,-.5),V(0,4.95,0),V(0,4.75,.08),V(0,4.72,-.02)]);add(new THREE.TubeGeometry(c,30,.05,10),steel,0,0,0,pole)}
/* drip chamber and tube, hang below the bag */
const drip=new THREE.Group();ward.add(drip);const glass=new THREE.MeshPhysicalMaterial({color:0xffffff,transparent:true,opacity:.22,roughness:.05,clearcoat:1,envMapIntensity:3,depthWrite:false});
const ch=add(new THREE.CylinderGeometry(.27,.24,1.15,30),glass,0,0,0,drip);ch.renderOrder=4;add(new THREE.CylinderGeometry(.29,.29,.1,30),new THREE.MeshPhysicalMaterial({color:0xffffff,roughness:.3}),0,.6,0,drip);add(new THREE.CylinderGeometry(.1,.1,.4,16),new THREE.MeshPhysicalMaterial({color:0xffffff,roughness:.3}),0,.8,0,drip);
const pool=add(new THREE.CylinderGeometry(.235,.22,.42,30),new THREE.MeshPhysicalMaterial({color:0xa00814,roughness:.15,clearcoat:1,emissive:0x300004}),0,-.34,0,drip);
const drop=add(new THREE.SphereGeometry(.062,20,16),new THREE.MeshPhysicalMaterial({color:0xd01020,roughness:.1,clearcoat:1,emissive:0x50000a}),0,0,0,drip);
const tc=new THREE.CatmullRomCurve3([V(0,-.58,0),V(0,-1.5,0),V(.02,-2.6,.05),V(.25,-3.8,.3),V(1,-5,.8),V(2.4,-6,1.2)]);const tube=add(new THREE.TubeGeometry(tc,80,.062,14),new THREE.MeshPhysicalMaterial({color:0xb20c1a,roughness:.15,clearcoat:1,emissive:0x35000a}),0,0,0,drip);
const clampG=new THREE.Group();drip.add(clampG);clampG.position.set(0,-1.75,0);add(new RoundedBoxGeometry(.42,.78,.34,5,.08),new THREE.MeshPhysicalMaterial({color:0xf2f6ff,roughness:.28,clearcoat:.8}),0,0,0,clampG);const wheel=add(new THREE.CylinderGeometry(.19,.19,.2,28),new THREE.MeshPhysicalMaterial({color:0x1f7bff,roughness:.3,clearcoat:1}),0,.18,.2,clampG);wheel.rotation.z=Math.PI/2;
/* monitor */
const mon=new THREE.Group();ward.add(mon);add(new RoundedBoxGeometry(3.9,3.0,.45,6,.16),new THREE.MeshPhysicalMaterial({color:0x182238,roughness:.38,clearcoat:.6}),0,0,0,mon);
const mc=document.createElement('canvas');mc.width=1120;mc.height=840;const mg=mc.getContext('2d'),mt=new THREE.CanvasTexture(mc);mt.colorSpace=THREE.SRGBColorSpace;mt.anisotropy=8;add(new THREE.PlaneGeometry(3.6,2.7),new THREE.MeshBasicMaterial({map:mt,toneMapped:false}),0,0,.235,mon);
const ecg=p=>{p=((p%1)+1)%1;const g=(m,s,a)=>a*Math.exp(-((p-m)**2)/(2*s*s));return g(.18,.025,.14)+g(.285,.009,-.14)+g(.31,.011,1)+g(.338,.010,-.28)+g(.55,.045,.26)};
function screen(t,bad,fix){const g=mg,hr=Math.round(lerp(lerp(82,134,bad),96,fix)),sy=Math.round(lerp(lerp(118,80,bad),108,fix)),di=Math.round(lerp(lerp(76,48,bad),70,fix)),tp=lerp(lerp(36.9,39.2,bad),37.8,fix);const al=bad>.5&&fix<.5,bk=al&&(t*2.4%1)<.5;
 g.fillStyle=bk?'#3a0008':'#020711';g.fillRect(0,0,1120,840);g.strokeStyle='rgba(80,140,255,.10)';g.lineWidth=2;for(let x=0;x<1120;x+=56){g.beginPath();g.moveTo(x,0);g.lineTo(x,420);g.stroke()}for(let y=0;y<420;y+=56){g.beginPath();g.moveTo(0,y);g.lineTo(1120,y);g.stroke()}
 const wv=(y0,a,col,f,wd)=>{g.shadowColor=col;g.shadowBlur=22;g.strokeStyle=col;g.lineWidth=wd;g.beginPath();const sw=(t*.42)%1*1120;let on=0;for(let x=0;x<=1120;x+=3){const gap=(x-sw+1120)%1120;if(gap<70){on=0;continue}const tt=x<sw?t-(sw-x)/470:t-(sw+1120-x)/470;const y=y0-f(tt)*a;on?g.lineTo(x,y):g.moveTo(x,y);on=1}g.stroke();g.shadowBlur=0};
 const b=lerp(1.35,2.25,bad)-fix*.55;wv(205,165,'#39ff88',x=>ecg(x*b),7);wv(385,90,'#35d6ff',x=>{const p=((x*b)%1+1)%1;return (Math.sin(Math.PI*Math.min(1,p*1.5))**1.3*.8+.16*Math.sin(Math.PI*cl((p-.5)*2.4)))*(1-.55*bad+.35*fix)},6);
 const bx=(x,y,w,h,l,v,c,hot)=>{g.fillStyle=hot?(bk?'#ff1f38':'#8d0618'):'rgba(20,40,80,.55)';g.beginPath();g.roundRect(x,y,w,h,22);g.fill();g.fillStyle=hot?'#fff':c;g.textAlign='left';g.font='800 38px P';g.fillText(l,x+26,y+52);g.font='150px A';g.textAlign='center';g.fillText(v,x+w/2,y+h-28)};
 bx(20,440,330,380,'HR',''+hr,'#39ff88',al);bx(370,440,440,380,'BP',sy+'/'+di,'#ffd24a',al);bx(830,440,270,380,'TEMP °C',tp.toFixed(1),'#ff9d5c',al);mt.needsUpdate=true}
/* patient's forearm with band and cannula */
const armS=new THREE.Scene();armS.background=new THREE.Color(0x0a1428);armS.environment=env;armS.environmentIntensity=.1;
const ak=new THREE.SpotLight(0xfff1e0,30,30,.34,.9,1.5);ak.position.set(-5.5,3.5,4.2);ak.target.position.set(-.4,.3,0);const ar=new THREE.PointLight(0xff2038,20,18,1.5);ar.position.set(4,-2,3);const ac=new THREE.PointLight(0x3f8cff,16,18,1.5);ac.position.set(4,4,.6);armS.add(ak,ak.target,ar,ac);
{const g=new THREE.PlaneGeometry(22,22,220,220),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i);const near=Math.exp(-(x*x)/2.2);p.setZ(i,Math.sin(x*1.7+Math.sin(y*.8)*1.6)*.13+Math.sin(x*.9-y*1.5+Math.sin(x*1.9))*.11+Math.sin(y*3.1+x*2.3)*.035-near*.28)}g.computeVertexNormals();const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({color:0x3f6ea8,roughness:.95,envMapIntensity:.4}));m.position.z=-.72;armS.add(m)}
const arm=new THREE.Group();armS.add(arm);
const rad=y=>{const a=.6+.36*sm(.9,-4.6,y);return a+.12*sm(2.1,3.6,y)};const EX=1.16,EZ=.8;
{const H=150,S=90,pos=[],ix=[];for(let i=0;i<=H;i++){const y=-6.5+12*i/H;for(let j=0;j<=S;j++){const a=j/S*Math.PI*2,R0=rad(y);let x=Math.sin(a)*R0*EX,z=Math.cos(a)*R0*EZ*(1-.18*sm(1.8,3.6,y));const ten=Math.exp(-((x-.12)**2)/.004)*.022*sm(-2,1.5,y)+Math.exp(-((x+.16)**2)/.005)*.02*sm(-2,1.5,y);const vein=Math.exp(-((x-.28-.16*Math.sin(y*1.1))**2)/.0022)*.03+Math.exp(-((x+.34+.1*Math.sin(y*1.5+1))**2)/.002)*.022;if(z>0)z+=ten+vein;x*=1+.004*Math.sin(y*23+a*7);pos.push(x,y,z)}}
for(let i=0;i<H;i++)for(let j=0;j<S;j++){const a=i*(S+1)+j;ix.push(a,a+1,a+S+1,a+1,a+S+2,a+S+1)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setIndex(ix);g.computeVertexNormals();
const sk=tx(512,512,(c,w,h)=>{c.fillStyle='#808080';c.fillRect(0,0,w,h);for(let i=0;i<9000;i++){c.fillStyle=rn()>.5?'rgba(255,255,255,.10)':'rgba(0,0,0,.12)';c.fillRect(rn()*w,rn()*h,1+rn()*2.4,1+rn()*2.4)}});sk.wrapS=sk.wrapT=THREE.RepeatWrapping;sk.repeat.set(4,16);const uv=[];for(let i=0;i<=H;i++)for(let j=0;j<=S;j++)uv.push(j/S,i/H);g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));
arm.add(new THREE.Mesh(g,fres(new THREE.MeshPhysicalMaterial({color:0x76503c,roughness:.62,clearcoat:.12,clearcoatRoughness:.6,bumpMap:sk,bumpScale:1.6,emissive:0x120402,envMapIntensity:.7,side:THREE.DoubleSide}),'.16,.045,.025',2.6)))}
const wrapG=(y0,y1,a0,a1,off,n=70)=>{const p=[],u=[],ix=[];for(let i=0;i<=10;i++){const y=lerp(y0,y1,i/10);for(let j=0;j<=n;j++){const a=lerp(a0,a1,j/n),q=rad(y)+off;p.push(Math.sin(a)*q*EX,y,Math.cos(a)*(q*EZ+off*.25));u.push(j/n,i/10)}}for(let i=0;i<10;i++)for(let j=0;j<n;j++){const a=i*(n+1)+j;ix.push(a,a+1,a+n+1,a+1,a+n+2,a+n+1)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(u,2));g.setIndex(ix);g.computeVertexNormals();return g};
const bt=tx(1500,620,(g,w,h)=>{g.fillStyle='#fbfdff';g.fillRect(0,0,w,h);g.fillStyle='#c8102e';g.fillRect(0,0,w,70);g.fillRect(0,h-34,w,34);g.fillStyle='#0c1530';g.textAlign='center';g.font='700 62px P';g.fillText('PATIENT BLOOD GROUP',w/2,152);g.font='330px A';g.fillText('O+',w/2,510);g.font='700 40px P';g.fillText('WARD 4',w/2-460,300);g.fillText('BED 12',w/2-460,362);for(let x=w/2+310;x<w/2+600;){const a=3+rn()*8;g.fillRect(x,250,a,150);x+=a+4+rn()*7}});
arm.add(new THREE.Mesh(wrapG(.55,1.75,-1.5,1.5,.05),new THREE.MeshPhysicalMaterial({map:bt,color:0xc4c8d0,roughness:.42,clearcoat:.5,side:THREE.DoubleSide,envMapIntensity:.5})));arm.add(new THREE.Mesh(wrapG(.72,1.58,1.45,4.9,.045),new THREE.MeshPhysicalMaterial({color:0xeef3fb,roughness:.4,side:THREE.DoubleSide})));
arm.add(new THREE.Mesh(wrapG(-2.15,-.95,-.55,.55,.018,40),new THREE.MeshPhysicalMaterial({color:0xffffff,transparent:true,opacity:.28,roughness:.3,clearcoat:.9,side:THREE.DoubleSide})));
{const z=rad(-1.5)*EZ+.1;const a=new THREE.Mesh(new THREE.CapsuleGeometry(.075,.5,8,20),new THREE.MeshPhysicalMaterial({color:0xff6fa0,roughness:.25,clearcoat:1}));a.position.set(0,-1.62,z);arm.add(a);const w=new THREE.Mesh(new RoundedBoxGeometry(.62,.24,.05,4,.024),a.material);w.position.set(0,-1.5,z+.01);arm.add(w);const c=new THREE.Mesh(new THREE.CylinderGeometry(.1,.1,.3,24),new THREE.MeshPhysicalMaterial({color:0xf3f7ff,roughness:.2,clearcoat:1}));c.position.set(0,-2.02,z+.03);arm.add(c);
const k=new THREE.CatmullRomCurve3([V(0,-2.1,z+.03),V(.05,-2.7,z+.16),V(.5,-3.5,z+.3),V(1.5,-4.1,z+.2),V(2.6,-5.6,.3)]);arm.add(new THREE.Mesh(new THREE.TubeGeometry(k,60,.058,14),new THREE.MeshPhysicalMaterial({color:0xb20c1a,roughness:.14,clearcoat:1,emissive:0x38000a})))}
function armAt(t,o){const s=o.sh||0;arm.rotation.set(0,(o.ry||0)+Math.sin(t*61)*.012*s,.62+Math.sin(t*74)*.012*s);arm.position.set(Math.sin(t*83)*.035*s,Math.cos(t*69)*.03*s,0);ar.intensity=(o.alarm||0)*(3+13*(.5+.5*Math.sin(t*15)));cam.up.set(0,1,0);cam.fov=o.fov;cam.updateProjectionMatrix();cam.position.set(...o.c);cam.lookAt(...o.l)}
function wardAt(t,o){key.intensity=o.calm?70:46;key.color.set(o.calm?0xe4f4ff:0xcfe4ff);const pu=.5+.5*Math.sin(t*15);red.intensity=o.calm?0:(o.alarm||0)*(8+34*pu);red.color.set(0xff1830);rim.color.set(o.calm?0x22e0b0:0x2f7bff);rim.intensity=o.calm?90:80;
 bag.visible=!o.saline;sal.visible=!!o.saline;const sw=Math.sin(t*1.7)*.035+(o.shake||0)*Math.sin(t*31)*.03;bag.position.set(o.both?-1.25:0,3,0);bag.rotation.set(0,.1*Math.sin(t*.8),sw);sal.position.set(0,3,0);sal.rotation.set(0,.1*Math.sin(t*.8+1),sw);
 drip.position.set(0,.45,0);drip.visible=!o.nodrip;const closed=o.close||0;wheel.position.y=lerp(.2,-.2,closed);wheel.rotation.x=closed*9;tube.material.color.set(o.saline?0xbfeaff:0xb20c1a);tube.material.emissive.set(o.saline?0x1a4a66:0x35000a);pool.material.color.set(o.saline?0xbfeaff:0xa00814);pool.material.emissive.set(o.saline?0x1a4a66:0x300004);drop.material.color.set(o.saline?0xd8f4ff:0xd01020);drop.material.emissive.set(o.saline?0x2a6a88:0x50000a);
 const ph=(t*(o.saline?1.6:2.6))%1;drop.visible=closed<.5;drop.position.y=.5-.68*ph*ph;drop.scale.set(1-.15*ph,1+.45*ph,1-.15*ph);
 mon.visible=!!o.mon;if(o.mon){mon.position.set(...o.mon);mon.rotation.set(o.mr?.[0]||0,o.mr?.[1]||0,0);screen(t,o.bad||0,o.fix||0)}
 cam.up.set(Math.sin(o.roll||0),Math.cos(o.roll||0),0);cam.fov=o.fov||42;cam.updateProjectionMatrix();const s=o.shake||0;cam.position.set(o.c[0]+Math.sin(t*23)*.03*s+Math.sin(t*.9)*.05,o.c[1]+Math.cos(t*27)*.03*s+Math.cos(t*.7)*.05,o.c[2]);cam.lookAt(...o.l)}
/* modelled meshes: gloved hand, patient */
const b64=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0)).buffer,GM=n=>{const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(b64(MS[n].p)),3));g.setIndex(new THREE.BufferAttribute(new Uint32Array(b64(MS[n].i)),1));g.computeVertexNormals();return g};
const handG=new THREE.Group();ward.add(handG);{const a=new THREE.Mesh(GM('hand'),fres(new THREE.MeshPhysicalMaterial({color:0x1746a8,roughness:.46,clearcoat:.3,clearcoatRoughness:.4,envMapIntensity:.55}),'.02,.07,.2',2.8));const c=new THREE.Mesh(GM('sleeve'),new THREE.MeshStandardMaterial({color:0x0f7a68,roughness:.85,side:THREE.DoubleSide}));handG.add(a,c)}handG.visible=false;
/* the whole room with the patient in bed */
const room=new THREE.Scene();room.background=new THREE.Color(0x07101f);room.fog=new THREE.Fog(0x07101f,9,24);room.environment=env;room.environmentIntensity=.2;
const rk=new THREE.SpotLight(0xe8f2ff,70,26,.62,.85,1.5);rk.position.set(-2.8,6.5,3.2);rk.target.position.set(0,1,-1);const rr=new THREE.PointLight(0xff1830,0,16,1.5);rr.position.set(2.8,3.4,1.2);const rb=new THREE.PointLight(0x2f7bff,44,18,1.5);rb.position.set(-3.6,2.6,-2.6);const rw=new THREE.PointLight(0xffb46a,16,12,1.6);rw.position.set(3,4.4,-3.4);room.add(rk,rk.target,rr,rb,rw);
const ra=(g,m,x=0,y=0,z=0)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);room.add(o);return o},PM=(c,o={})=>new THREE.MeshPhysicalMaterial({color:c,...o});
const pat=new THREE.Group();room.add(pat);const skM=fres(PM(0x7e5540,{roughness:.55,clearcoat:.15,clearcoatRoughness:.5,emissive:0x100402}),'.15,.05,.03',2.6);
pat.add(new THREE.Mesh(GM('skin'),skM),new THREE.Mesh(GM('hair'),PM(0x0c0908,{roughness:.5})),new THREE.Mesh(GM('gown'),PM(0x5d93c4,{roughness:.9})));const mk=new THREE.Mesh(GM('mask'),PM(0xa8ffe4,{transparent:true,opacity:.42,roughness:.1,clearcoat:1,depthWrite:false,side:THREE.DoubleSide,envMapIntensity:3}));pat.add(mk);
ra(GM('blanket'),new THREE.MeshStandardMaterial({color:0x8fa6c8,roughness:.92,side:THREE.DoubleSide}));
ra(new RoundedBoxGeometry(2.9,.5,4.4,5,.14),PM(0xa9b8d0,{roughness:.85}),0,-.22,1.4);{const k=ra(new RoundedBoxGeometry(2.8,.36,2.9,5,.14),PM(0xa9b8d0,{roughness:.85}),0,.62,-1.62);k.rotation.x=.72;const p=ra(new THREE.SphereGeometry(1,48,32),PM(0xc2cee2,{roughness:.9}),0,1.62,-2.28);p.scale.set(.98,.56,.3);p.rotation.x=-.45}
for(const x of[-1.62,1.62]){for(const y of[.35,.62])ra(new THREE.CapsuleGeometry(.035,2.3,6,12),steel,x,y,.5).rotation.x=Math.PI/2;for(const z of[-.6,.5,1.6])ra(new THREE.CylinderGeometry(.03,.03,.75,10),steel,x,.3,z)}
ra(new RoundedBoxGeometry(3.1,1.5,.14,5,.06),PM(0x2b5b9c,{roughness:.4,clearcoat:.5}),0,1.5,-3);
{const g=new THREE.PlaneGeometry(16,9,320,4),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i);p.setZ(i,Math.sin(x*6.2+Math.sin(x*1.3)*1.6)*.17+Math.sin(x*13)*.04)}g.computeVertexNormals();ra(g,new THREE.MeshStandardMaterial({color:0x1b6f8a,roughness:.95,side:THREE.DoubleSide}),0,3.2,-3.9)}
ra(new THREE.PlaneGeometry(40,40),PM(0x12233a,{roughness:.22,clearcoat:.8,envMapIntensity:.7}),0,-2,0).rotation.x=-Math.PI/2;
for(const x of[-2.4,2.4]){const l=ra(new THREE.PlaneGeometry(1.5,.5),new THREE.MeshBasicMaterial({color:0xdcefff,fog:false}),x,6.6,-3.7);const h=ra(new THREE.PlaneGeometry(5,3),new THREE.MeshBasicMaterial({map:puff,color:0x4f9dff,transparent:true,opacity:.35,blending:THREE.AdditiveBlending,depthWrite:false}),x,6.4,-3.6)}
/* stand with the bag, and the monitor on an arm */
ra(new THREE.CylinderGeometry(.04,.04,8,16),steel,1.95,2,-1.5);ra(new THREE.CapsuleGeometry(.03,.8,6,10),steel,1.95,5.72,-1.5).rotation.z=Math.PI/2;
const rbag=new THREE.Group(),rsal=new THREE.Group();rbag.add(bag.clone());rsal.add(sal.clone());for(const o of[rbag,rsal]){o.children[0].position.set(0,0,0);o.scale.setScalar(.52);o.position.set(1.62,4.72,-1.45);room.add(o)}
const rt=new THREE.CatmullRomCurve3([V(1.62,3.85,-1.45),V(1.62,3.2,-1.42),V(1.72,2.1,-1.1),V(1.5,1.15,-.6),V(1.05,1.02,-.2),V(.84,.84,.05)]);const rtube=ra(new THREE.TubeGeometry(rt,70,.03,10),PM(0xb20c1a,{roughness:.15,clearcoat:1,emissive:0x35000a}));const rch=ra(new THREE.CylinderGeometry(.1,.09,.42,20),PM(0xffffff,{transparent:true,opacity:.35,roughness:.05,clearcoat:1}),1.62,3.62,-1.45);
const rmon=new THREE.Group();room.add(rmon);{const a=new THREE.Mesh(new RoundedBoxGeometry(3.9,3,.45,6,.16),PM(0x182238,{roughness:.38,clearcoat:.6}));const p=new THREE.Mesh(new THREE.PlaneGeometry(3.6,2.7),new THREE.MeshBasicMaterial({map:mt,toneMapped:false}));p.position.z=.235;rmon.add(a,p)}rmon.scale.setScalar(.56);rmon.position.set(-1.28,3.62,-2);rmon.rotation.y=.2;ra(new THREE.CylinderGeometry(.05,.05,6,14),steel,-1.75,1,-2.2);
{const c=new THREE.CatmullRomCurve3([V(.12,1.76,-1.29),V(.22,1.6,-.93),V(.55,1.47,-.82),V(1.05,1.25,-1.2),V(1.75,.8,-2.4)]);ra(new THREE.TubeGeometry(c,50,.022,8),PM(0x9fe8d8,{transparent:true,opacity:.7,roughness:.2,clearcoat:1}))}
function roomAt(t,o){const pu=.5+.5*Math.sin(t*15),s=o.sh||0;screen(t,o.bad||0,o.fix||0);rr.intensity=(o.alarm||0)*(6+46*pu);rk.intensity=o.calm?28:lerp(26,15,o.alarm||0);rk.color.set(o.calm?0xeafff6:0xe8f2ff);rb.color.set(o.calm?0x20d0a8:0x2f7bff);
 pat.position.set(Math.sin(t*83)*.014*s,Math.sin(t*2.1)*.008+Math.cos(t*69)*.012*s,0);pat.rotation.z=Math.sin(t*71)*.006*s;rbag.visible=!o.saline;rsal.visible=!!o.saline;rbag.rotation.z=rsal.rotation.z=Math.sin(t*1.7)*.04;rtube.material.color.set(o.saline?0xbfeaff:0xb20c1a);rtube.material.emissive.set(o.saline?0x1a4a66:0x35000a);
 const k=o.shake||0;cam.up.set(Math.sin(o.roll||0),Math.cos(o.roll||0),0);cam.fov=o.fov;cam.updateProjectionMatrix();cam.position.set(o.c[0]+Math.sin(t*23)*.03*k+Math.sin(t*.9)*.03,o.c[1]+Math.cos(t*27)*.03*k,o.c[2]);cam.lookAt(...o.l)}
const mix=(a,b,u)=>a.map((x,i)=>lerp(x,b[i],u));
window.draw3d=(t,T)=>{let s=ward;handG.visible=false;const ez=u=>{u=cl(u);return u*u*(3-2*u)};
 if(t<T.h1){const u=t/T.h1;wardAt(t,{alarm:1,shake:.5+u,fov:lerp(46,34,u**4),c:mix([2.6,1.4,8.2],[0,2.4,5.6],ez(u)),l:mix([0,2.15,0],[0,2.35,0],ez(u)),roll:.22*(1-u)})}
 else if(t<T.s1){s=ves;vessel(t,{dist:8+(t-T.h1)*34,fov:lerp(112,78,cl((t-T.h1)/.9)),roll:(t-T.h1)*.9})}
 else if(t<T.sh){const u=(t-T.s1)/(T.sh-T.s1);s=room;roomAt(t,{bad:.25*u,alarm:.25,sh:.3,fov:44,c:mix([1.7,4.6,8.6],[.9,3.9,7.2],ez(u)),l:mix([0,2.1,-1],[0,2.05,-1],ez(u))})}
 else if(t<T.s2){const u=(t-T.sh)/(T.s2-T.sh);s=room;roomAt(t,{bad:.5,alarm:1,sh:1.6,shake:.5,fov:36,c:mix([1.7,3,4],[.95,2.9,3],ez(u)),l:mix([.1,1.3,-1.3],[.06,1.5,-1.6],ez(u)),roll:.05})}
 else if(t<T.q){const u=(t-T.s2)/(T.q-T.s2);wardAt(t,{bad:lerp(.45,1,cl(u*1.5)),alarm:1,shake:.35+u*.5,mon:[0,.35,1],mr:[0,.2-.32*u],c:mix([1.5,-.1,9.9],[-.4,.4,9],ez(u)),l:[0,.35,.8],fov:46,roll:.08*Math.sin(u*3)})}
 else if(t<T.cd){const u=(t-T.q)/(T.cd-T.q);s=room;roomAt(t,{bad:1,alarm:.9,sh:.8,fov:46,c:mix([-1.6,3.4,7],[1.3,4,7.4],ez(u)),l:[0,1.9,-1]})}
 else if(t<T.st){const e=Math.min(t,T.ans),u=(e-T.cd)/(T.ans-T.cd);s=ves;vessel(t,{dist:12+(e-T.cd)*(13+u*9)+Math.max(0,t-T.ans)*4,fov:lerp(74,96,u*u)-12*sm(T.ans,T.ans+.3,t),roll:u*1.2})}
 else if(t<T.w1){const d=t-T.st,u=d/(T.w1-T.st),g=sm(-.1,.3,d),cz=sm(.38,.72,d);wardAt(t,{calm:d>.72,alarm:d<.72?.8:0,close:cz,c:mix([.9,-.7,4.6],[.5,-1.05,4.0],ez(u)),l:mix([.25,-.85,0],[.3,-1.0,0],ez(u)),fov:44,shake:Math.max(0,1-Math.abs(d-.72)*4)*1.5});handG.visible=true;handG.position.set(lerp(2.6,0,g)+.02*Math.sin(t*3),-1.3+lerp(-.9,0,g)-.06*cz,lerp(.5,0,g));handG.rotation.z=lerp(-.35,-.03,g)-.05*cz}
 else if(t<T.bg){const u=(t-T.w1)/(T.bg-T.w1);s=armS;armAt(t,{sh:.25,alarm:.15,fov:38,ry:.3-.35*u,c:mix([-1.6,-.4,8],[-.5,.4,6],ez(u)),l:mix([-.5,.7,0],[-.62,.8,0],ez(u))})}
 else if(t<T.v){const u=(t-T.bg)/(T.v-T.bg);wardAt(t,{alarm:.5,fov:34,c:mix([2,2.6,6.6],[.3,3,5.2],ez(u)),l:[0,2.75,0],roll:-.08*(1-u)})}
 else if(t<T.n1){s=ves;vessel(t,{dist:20+(t-T.v)*1.6,fov:66,burst:1,b0:T.v,clear:1,roll:Math.sin(t*.5)*.06})}
 else if(t<T.rem){const u=(t-T.n1)/(T.rem-T.n1);s=room;roomAt(t,{calm:1,saline:1,bad:1,fix:sm(.05,.7,u),fov:44,c:mix([-1.5,4,8.2],[1.2,3.7,7.6],ez(u)),l:[0,1.15,-1]})}
 else {s=ves;vessel(t,{dist:5+(t-T.rem)*5,fov:74,roll:t*.05})}
 R.toneMappingExposure=s===ves?1.0:1.05;R.render(s,cam)};
window.ready3d=1;
