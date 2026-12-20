/* DXB 3D world: a lit 3D Dubai for the Dubai explainer page (owner 20 Dec 2026: "real 3D city", buildings must not look
flat, cards and maps must look premium). Units are metres, Burj Khalifa at the origin, y up, sea to the north (-z).
Every frame is a pure function of (t, shot): the episode file sets window.SHOT = (t) => ({...}).
Exposes window.DXB.frame(t) -> {j: jpeg base64, a: {anchor: [x, y, depth]}}. */
(function () {
const T = THREE, W = 1080, H = 1920;
let SC = +(new URLSearchParams(location.search).get('scale') || 1);
const cv = document.createElement('canvas'); cv.width = W * SC; cv.height = H * SC; document.body.appendChild(cv);
const R = new T.WebGLRenderer({ canvas: cv, antialias: true, preserveDrawingBuffer: true });
R.setPixelRatio(1); R.setSize(W * SC, H * SC, false);
R.toneMapping = T.ACESFilmicToneMapping; R.outputColorSpace = T.SRGBColorSpace;
R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap; R.localClippingEnabled = true;
const S = new T.Scene();
const cam = new T.PerspectiveCamera(40, W / H, 5, 120000);

// deterministic random
let seed = 7; const rnd = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };

// ---------- sky (shader dome) with time of day
const skyU = { top: { value: new T.Color() }, mid: { value: new T.Color() }, hor: { value: new T.Color() }, sunDir: { value: new T.Vector3() }, sunCol: { value: new T.Color() }, night: { value: 0 } };
const sky = new T.Mesh(new T.SphereGeometry(100000, 48, 24), new T.ShaderMaterial({ side: T.BackSide, depthWrite: false, fog: false, uniforms: skyU,
  vertexShader: 'varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.0);} ',
  fragmentShader: `varying vec3 vP; uniform vec3 top, mid, hor, sunCol, sunDir; uniform float night;
    float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898,78.233)))*43758.5453); }
    void main(){ float y = max(vP.y, -0.02); vec3 c = mix(hor, mid, smoothstep(0.0, 0.12, y)); c = mix(c, top, smoothstep(0.1, 0.6, y));
      float s = max(dot(normalize(vP), normalize(sunDir)), 0.0); c += sunCol * (pow(s, 900.0) * 3.0 + pow(s, 12.0) * 0.35 + pow(s, 3.0) * 0.12);
      vec2 g = floor(vP.xz / max(vP.y, 0.05) * 300.0); float st = step(0.9975, h(g)) * night * smoothstep(0.05, 0.4, y); c += vec3(st);
      gl_FragColor = vec4(c, 1.0); }` }));
S.add(sky);
S.fog = new T.Fog(0xffffff, 2500, 26000);

// lights
const hemi = new T.HemisphereLight(0xeef3ff, 0xb8a280, 1.0); S.add(hemi);
const sun = new T.DirectionalLight(0xffe2b8, 2.6); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); const sc = sun.shadow.camera; sc.left = -2600; sc.right = 2600; sc.top = 2600; sc.bottom = -2600; sc.near = 100; sc.far = 12000; sun.shadow.bias = -0.0004; sun.shadow.normalBias = 2;
S.add(sun); S.add(sun.target);

// environment for reflections (rebuilt when time of day changes)
const pm = new T.PMREMGenerator(R); let envKey = '';
function setEnv() { const es = new T.Scene(); es.add(sky.clone()); const rt = pm.fromScene(es, 0.02); if (S.environment) S.environment.dispose(); S.environment = rt.texture; }

// ---------- textures
function windowTex(lit, warm) {
  const c = document.createElement('canvas'); c.width = 128; c.height = 256; const g = c.getContext('2d');
  g.fillStyle = lit ? '#000' : '#ffffff'; g.fillRect(0, 0, 128, 256);
  for (let y = 0; y < 32; y++) for (let x = 0; x < 8; x++) {
    const on = rnd();
    if (lit) { if (on < 0.55) { g.fillStyle = warm ? `rgba(255,${200 + (rnd() * 40) | 0},${140 + (rnd() * 60) | 0},${0.5 + rnd() * 0.5})` : `rgba(220,235,255,${0.4 + rnd() * 0.5})`; g.fillRect(x * 16 + 2, y * 8 + 1, 12, 5); } }
    else if (x === 0) { g.fillStyle = 'rgba(120,130,140,0.18)'; g.fillRect(0, y * 8, 128, 1); }
  }
  if (!lit) { g.fillStyle = 'rgba(120,130,140,0.10)'; for (let x = 0; x < 8; x++) g.fillRect(x * 16, 0, 1, 256); }
  const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; return t;
}
const TX = { glass: windowTex(false), lit: windowTex(true, true), litCool: windowTex(true, false) };

