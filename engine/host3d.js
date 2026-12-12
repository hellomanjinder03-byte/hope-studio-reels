// 3D mascot host for engine 3 (three.js, rendered in the page). Original Hope Studio robot in a hoodie.
(function(){
const T=THREE;let R,SC,CAM,ROOT,BODY,HEAD,EYES,EYESH,MOUTH,SMILE,ANT,ARM={};
const LIME=0xD6FF3B,COB=0x2436FF,COB2=0x1A2AD8,NAVY=0x0B1240,SHELL=0xEEF1FF,LIL=0xC9D0FF;
const std=(c,o={})=>new T.MeshStandardMaterial(Object.assign({color:c,roughness:.5,metalness:0},o));
const phy=(c,o={})=>new T.MeshPhysicalMaterial(Object.assign({color:c,roughness:.35,clearcoat:.6,clearcoatRoughness:.25},o));
const glow=c=>new T.MeshBasicMaterial({color:c,toneMapped:false});
function mesh(g,m,p=[0,0,0],r=[0,0,0],s){const x=new T.Mesh(g,m);x.position.set(...p);x.rotation.set(...r);if(s)x.scale.set(...s);x.castShadow=true;x.receiveShadow=true;return x}
function arm(side){const sh=new T.Group();sh.position.set(1.08*side,.62,0);
 const cloth=phy(COB,{roughness:.8,clearcoat:0,sheen:1,sheenColor:new T.Color(0x8FA0FF),sheenRoughness:.5});
 sh.add(mesh(new T.CapsuleGeometry(.22,.62,8,16),cloth,[0,-.45,0]));
 const el=new T.Group();el.position.set(0,-.92,0);sh.add(el);
 el.add(mesh(new T.CapsuleGeometry(.2,.52,8,16),cloth,[0,-.36,0]));
 el.add(mesh(new T.TorusGeometry(.2,.06,10,24),std(LIME,{roughness:.4}),[0,-.72,0],[Math.PI/2,0,0]));
 const hd=new T.Group();hd.position.set(0,-.98,0);el.add(hd);
 const skin=phy(SHELL,{roughness:.3});
 hd.add(mesh(new T.SphereGeometry(.27,24,18),skin,[0,0,0],[0,0,0],[1,1,.85]));
 hd.add(mesh(new T.SphereGeometry(.11,16,12),skin,[.2*side*-1,.08,.12]));
 const fin=mesh(new T.CapsuleGeometry(.075,.26,6,12),skin,[0,-.32,0]);fin.visible=false;hd.add(fin);
 ROOT.add(sh);return {sh,el,fin,side}}
function init(el){const W=760,H=780;
 R=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});R.setPixelRatio(1.5);R.setSize(W,H);
 R.outputColorSpace=T.SRGBColorSpace;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.05;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;
 el.innerHTML='';el.appendChild(R.domElement);
 SC=new T.Scene();CAM=new T.PerspectiveCamera(30,W/H,.1,100);CAM.position.set(0,1.05,9.2);CAM.lookAt(0,.95,0);
 SC.add(new T.HemisphereLight(0xDDE3FF,0x1A2AD8,1.1));
 const key=new T.DirectionalLight(0xFFFFFF,2.4);key.position.set(3,5,6);key.castShadow=true;key.shadow.mapSize.set(1024,1024);
 Object.assign(key.shadow.camera,{left:-3,right:3,top:4,bottom:-3});key.shadow.bias=-.0006;key.shadow.radius=4;SC.add(key);
 const rimL=new T.DirectionalLight(0xD6FF3B,1.6);rimL.position.set(-5,3,-4);SC.add(rimL);
 const rimR=new T.DirectionalLight(0x6B7BFF,2.2);rimR.position.set(5,2,-4);SC.add(rimR);
 const fill=new T.DirectionalLight(0x9FB0FF,.5);fill.position.set(-4,0,5);SC.add(fill);
 ROOT=new T.Group();SC.add(ROOT);BODY=new T.Group();ROOT.add(BODY);
 // hoodie torso
 const prof=[[0,-1.9],[1.22,-1.9],[1.3,-.9],[1.26,-.1],[1.12,.45],[.82,.82],[.42,.98],[0,1.0]].map(([x,y])=>new T.Vector2(x,y));
 const cloth=phy(COB,{roughness:.82,clearcoat:0,sheen:1,sheenColor:new T.Color(0x8FA0FF),sheenRoughness:.5});
 BODY.add(mesh(new T.LatheGeometry(prof,48),cloth,[0,0,0],[0,0,0],[1,1,.78]));
 BODY.add(mesh(new T.TorusGeometry(.5,.17,16,40),phy(COB2,{roughness:.8,clearcoat:0}),[0,.93,0],[Math.PI/2,0,0],[1,1.15,1]));
 const str=std(LIME,{roughness:.4});
 [-1,1].forEach(s=>{BODY.add(mesh(new T.CylinderGeometry(.035,.035,.62,10),str,[.2*s,.5,.86],[.12,0,.05*s]));BODY.add(mesh(new T.SphereGeometry(.07,12,10),str,[.21*s,.18,.9]))});
 const badge=mesh(new T.CylinderGeometry(.36,.36,.07,40),phy(LIME,{roughness:.3}),[0,-.35,.98],[Math.PI/2-.12,0,0]);BODY.add(badge);
 const sp=new T.Shape();sp.moveTo(-.2,.02);sp.lineTo(.2,.17);sp.lineTo(.07,-.2);sp.lineTo(.0,-.05);sp.closePath();
 BODY.add(mesh(new T.ShapeGeometry(sp),glow(NAVY),[0,-.33,1.025],[-.12,0,0]));
 // head
 HEAD=new T.Group();HEAD.position.set(0,2.02,0);BODY.add(HEAD);
 HEAD.add(mesh(new T.CylinderGeometry(.27,.3,.4,24),phy(LIL,{metalness:.2}),[0,-.86,0]));
 HEAD.add(mesh(new RoundedBoxGeometry(1.95,1.5,1.3,6,.42),phy(SHELL,{roughness:.28,clearcoat:.8}),[0,0,0]));
 HEAD.add(mesh(new RoundedBoxGeometry(1.6,1.14,.24,5,.24),phy(NAVY,{roughness:.1,clearcoat:1,clearcoatRoughness:.05}),[0,.02,.57]));
 const gl=mesh(new T.PlaneGeometry(.55,.07),new T.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.16}),[-.38,.47,.70],[0,0,.08]);HEAD.add(gl);
 [-1,1].forEach(s=>{HEAD.add(mesh(new T.CylinderGeometry(.22,.22,.2,28),phy(LIL),[1.02*s,0,0],[0,0,Math.PI/2]));HEAD.add(mesh(new T.TorusGeometry(.17,.035,8,24),glow(LIME),[1.13*s,0,0],[0,Math.PI/2,0]));
});
 HEAD.add(mesh(new T.CylinderGeometry(.04,.05,.42,12),phy(LIL,{metalness:.3}),[0,.93,0]));
 ANT=mesh(new T.SphereGeometry(.13,20,16),glow(LIME),[0,1.18,0]);HEAD.add(ANT);
 const antHalo=mesh(new T.SphereGeometry(.2,20,16),new T.MeshBasicMaterial({color:LIME,transparent:true,opacity:.18,toneMapped:false}),[0,0,0]);ANT.add(antHalo);
 EYES=new T.Group();HEAD.add(EYES);
 [-1,1].forEach(s=>{const e=mesh(new RoundedBoxGeometry(.24,.34,.05,4,.11),glow(LIME),[.33*s,.1,.7]);EYES.add(e)});
 EYESH=new T.Group();HEAD.add(EYESH);[-1,1].forEach(s=>EYESH.add(mesh(new T.TorusGeometry(.14,.045,8,24,Math.PI),glow(LIME),[.33*s,.04,.7])));
 MOUTH=mesh(new RoundedBoxGeometry(.42,.1,.05,4,.045),glow(LIME),[0,-.27,.7]);HEAD.add(MOUTH);
 SMILE=mesh(new T.TorusGeometry(.17,.045,8,24,Math.PI),glow(LIME),[0,-.18,.7],[0,0,Math.PI]);HEAD.add(SMILE);
 ARM.R=arm(1);ARM.L=arm(-1);ARM.L.sh.position.x=-1.08;
 BODY.position.y=-.15}