function finTex() {   // vertical fins for the Burj cladding
  const c = document.createElement('canvas'); c.width = 64; c.height = 64; const g = c.getContext('2d');
  const gr = g.createLinearGradient(0, 0, 64, 0); gr.addColorStop(0, '#dde6ec'); gr.addColorStop(0.5, '#f6f9fa'); gr.addColorStop(0.56, '#b9c7d0'); gr.addColorStop(1, '#d6e0e6');
  g.fillStyle = gr; g.fillRect(0, 0, 64, 64); g.fillStyle = 'rgba(80,100,120,0.12)'; g.fillRect(0, 30, 64, 2);
  const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; return t;
}

// ---------- materials
const M = {
  sand: new T.MeshStandardMaterial({ color: 0xe8dcc6, roughness: 1 }),
  sand2: new T.MeshStandardMaterial({ color: 0xcbb38a, roughness: 0.95 }),
  road: new T.MeshStandardMaterial({ color: 0xbfb6a6, roughness: 0.9 }),
  park: new T.MeshStandardMaterial({ color: 0x6f8f5c, roughness: 0.9 }),
  water: new T.MeshPhysicalMaterial({ color: 0x3d8a8a, roughness: 0.06, metalness: 0.1, clearcoat: 1, clearcoatRoughness: 0.08, envMapIntensity: 1.2 }),
  gold: new T.MeshStandardMaterial({ color: 0xc9a24f, metalness: 1, roughness: 0.25 }),
  white: new T.MeshStandardMaterial({ color: 0xf2f0ea, roughness: 0.45 }),
  steel: new T.MeshStandardMaterial({ color: 0xb9c4cc, metalness: 0.9, roughness: 0.25 }),
};
function glassMat(tint, rough) {
  const t = TX.glass.clone(); t.needsUpdate = true;
  const m = new T.MeshPhysicalMaterial({ color: tint, map: t, metalness: 0.05, roughness: rough, envMapIntensity: 0.6, emissive: 0xffffff, emissiveMap: TX.lit, emissiveIntensity: 0, clearcoat: 0.25, clearcoatRoughness: 0.4 });
  return m;
}
const towerMats = [glassMat(0xf4f1ea, 0.6), glassMat(0xe9e5dc, 0.6), glassMat(0xdde6ea, 0.35), glassMat(0xf1ede4, 0.7), glassMat(0xe8dfcf, 0.8)];
const burjMat = new T.MeshPhysicalMaterial({ color: 0xffffff, map: finTex(), metalness: 0.35, roughness: 0.22, envMapIntensity: 1.0, clearcoat: 1, emissive: 0xffffff, emissiveMap: TX.litCool, emissiveIntensity: 0 });

// ---------- ground and sea
const land = new T.Mesh(new T.PlaneGeometry(160000, 80000), M.sand); land.rotation.x = -Math.PI / 2; land.position.set(0, -0.5, 38500); land.receiveShadow = true; S.add(land);
const sea = new T.Mesh(new T.PlaneGeometry(200000, 100000, 1, 1), M.water); sea.rotation.x = -Math.PI / 2; sea.position.set(0, -3, -50000 - 1500); S.add(sea);
// shore curve
const shore = new T.Mesh(new T.PlaneGeometry(60000, 260), M.sand2); shore.rotation.x = -Math.PI / 2; shore.position.set(0, 0, -1400); S.add(shore);
// Burj lake + park
const lake = new T.Mesh(new T.CircleGeometry(260, 48), M.water); lake.rotation.x = -Math.PI / 2; lake.scale.set(1.6, 1, 1); lake.position.set(-80, 0.3, 380); S.add(lake);
const park = new T.Mesh(new T.CircleGeometry(170, 48), M.park); park.rotation.x = -Math.PI / 2; park.position.set(0, 0.2, 0); park.receiveShadow = true; S.add(park);

// roads (Sheikh Zayed Road runs along x at z = 700) with light strips at night
const roads = new T.Group(); S.add(roads);
function road(x0, z0, x1, z1, w) { const dx = x1 - x0, dz = z1 - z0, L = Math.hypot(dx, dz); const m = new T.Mesh(new T.PlaneGeometry(L, w), M.road); m.rotation.x = -Math.PI / 2; m.rotation.z = -Math.atan2(dz, dx); m.position.set((x0 + x1) / 2, 0.4, (z0 + z1) / 2); m.receiveShadow = true; roads.add(m); }
road(-12000, -700, 12000, -700, 70); road(-12000, -300, 12000, -300, 30); road(600, -1400, 600, 9000, 40); road(-900, -1400, -900, 9000, 30); road(-12000, 2600, 12000, 2600, 50);
const lampMat = new T.MeshBasicMaterial({ color: 0xffd08a, transparent: true, opacity: 0, fog: true });
const lampGeo = new T.BoxGeometry(18000, 3, 6); const lamps = new T.Mesh(lampGeo, lampMat); lamps.position.set(0, 4, -730); S.add(lamps); const lamps2 = lamps.clone(); lamps2.position.z = -670; S.add(lamps2);

// ---------- Burj Khalifa: Y plan, three wings stepping down in a spiral, core, spire
const BURJ = new T.Group(); S.add(BURJ);
const PLAN_R = [];   // half width per height, used for labels
function wingShape(len, wid) { const s = new T.Shape(); const r = wid / 2; s.moveTo(-r, 0); s.lineTo(-r, len - r); s.absarc(0, len - r, r, Math.PI, 0, true); s.lineTo(r, 0); s.lineTo(-r, 0); return s; }
function burj() {
  const STEP = 26, tiers = [];
  // each wing has its own top; wings step back in a spiral (wing 0, 1, 2, 0, ...)
  const H0 = 600, steps = 27;
  for (let w = 0; w < 3; w++) {
    let y = 0;
    for (let k = 0; k < 10; k++) {
      const top = Math.min(H0, 170 + k * 46 + w * 15.5 + (k === 9 ? 0 : 0));
      const len = 58 * Math.pow(1 - k / 10.5, 0.85) + 8, wid = 24 * Math.pow(1 - k / 14, 0.6) + 4;
      const g = new T.ExtrudeGeometry(wingShape(len, wid), { depth: top - y, bevelEnabled: true, bevelThickness: 1.2, bevelSize: 1.2, bevelSegments: 2, curveSegments: 18 });
      g.rotateX(-Math.PI / 2); g.translate(0, y, 0);
      const u = g.attributes.uv; for (let i = 0; i < u.count; i++) u.setXY(i, u.getX(i) / 6, u.getY(i) / 6);
      const m = new T.Mesh(g, burjMat); m.rotation.y = w * 2 * Math.PI / 3 + Math.PI / 2; m.castShadow = true; m.receiveShadow = true; BURJ.add(m);
      y = top;
    }
  }
  // central hexagonal core rising above the wings, then the spire
  const core = new T.Mesh(new T.CylinderGeometry(9, 15, 660, 6, 8), burjMat); core.position.y = 330; core.castShadow = true; BURJ.add(core);
  const c2 = new T.Mesh(new T.CylinderGeometry(5.5, 9, 80, 6), burjMat); c2.position.y = 700; c2.castShadow = true; BURJ.add(c2);
  const sp = new T.Mesh(new T.CylinderGeometry(0.8, 5.5, 88, 12), M.steel); sp.position.y = 784; BURJ.add(sp);
  const tip = new T.Mesh(new T.SphereGeometry(1.6, 12, 8), new T.MeshBasicMaterial({ color: 0xffe9b0 })); tip.position.y = 828; BURJ.add(tip); BURJ.userData.tip = tip;
  // podium
  const pod = new T.Mesh(new T.CylinderGeometry(70, 76, 14, 48), M.white); pod.position.y = 7; pod.receiveShadow = true; pod.castShadow = true; BURJ.add(pod);
}
burj();
// floor highlight bands: a slightly larger copy of the Burj, clipped to a height range, glowing in a colour
const BANDS = [];
function band(col) {
  const lo = new T.Plane(new T.Vector3(0, 1, 0), 0), hi = new T.Plane(new T.Vector3(0, -1, 0), 0);
  const m = new T.MeshStandardMaterial({ color: col, emissive: col, emissiveIntensity: 0.9, roughness: 0.4, metalness: 0.2, transparent: true, opacity: 0, clippingPlanes: [lo, hi], depthWrite: false });
  const g = new T.Group(); BURJ.children.forEach((c) => { if (c.geometry && c.material === burjMat) { const k = new T.Mesh(c.geometry, m); k.position.copy(c.position); k.rotation.copy(c.rotation); k.scale.setScalar(1.025); k.renderOrder = 5; g.add(k); } });
  S.add(g); const b = { g, m, lo, hi }; BANDS.push(b); return b;
}
for (let i = 0; i < 6; i++) band(0xffffff);