function draw(s){// s: {aR:[a1,a2], aL:[a1,a2], amp, blink, face, point, bob, g, pose}
 const d=Math.PI/180;
 [['R',s.aR],['L',s.aL]].forEach(([k,a])=>{const A=ARM[k];A.sh.rotation.z=-a[0]*d;A.el.rotation.z=-a[1]*d;
  const up=Math.max(0,-Math.cos(a[0]*d));A.sh.rotation.x=-.35*up;A.fin.visible=k==='R'&&s.point>0.5});
 ROOT.position.y=s.bob;ROOT.rotation.y=.16*Math.sin(s.g*.55)+(s.pose==='present'?-.12:0);
 HEAD.rotation.z=.05*Math.sin(s.g*1.7)+s.amp*.04;HEAD.rotation.y=.13*Math.sin(s.g*.9+.6);HEAD.rotation.x=-.04-s.amp*.07;
 ANT.position.y=1.18+.04*Math.sin(s.g*6);
 const happy=s.face==='happy',wow=s.face==='wow';EYES.visible=!happy;EYESH.visible=happy;
 EYES.children.forEach(e=>{e.scale.set(wow?1.25:1,(wow?1.25:1)*s.blink,1)});
 const talk=s.amp>.06;MOUTH.visible=talk;SMILE.visible=!talk;MOUTH.scale.set(1-.2*s.amp,1+3.2*s.amp,1);
 R.render(SC,CAM)}
window.Host3D={init,draw};
})();