// ---------- other towers: Downtown ring, Sheikh Zayed Road strip, Business Bay, Marina far west
const TOWERS = new T.Group(); S.add(TOWERS);
function tower(x, z, h, w, d, kind, mat) {
  const g = new T.Group(); g.position.set(x, 0, z);
  let geo;
  if (kind === 'cyl') geo = new T.CylinderGeometry(w * 0.5, w * 0.55, h, 24);
  else if (kind === 'tri') { const s = new T.Shape(); s.moveTo(0, w * 0.6); s.lineTo(-w * 0.52, -w * 0.3); s.lineTo(w * 0.52, -w * 0.3); s.closePath(); geo = new T.ExtrudeGeometry(s, { depth: h, bevelEnabled: false }); geo.rotateX(-Math.PI / 2); geo.translate(0, -h / 2, 0); }
  else if (kind === 'twist') { geo = new T.BoxGeometry(w, h, d, 1, 30, 1); const p = geo.attributes.position, v = new T.Vector3(); for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); const a = (v.y / h + 0.5) * Math.PI / 2; const c = Math.cos(a), s = Math.sin(a); p.setXYZ(i, v.x * c - v.z * s, v.y, v.x * s + v.z * c); } geo.computeVertexNormals(); }
  else geo = new T.BoxGeometry(w, h, d);
  const uv = geo.attributes.uv; const fx = Math.max(w, d) / 40, fy = h / 40; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * fx, uv.getY(i) * fy);
  const m = new T.Mesh(geo, mat); m.position.y = h / 2; m.castShadow = true; m.receiveShadow = true; g.add(m);
  if (kind === 'box' && h > 160) {  // crown and setbacks so roofs are not flat slabs
    const c = new T.Mesh(new T.BoxGeometry(w * 0.7, h * 0.08, d * 0.7), mat); c.position.y = h + h * 0.04; c.castShadow = true; g.add(c);
    const a = new T.Mesh(new T.CylinderGeometry(0.6, 1.2, h * 0.12, 6), M.steel); a.position.y = h * 1.14; g.add(a);
  }
  if (kind === 'cyl' && h > 150) { const c = new T.Mesh(new T.ConeGeometry(w * 0.5, h * 0.14, 24), M.steel); c.position.y = h + h * 0.07; g.add(c); }
  TOWERS.add(g); return g;
}
const nearBurj = (x, z) => Math.hypot(x, z) < 260 || Math.hypot(x + 80, z - 380) < 330;
// Sheikh Zayed Road strip: two tall rows along the road
for (let x = -9000; x < 9000; x += 70 + rnd() * 90) for (const side of [-1, 1]) {
  const z = -700 + side * (95 + rnd() * 60), h = 120 + Math.pow(rnd(), 1.6) * 300 + (Math.abs(x) < 3000 ? 60 : 0);
  if (nearBurj(x, z)) continue; tower(x, z, h, 34 + rnd() * 26, 30 + rnd() * 24, rnd() < 0.18 ? 'cyl' : rnd() < 0.1 ? 'twist' : 'box', towerMats[(rnd() * 5) | 0]);
}
// Downtown and Business Bay cluster
for (let i = 0; i < 140; i++) {
  const a = rnd() * Math.PI * 2, r = 330 + Math.pow(rnd(), 0.7) * 1700, x = Math.cos(a) * r, z = Math.sin(a) * r * 0.8 - 250;
  if (nearBurj(x, z) || Math.abs(z + 700) < 170 || z < -1250) continue;
  const h = 50 + Math.pow(rnd(), 2) * 260 * (1 - r / 2600);
  tower(x, z, h, 26 + rnd() * 30, 26 + rnd() * 30, rnd() < 0.2 ? 'cyl' : rnd() < 0.08 ? 'tri' : 'box', towerMats[(rnd() * 5) | 0]);
}
// low-rise carpet further out
for (let i = 0; i < 260; i++) { const x = (rnd() - 0.5) * 22000, z = -1200 + rnd() * 9000; if (z < -600 && Math.abs(x) < 9000 && Math.abs(z + 700) < 200) continue; if (Math.hypot(x, z) < 1900 || Math.abs(z + 700) < 160) continue; tower(x, z, 12 + rnd() * 35, 30 + rnd() * 40, 30 + rnd() * 40, 'box', towerMats[4]); }
// Marina cluster (far west)
for (let i = 0; i < 70; i++) { const x = -9500 + (rnd() - 0.5) * 1600, z = -900 + rnd() * 900; tower(x, z, 150 + rnd() * 250, 30 + rnd() * 16, 30 + rnd() * 16, rnd() < 0.4 ? 'cyl' : rnd() < 0.15 ? 'twist' : 'box', towerMats[(rnd() * 4) | 0]); }
// Emirates Towers
tower(1800, -560, 355, 44, 0, 'tri', towerMats[3]); tower(1880, -480, 309, 40, 0, 'tri', towerMats[3]);

// landmarks
const LM = {};
(function () {
  // Burj Al Arab on its island
  const g = new T.Group(); g.position.set(-5200, 0, -2100); g.rotation.y = 0.4;
  const isl = new T.Mesh(new T.CylinderGeometry(70, 80, 6, 32), M.sand2); isl.position.y = 2; g.add(isl);
  const s = new T.Shape(); s.moveTo(0, 0); s.quadraticCurveTo(150, 120, 20, 321); s.lineTo(-6, 321); s.lineTo(-6, 0); s.closePath();
  const sail = new T.Mesh(new T.ExtrudeGeometry(s, { depth: 60, bevelEnabled: true, bevelSize: 3, bevelThickness: 3 }), M.white); sail.position.set(0, 0, -30); sail.castShadow = true; g.add(sail);
  const mast = new T.Mesh(new T.BoxGeometry(8, 330, 60), M.steel); mast.position.set(-12, 165, 0); g.add(mast);
  S.add(g); LM.sail = g;
  // Museum of the Future (torus) by the strip
  const mu = new T.Mesh(new T.TorusGeometry(40, 18, 24, 64), new T.MeshPhysicalMaterial({ color: 0xcfd6da, metalness: 1, roughness: 0.18, clearcoat: 1 })); mu.scale.set(1, 1.25, 0.8); mu.position.set(1500, 68, -820); mu.rotation.y = 0.2; mu.castShadow = true; S.add(mu); LM.museum = mu;
  // Dubai Frame
  const fr = new T.Group(); fr.position.set(2600, 0, 2200); fr.rotation.y = -0.5;
  const leg = new T.BoxGeometry(18, 150, 18); [-45, 45].forEach((x) => { const l = new T.Mesh(leg, M.gold); l.position.set(x, 75, 0); l.castShadow = true; fr.add(l); });
  const top = new T.Mesh(new T.BoxGeometry(108, 16, 18), M.gold); top.position.y = 150; fr.add(top); S.add(fr); LM.frame = fr;
  // The Palm (sand fronds in the sea)
  const p = new T.Group(); p.position.set(-7600, 0.6, -4200);
  const trunk = new T.Mesh(new T.PlaneGeometry(260, 2600), M.sand2); trunk.rotation.x = -Math.PI / 2; p.add(trunk);
  for (let i = 0; i < 16; i++) { const side = i % 2 ? 1 : -1, k = (i >> 1); const f = new T.Mesh(new T.PlaneGeometry(1300, 70), M.sand2); f.rotation.x = -Math.PI / 2; f.rotation.z = side * 0.35; f.position.set(side * 660, 0, -1200 + k * 170); p.add(f); }
  const ring = new T.Mesh(new T.RingGeometry(1700, 1780, 64, 1, Math.PI * 1.05, Math.PI * 0.9), M.sand2); ring.rotation.x = -Math.PI / 2; ring.position.z = -400; p.add(ring);
  S.add(p); LM.palm = p;
})();

// moving things: cars on the main road, a metro train on its viaduct
const carGeo = new T.BoxGeometry(5, 1.8, 2.2), headM = new T.MeshBasicMaterial({ color: 0xfff1d6 }), tailM = new T.MeshBasicMaterial({ color: 0xff3a2a });
const CARS = new T.InstancedMesh(carGeo, new T.MeshStandardMaterial({ color: 0x9aa4ab, metalness: 0.6, roughness: 0.4 }), 400); S.add(CARS);
const CAR = []; for (let i = 0; i < 400; i++) CAR.push({ x: (rnd() - 0.5) * 20000, lane: (i % 8), v: 22 + rnd() * 10 });
const viaduct = new T.Mesh(new T.BoxGeometry(20000, 3, 10), M.white); viaduct.position.set(0, 12, -630); viaduct.castShadow = true; S.add(viaduct);
for (let x = -10000; x < 10000; x += 60) { const pl = new T.Mesh(new T.BoxGeometry(3, 12, 3), M.white); pl.position.set(x, 6, -630); S.add(pl); }
const TRAIN = new T.Group(); for (let i = 0; i < 5; i++) { const car = new T.Mesh(new T.BoxGeometry(22, 4, 3.2), new T.MeshPhysicalMaterial({ color: 0xe9eef2, metalness: 0.5, roughness: 0.25, clearcoat: 1 })); car.position.x = i * 23; car.castShadow = true; TRAIN.add(car); const st = new T.Mesh(new T.BoxGeometry(22.2, 1, 3.3), new T.MeshBasicMaterial({ color: 0x1d6f6a })); st.position.set(i * 23, 0.6, 0); TRAIN.add(st); } TRAIN.position.set(0, 15.5, -630); S.add(TRAIN);
// Salik gate over the main road
const SALIK = new T.Group(); SALIK.position.set(-600, 0, -700);
[-40, 40].forEach((z) => { const p = new T.Mesh(new T.BoxGeometry(2, 9, 2), M.steel); p.position.set(0, 4.5, z); SALIK.add(p); });
const beam = new T.Mesh(new T.BoxGeometry(3, 2.4, 84), M.steel); beam.position.y = 9.5; SALIK.add(beam);
const sign = new T.Mesh(new T.BoxGeometry(0.6, 3, 30), new T.MeshStandardMaterial({ color: 0x1d6f6a, emissive: 0x1d6f6a, emissiveIntensity: 0.4 })); sign.position.set(0.8, 9.5, 0); SALIK.add(sign); S.add(SALIK);

// ---------- UAE map table: extruded land in a dark studio, far from the city
const MAP = new T.Group(); MAP.position.set(0, -20000, 0); MAP.visible = false; S.add(MAP);
const MAPK = 600;   // units per degree
const mlon = 54.3, mlat = 24.3, mf = Math.cos(24.5 * Math.PI / 180);
const mp = (lo, la) => [(lo - mlon) * MAPK * mf, -(la - mlat) * MAPK];
let PINS = {};
const EMCOL = { abu: 0xe6c27a, dubai: 0x2f8f86, sharjah: 0xb7c9c6, ajman: 0xe6b89a, umm: 0xc6b6d8, ras: 0xa9c7a0, fujairah: 0xe0cf9c };
const EMESH = {}; const EMC = { abu: [54.37, 24.47], dubai: [55.27, 25.2], sharjah: [55.39, 25.35], ajman: [55.44, 25.41], umm: [55.55, 25.56], ras: [55.94, 25.79], fujairah: [56.33, 25.13] };
function buildMap(G) {
  const studio = new T.Mesh(new T.PlaneGeometry(300000, 300000), new T.MeshStandardMaterial({ color: 0x5e9a9a, roughness: 0.35, metalness: 0.05 })); studio.rotation.x = -Math.PI / 2; studio.position.y = -2; studio.receiveShadow = true; MAP.add(studio);
  const nb = new T.MeshStandardMaterial({ color: 0xb8ab92, roughness: 0.9 });
  for (const k of ['OMN', 'SAU', 'QAT', 'IRN']) for (const ring of G[k]) {
    const s = new T.Shape(ring.map(([lo, la]) => { const [x, z] = mp(lo, la); return new T.Vector2(x, z); }));
    const g = new T.ExtrudeGeometry(s, { depth: 8, bevelEnabled: false }); g.rotateX(Math.PI / 2); g.translate(0, 8, 0); const m = new T.Mesh(g, nb); m.receiveShadow = true; MAP.add(m);
  }
  for (const k in window.EMI) {
    const top = new T.MeshPhysicalMaterial({ color: EMCOL[k], roughness: 0.5, clearcoat: 0.4, emissive: EMCOL[k], emissiveIntensity: 0 });
    const side = new T.MeshStandardMaterial({ color: 0xc9a24f, metalness: 1, roughness: 0.3 });
    const grp = new T.Group();
    for (const ring of window.EMI[k]) {
      const s = new T.Shape(ring.map(([lo, la]) => { const [x, z] = mp(lo, la); return new T.Vector2(x, z); }));
      const g = new T.ExtrudeGeometry(s, { depth: 30, bevelEnabled: true, bevelThickness: 2, bevelSize: 1.2, bevelSegments: 2 }); g.rotateX(Math.PI / 2); g.translate(0, 30, 0);
      const m = new T.Mesh(g, [top, side]); m.castShadow = true; m.receiveShadow = true; grp.add(m);
      // thin gold border line on top
      const pts = ring.map(([lo, la]) => { const [x, z] = mp(lo, la); return new T.Vector3(x, 31.5, z); });
      const ln = new T.Line(new T.BufferGeometry().setFromPoints(pts), new T.LineBasicMaterial({ color: 0xfff2cc, transparent: true, opacity: 0.9 })); grp.add(ln);
    }
    MAP.add(grp); EMESH[k] = { grp, top };
    const [x, z] = mp(...EMC[k]); const pg = new T.Group(); pg.position.set(x, 32, z);
    const beamM = new T.MeshBasicMaterial({ color: 0xffd98a, transparent: true, opacity: 0, depthWrite: false, blending: T.AdditiveBlending });
    const b = new T.Mesh(new T.CylinderGeometry(1.6, 4, 1, 16, 1, true), beamM); pg.add(b);
    const dot = new T.Mesh(new T.SphereGeometry(4, 16, 12), new T.MeshStandardMaterial({ color: 0xc9a24f, metalness: 1, roughness: 0.2, emissive: 0x8a6a2a, emissiveIntensity: 0.6 })); pg.add(dot); dot.scale.setScalar(0.001);
    MAP.add(pg); PINS[k] = { g: pg, b, beamM, dot };
  }
}

// ---------- per frame
const tmpV = new T.Vector3();
function proj(p) { tmpV.copy(p).project(cam); const z = cam.position.distanceTo(p); return [(tmpV.x + 1) / 2 * W, (1 - tmpV.y) / 2 * H, tmpV.z < 1 ? z : -1]; }
function apply(t, s) {
  // time of day: 0 day, 1 golden, 2 blue hour night
  const tod = s.tod ?? 1, k1 = Math.min(tod, 1), k2 = Math.max(0, tod - 1);
  const mixc = (a, b, c, ) => new T.Color(a).lerp(new T.Color(b), k1).lerp(new T.Color(c), k2);
  skyU.top.value = mixc(0x6f9ccc, 0x5a6f9a, 0x0e1a3a); skyU.mid.value = mixc(0xb7d0e6, 0xe0b49c, 0x2c3d66); skyU.hor.value = mixc(0xf1efe8, 0xf8d6b0, 0x7a6a86);
  skyU.sunCol.value = mixc(0xffffff, 0xffb86b, 0x553344); skyU.night.value = k2;
  const el = 0.9 - k1 * 0.78 - k2 * 0.2, az = s.sunAz ?? -2.2; skyU.sunDir.value.set(Math.cos(az) * Math.cos(el), Math.sin(el), Math.sin(az) * Math.cos(el));
  sun.position.copy(skyU.sunDir.value).multiplyScalar(6000).add(new T.Vector3(s.sx ?? 0, s.sy ?? 0, s.sz ?? 0)); sun.target.position.set(s.sx ?? 0, s.sy ?? 0, s.sz ?? 0); sun.target.updateMatrixWorld();
  sun.color = mixc(0xfff6e8, 0xffbe7a, 0x8a7aa8); sun.intensity = 2.4 - k2 * 1.9; hemi.intensity = 1.1 - k2 * 0.6;
  S.fog.color = skyU.hor.value.clone().lerp(skyU.mid.value, 0.3); S.fog.near = s.fogNear ?? 3000; S.fog.far = s.fogFar ?? 18000;
  R.toneMappingExposure = s.exposure ?? (1.0 - k2 * 0.1);
  const key = tod.toFixed(2) + az.toFixed(2); if (key !== envKey) { envKey = key; setEnv(); }
  const lit = Math.max(0, tod - 1.2) / 0.8; towerMats.forEach((m) => (m.emissiveIntensity = lit * 1.6)); burjMat.emissiveIntensity = lit * 0.9; lampMat.opacity = lit;
  // camera
  cam.position.set(...s.cam); cam.lookAt(...s.look); cam.fov = s.fov ?? 40; cam.updateProjectionMatrix();
  if (s.roll) cam.rotateZ(s.roll);
  cam.updateMatrixWorld(true);
  // bands on the Burj (metres)
  BANDS.forEach((b, i) => { const d = (s.bands || [])[i]; if (!d || d.a <= 0) { b.g.visible = false; return; } b.g.visible = true; b.lo.constant = -d.y0; b.hi.constant = d.y1; b.m.color.set(d.col); b.m.emissive.set(d.col); b.m.opacity = 0.62 * d.a; b.m.emissiveIntensity = 0.6 + 0.5 * (d.pulse ? (0.5 + 0.5 * Math.sin(t * 5)) : 1); });
  // traffic
  const dummy = new T.Object3D();
  CAR.forEach((c, i) => { const dir = c.lane < 4 ? 1 : -1; let x = ((c.x + dir * c.v * t * 3) % 20000 + 30000) % 20000 - 10000; dummy.position.set(x, 1.2, -700 + (c.lane - 3.5) * 7.5); dummy.updateMatrix(); CARS.setMatrixAt(i, dummy.matrix); });
  CARS.instanceMatrix.needsUpdate = true;
  TRAIN.position.x = ((t * 40 + 3000) % 8000) - 4000 + (s.trainX ?? 0);
  // map mode
  MAP.visible = !!s.map; if (s.map) { if (!MAP.children.length) buildMap(window.GULF);
    for (const k in EMESH) { const e = EMESH[k], up = (s.lift || {})[k] ?? 0, dim = s.dim ?? 0, hi = (s.glow || {})[k] ?? 0;
      e.grp.position.y = up * 90; e.top.emissiveIntensity = 0.35 * hi; e.top.color.set(EMCOL[k]).lerp(new T.Color(0xd8d2c4), dim * (1 - Math.max(hi, up))); }
    for (const k in PINS) { const p = PINS[k], v = (s.pins || {})[k] ?? 0, up = (s.lift || {})[k] ?? 0; p.g.position.y = 32 + up * 90; p.dot.scale.setScalar(Math.max(0.001, v)); p.beamM.opacity = 0.5 * v; p.b.scale.y = 1 + 120 * v; p.b.position.y = p.b.scale.y / 2; } }
  // anchors for the overlay
  const A = {};
  A.tip = proj(new T.Vector3(0, 828, 0)); A.burjBase = proj(new T.Vector3(0, 0, 0));
  for (const [k, y] of Object.entries(s.ys || {})) { A['y' + k] = proj(new T.Vector3(0, y, 0)); A['e' + k] = proj(new T.Vector3(30, y, 30)); }
  if (s.map) for (const k in PINS) { const p = new T.Vector3(); PINS[k].g.getWorldPosition(p); A[k] = proj(p); }
  for (const [k, v] of Object.entries(s.pts || {})) A[k] = proj(new T.Vector3(...v));
  A.salik = proj(new T.Vector3(-600, 12, -700)); A.train = proj(TRAIN.position.clone().add(new T.Vector3(50, 0, 0))); A.sail = proj(new T.Vector3(-5200, 330, -2100)); A.museum = proj(LM.museum.position); A.frame = proj(new T.Vector3(2600, 160, 2200));
  return A;
}
window.DXB = {
  ready: false,
  frame(t, q = 0.92) { const s = window.SHOT(t); const a = apply(t, s); R.render(S, cam); return { j: cv.toDataURL('image/jpeg', q).split(',')[1], a }; },
};
window.DXB.ready = true;
})();
