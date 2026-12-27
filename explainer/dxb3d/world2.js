/* DXB 3D world v2 (owner 21 Dec 2026: colours dull and cheap, buildings need real shapes and small details).
Dusk palette: deep navy sky to amber horizon, teal sea with sun glitter, champagne and blue glass towers with lit
windows, gold accents. Real landmark shapes: Burj Khalifa (Y plan, spiral setbacks, fins, beacon), Dubai Mall and the
Fountain, Address Downtown, Emirates Towers, Museum of the Future, Dubai Frame, Burj Al Arab, Ain Dubai, Cayan Tower,
Atlantis The Palm, Palm Jumeirah villas. Small life: palms, street lamps, traffic with head and tail lights, metro,
yachts with wakes, aviation beacons, fountain jets. Every frame is a pure function of (t, shot).
Units are metres, Burj Khalifa at the origin, y up, the sea to the north (-z). */
(function () {
const T = THREE, W = 1080, H = 1920;
const SC = +(new URLSearchParams(location.search).get('scale') || 1);
const cv = document.createElement('canvas'); cv.width = W * SC; cv.height = H * SC; document.body.appendChild(cv);
const R = new T.WebGLRenderer({ canvas: cv, antialias: true, preserveDrawingBuffer: true });
R.setPixelRatio(1); R.setSize(W * SC, H * SC, false);
R.toneMapping = T.ACESFilmicToneMapping; R.outputColorSpace = T.SRGBColorSpace;
R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap; R.localClippingEnabled = true;
const S = new T.Scene();
const cam = new T.PerspectiveCamera(40, W / H, 3, 160000);
let seed = 11; const rnd = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
const CLR = (h) => new T.Color(h);

// ================= palette
const P = {
  zenith: 0x0d2340, upper: 0x23476e, mid: 0x6a6f93, horizon: 0xf3a35c, glow: 0xffd28a,
  sea: 0x0e4d5b, sand: 0xcfae7f, sandDeep: 0xb48f62, asphalt: 0x26292f, lane: 0xf2e6c8,
  ivory: 0xf1e8d8, champagne: 0xcdb48a, gold: 0xd4af37, steel: 0xc3ccd4, palm: 0x3f7a4c, palmDark: 0x2c5a3a,
  lamp: 0xffc977, head: 0xfff2d8, tail: 0xff3b30, beacon: 0xff2a1f,
};

// ================= sky dome: gradient, sun, soft cloud streaks, stars
const skyU = { zen: { value: CLR(P.zenith) }, up: { value: CLR(P.upper) }, mid: { value: CLR(P.mid) }, hor: { value: CLR(P.horizon) }, glow: { value: CLR(P.glow) }, sunDir: { value: new T.Vector3(-0.6, 0.04, -0.8).normalize() }, night: { value: 0.3 }, t: { value: 0 } };
const sky = new T.Mesh(new T.SphereGeometry(140000, 64, 32), new T.ShaderMaterial({ side: T.BackSide, depthWrite: false, fog: false, uniforms: skyU,
  vertexShader: 'varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.0);} ',
  fragmentShader: `varying vec3 vP; uniform vec3 zen, up, mid, hor, glow, sunDir; uniform float night, t;
    float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898,78.233)))*43758.5453); }
    float n(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x), mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x), f.y); }
    void main(){ vec3 d = normalize(vP); float y = d.y;
      vec3 c = mix(hor, mid, smoothstep(0.0, 0.10, y)); c = mix(c, up, smoothstep(0.08, 0.32, y)); c = mix(c, zen, smoothstep(0.3, 0.85, y));
      if (y < 0.0) c = mix(hor, vec3(0.08,0.12,0.16), smoothstep(0.0, -0.08, y));
      float s = max(dot(d, normalize(sunDir)), 0.0);
      c += glow * (pow(s, 3000.0) * 1.6 + pow(s, 60.0) * 0.35 + pow(s, 6.0) * 0.22) * (1.0 - smoothstep(0.0, 0.5, y) * 0.5);
      // long thin dusk clouds lit from below
      vec2 q = d.xz / max(y + 0.06, 0.04); float cl = n(q * vec2(0.9, 3.5) + vec2(t * 0.01, 0.0)) * n(q * vec2(2.3, 7.0));
      float band = smoothstep(0.02, 0.07, y) * (1.0 - smoothstep(0.12, 0.3, y));
      c = mix(c, mix(vec3(0.95,0.55,0.42), glow, pow(s, 3.0)), smoothstep(0.35, 0.75, cl) * band * 0.55);
      float st = step(0.9982, h(floor(d.xz / max(y, 0.05) * 420.0))) * night * smoothstep(0.25, 0.6, y);
      gl_FragColor = vec4(c + vec3(st), 1.0); }` }));
S.add(sky);
S.fog = new T.Fog(0xb98a74, 4000, 30000);

// ================= lights
const hemi = new T.HemisphereLight(0x8fb0d8, 0xd9b48a, 0.9); S.add(hemi);
const sun = new T.DirectionalLight(0xffb36b, 2.4); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); { const c = sun.shadow.camera; c.left = -2400; c.right = 2400; c.top = 2400; c.bottom = -2400; c.near = 100; c.far = 14000; }
sun.shadow.bias = -0.0005; sun.shadow.normalBias = 2; S.add(sun); S.add(sun.target);
const fill = new T.DirectionalLight(0x6f8fc8, 0.5); fill.position.set(3000, 2000, 4000); S.add(fill);
const pm = new T.PMREMGenerator(R); let envKey = '';
function setEnv() { const es = new T.Scene(); es.add(sky.clone()); const rt = pm.fromScene(es, 0.015); if (S.environment) S.environment.dispose(); S.environment = rt.texture; }

// ================= textures
function canvasTex(w, h, draw, repeat = true) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); if (repeat) t.wrapS = t.wrapT = T.RepeatWrapping; t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; return t; }
// facade kinds: 0 blue curtain wall, 1 champagne banded, 2 residential grid, 3 dark glass
function facade(kind) {
  const base = canvasTex(256, 256, (g, w, h) => {
    const top = ['#4f8aa0', '#d9c39a', '#efe6d6', '#2e4a5e'][kind], bot = ['#2d5b72', '#b89c6e', '#ddd0bb', '#1d3344'][kind];
    const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, top); gr.addColorStop(1, bot); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    if (kind === 0 || kind === 3) { g.fillStyle = 'rgba(220,235,245,0.55)'; for (let x = 0; x < w; x += 16) g.fillRect(x, 0, 2, h); g.fillStyle = 'rgba(10,25,35,0.35)'; for (let y = 0; y < h; y += 16) g.fillRect(0, y, w, 2); }
    if (kind === 1) { for (let y = 0; y < h; y += 16) { g.fillStyle = 'rgba(70,55,35,0.55)'; g.fillRect(0, y + 4, w, 8); g.fillStyle = 'rgba(255,245,220,0.5)'; g.fillRect(0, y, w, 2); } }
    if (kind === 2) { for (let y = 0; y < h; y += 16) for (let x = 0; x < w; x += 16) { g.fillStyle = 'rgba(60,80,95,0.75)'; g.fillRect(x + 4, y + 4, 8, 8); g.fillStyle = 'rgba(255,255,255,0.35)'; g.fillRect(x + 3, y + 13, 10, 1); } }
  });
  const em = canvasTex(256, 256, (g, w, h) => {
    g.fillStyle = '#000'; g.fillRect(0, 0, w, h);
    for (let y = 0; y < h; y += 16) { const floorOn = rnd() < 0.15; for (let x = 0; x < w; x += 16) { const r = rnd(); if (floorOn || r < (kind === 2 ? 0.45 : 0.32)) { const warm = rnd() < 0.75; g.fillStyle = warm ? `rgba(255,${190 + (rnd() * 50) | 0},${110 + (rnd() * 70) | 0},${0.55 + rnd() * 0.45})` : `rgba(200,225,255,${0.4 + rnd() * 0.4})`; g.fillRect(x + 3, y + 4, 10, 8); } } }
  });
  return { base, em };
}
const FAC = [0, 1, 2, 3].map(facade);
function towerMat(kind, tint = 0xffffff) {
  const f = FAC[kind];
  return new T.MeshPhysicalMaterial({ color: tint, map: f.base, emissive: 0xffffff, emissiveMap: f.em, emissiveIntensity: 1, metalness: kind === 2 ? 0.0 : 0.35, roughness: kind === 2 ? 0.75 : 0.12, envMapIntensity: kind === 2 ? 0.4 : 1.3, clearcoat: kind === 2 ? 0 : 0.8, clearcoatRoughness: 0.1 });
}
const TM = [towerMat(0), towerMat(1), towerMat(2), towerMat(3), towerMat(0, 0xbfe3e8), towerMat(1, 0xfff0d8)];
// Burj cladding: brushed steel fins over blue-silver glass, cool floor lines lit at dusk
const burjTex = canvasTex(128, 128, (g, w, h) => {
  const gr = g.createLinearGradient(0, 0, w, 0); gr.addColorStop(0, '#9fb6c6'); gr.addColorStop(0.18, '#e9f0f4'); gr.addColorStop(0.24, '#7f98ab'); gr.addColorStop(0.5, '#a8bfcd'); gr.addColorStop(0.68, '#eef4f7'); gr.addColorStop(0.74, '#88a1b3'); gr.addColorStop(1, '#a3bac8');
  g.fillStyle = gr; g.fillRect(0, 0, w, h); g.fillStyle = 'rgba(30,50,70,0.25)'; for (let y = 0; y < h; y += 16) g.fillRect(0, y, w, 2);
});
const burjEm = canvasTex(128, 128, (g, w, h) => { g.fillStyle = '#000'; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 16) { g.fillStyle = `rgba(210,230,255,${0.25 + rnd() * 0.35})`; g.fillRect(0, y + 6, w, 3); for (let x = 0; x < w; x += 8) if (rnd() < 0.25) { g.fillStyle = 'rgba(255,220,170,0.8)'; g.fillRect(x, y + 5, 6, 6); } } });
const burjMat = new T.MeshPhysicalMaterial({ color: 0xffffff, map: burjTex, emissive: 0xffffff, emissiveMap: burjEm, emissiveIntensity: 0.6, metalness: 0.3, roughness: 0.16, envMapIntensity: 1.5, clearcoat: 1, clearcoatRoughness: 0.08 });
// water normal map (animated by offset) for sun glitter
const waterN = (() => { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'); const img = g.createImageData(256, 256);
  for (let y = 0; y < 256; y++) for (let x = 0; x < 256; x++) { const a = Math.sin(x * 0.18 + Math.sin(y * 0.07) * 2) + Math.sin(y * 0.23 + x * 0.05) * 0.8 + (rnd() - 0.5) * 0.6; const b = Math.cos(y * 0.15 + Math.sin(x * 0.09) * 2) + (rnd() - 0.5) * 0.6; const i = (y * 256 + x) * 4; img.data[i] = 128 + a * 30; img.data[i + 1] = 128 + b * 30; img.data[i + 2] = 255; img.data[i + 3] = 255; }
  g.putImageData(img, 0, 0); const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; return t; })();
waterN.repeat.set(300, 300);
const sandTex = canvasTex(512, 512, (g, w, h) => { g.fillStyle = '#cfae7f'; g.fillRect(0, 0, w, h); for (let i = 0; i < 9000; i++) { g.fillStyle = `rgba(${150 + rnd() * 80},${120 + rnd() * 60},${80 + rnd() * 40},0.18)`; g.fillRect(rnd() * w, rnd() * h, 2 + rnd() * 6, 1 + rnd() * 2); } });
sandTex.repeat.set(120, 120);

// ================= materials
const M = {
  sand: new T.MeshStandardMaterial({ color: 0xffffff, map: sandTex, roughness: 1 }),
  plaza: new T.MeshStandardMaterial({ color: 0xe8dcc6, roughness: 0.6 }),
  asphalt: new T.MeshStandardMaterial({ color: P.asphalt, roughness: 0.75 }),
  grass: new T.MeshStandardMaterial({ color: 0x4f8a52, roughness: 0.9 }),
  water: new T.MeshPhysicalMaterial({ color: 0x1f7c86, normalMap: waterN, normalScale: new T.Vector2(0.3, 0.3), roughness: 0.22, metalness: 0.0, clearcoat: 0.6, clearcoatRoughness: 0.08, envMapIntensity: 0.9 }),
  lake: new T.MeshPhysicalMaterial({ color: 0x2a8e98, normalMap: waterN, normalScale: new T.Vector2(0.2, 0.2), roughness: 0.15, metalness: 0.0, clearcoat: 0.8, envMapIntensity: 1.0 }),
  gold: new T.MeshStandardMaterial({ color: 0xe6c25a, metalness: 0.8, roughness: 0.3, envMapIntensity: 1.4, emissive: 0x6a4a18, emissiveIntensity: 0.5 }),
  white: new T.MeshPhysicalMaterial({ color: 0xf7f4ee, roughness: 0.35, clearcoat: 0.4 }),
  steel: new T.MeshStandardMaterial({ color: P.steel, metalness: 0.6, roughness: 0.3, envMapIntensity: 1.2 }),
  chrome: new T.MeshPhysicalMaterial({ color: 0xdfe6ea, metalness: 1, roughness: 0.08, clearcoat: 1, envMapIntensity: 1.8 }),
  stone: new T.MeshStandardMaterial({ color: 0xe6d6ba, roughness: 0.8 }),
  lamp: new T.MeshBasicMaterial({ color: P.lamp }),
  head: new T.MeshBasicMaterial({ color: P.head }), tail: new T.MeshBasicMaterial({ color: P.tail }),
  beacon: new T.MeshBasicMaterial({ color: P.beacon, transparent: true }),
  blueLED: new T.MeshBasicMaterial({ color: 0x6fd3ff }),
};
const add = (m, x = 0, y = 0, z = 0, p = S) => { m.position.set(x, y, z); p.add(m); return m; };
const shadow = (m, c = true, r = true) => { m.castShadow = c; m.receiveShadow = r; return m; };
function plane(w, d, mat, x, y, z, rotz = 0) { const m = new T.Mesh(new T.PlaneGeometry(w, d), mat); m.rotation.x = -Math.PI / 2; m.rotation.z = rotz; m.receiveShadow = true; return add(m, x, y, z); }
function box(w, h, d, mat, x, y, z, p = S) { return shadow(add(new T.Mesh(new T.BoxGeometry(w, h, d), mat), x, y, z, p)); }
function cyl(r0, r1, h, mat, x, y, z, seg = 24, p = S) { return shadow(add(new T.Mesh(new T.CylinderGeometry(r0, r1, h, seg), mat), x, y, z, p)); }
function uvScale(g, sx, sy) { const u = g.attributes.uv; for (let i = 0; i < u.count; i++) u.setXY(i, u.getX(i) * sx, u.getY(i) * sy); return g; }

// ================= ground, coast, sea
plane(200000, 120000, M.sand, 0, -0.5, 58000);
const sea = plane(300000, 150000, M.water, 0, -2, -76500);
const SHORE = -1500;
plane(200000, 120, new T.MeshStandardMaterial({ color: 0xe9d3a8, roughness: 1 }), 0, -0.2, SHORE + 30);   // beach strip
// Burj Lake (south-east of the tower) and the promenade
const lakeShape = new T.Shape(); lakeShape.absellipse(0, 0, 420, 170, 0, Math.PI * 2, false, 0);
const lake = new T.Mesh(new T.ShapeGeometry(lakeShape, 64), M.lake); lake.rotation.x = -Math.PI / 2; lake.rotation.z = -0.35; lake.position.set(260, 0.6, 330); S.add(lake);
const prom = new T.Mesh(new T.RingGeometry(1, 1.06, 96), M.plaza); prom.rotation.x = -Math.PI / 2; prom.scale.set(420, 170, 1); prom.rotation.z = -0.35; prom.position.set(260, 0.8, 330); S.add(prom);
plane(560, 560, M.plaza, 0, 0.3, 0);
const park = new T.Mesh(new T.CircleGeometry(150, 64), M.grass); park.rotation.x = -Math.PI / 2; park.position.set(0, 0.5, 0); park.receiveShadow = true; S.add(park);

// ================= roads: Sheikh Zayed Road (north of the Burj), a grid around Downtown
const ROADS = [];
function road(x0, z0, x1, z1, w, lanes) {
  const dx = x1 - x0, dz = z1 - z0, L = Math.hypot(dx, dz), a = Math.atan2(dz, dx);
  plane(L, w, M.asphalt, (x0 + x1) / 2, 0.4, (z0 + z1) / 2, -a);
  for (const side of [-1, 1]) plane(L, 0.6, new T.MeshBasicMaterial({ color: P.lane }), (x0 + x1) / 2 - Math.sin(a) * side * (w / 2 - 2), 0.5, (z0 + z1) / 2 + Math.cos(a) * side * (w / 2 - 2), -a);
  ROADS.push({ x0, z0, x1, z1, w, lanes, a, L });
}
const SZR = -700;
road(-14000, SZR, 14000, SZR, 64, 12); road(-14000, -250, 14000, -250, 26, 4); road(-14000, 1400, 14000, 1400, 30, 6);
road(700, SHORE, 700, 9000, 30, 6); road(-800, SHORE, -800, 9000, 26, 4); road(2200, SHORE, 2200, 9000, 26, 4);

// ================= instanced palms, lamps, villas
function palmGeo() {
  const parts = [];
  const trunk = new T.CylinderGeometry(0.35, 0.55, 12, 6); trunk.translate(0, 6, 0); parts.push([trunk, 0]);
  for (let i = 0; i < 8; i++) { const l = new T.ConeGeometry(0.9, 6.5, 4); l.rotateZ(Math.PI / 2 + 0.55); l.translate(3.1, 11.2, 0); l.rotateY(i * Math.PI / 4); parts.push([l, 1]); }
  return parts;
}
function instanced(parts, mats, n) { return parts.map(([g, mi]) => { const m = new T.InstancedMesh(g, mats[mi], n); m.castShadow = true; m.receiveShadow = true; S.add(m); return m; }); }
const PALMS = []; const palmSpots = [];
for (let x = -9000; x < 9000; x += 22) { palmSpots.push([x, SZR - 40]); palmSpots.push([x, SZR + 40]); palmSpots.push([x, SZR]); }
for (let a = 0; a < Math.PI * 2; a += 0.05) palmSpots.push([260 + Math.cos(a) * 460 * Math.cos(-0.35) - Math.sin(a) * 200 * Math.sin(-0.35), 330 + Math.cos(a) * 460 * Math.sin(-0.35) + Math.sin(a) * 200 * Math.cos(-0.35)]);
for (let a = 0; a < Math.PI * 2; a += 0.09) palmSpots.push([Math.cos(a) * 165, Math.sin(a) * 165]);
const palmMeshes = instanced(palmGeo(), [new T.MeshStandardMaterial({ color: 0x8a6b4a, roughness: 0.9 }), new T.MeshStandardMaterial({ color: P.palm, roughness: 0.8, side: T.DoubleSide })], palmSpots.length + 900);
{ const d = new T.Object3D(); let i = 0; const put = (x, z, s) => { d.position.set(x, 0, z); d.rotation.y = rnd() * 6; d.scale.setScalar(s); d.updateMatrix(); palmMeshes.forEach((m) => m.setMatrixAt(i, d.matrix)); i++; };
  palmSpots.forEach(([x, z]) => put(x, z, 0.9 + rnd() * 0.4));
  // Palm Jumeirah palms placed later fill the rest
  window.__palmPut = put; window.__palmI = () => i; }

const lampGeo = new T.SphereGeometry(1.1, 8, 6), poleGeo = new T.CylinderGeometry(0.15, 0.2, 10, 5);
const lampSpots = []; for (const r of ROADS) for (let s = 0; s < r.L; s += 45) for (const side of [-1, 1]) lampSpots.push([r.x0 + Math.cos(r.a) * s - Math.sin(r.a) * side * (r.w / 2 + 3), r.z0 + Math.sin(r.a) * s + Math.cos(r.a) * side * (r.w / 2 + 3)]);
const LAMPS = new T.InstancedMesh(lampGeo, M.lamp, lampSpots.length), POLES = new T.InstancedMesh(poleGeo, M.steel, lampSpots.length);
{ const d = new T.Object3D(); lampSpots.forEach(([x, z], i) => { d.position.set(x, 10, z); d.updateMatrix(); LAMPS.setMatrixAt(i, d.matrix); d.position.y = 5; d.updateMatrix(); POLES.setMatrixAt(i, d.matrix); }); }
S.add(LAMPS); S.add(POLES);

// ================= Burj Khalifa: Y plan, three wings stepping back in a spiral, hexagonal core, spire, beacon
const BURJ = new T.Group(); S.add(BURJ);
function wingShape(len, wid) { const s = new T.Shape(), r = wid / 2; s.moveTo(-r, 0); s.lineTo(-r, len - r); s.absarc(0, len - r, r, Math.PI, 0, true); s.lineTo(r, 0); s.lineTo(-r, 0); return s; }
(function () {
  for (let w = 0; w < 3; w++) {
    let y = 0;
    for (let k = 0; k < 10; k++) {
      const top = Math.min(600, 170 + k * 46 + w * 15.5);
      const len = 58 * Math.pow(1 - k / 10.5, 0.85) + 8, wid = 25 * Math.pow(1 - k / 14, 0.6) + 4;
      const g = new T.ExtrudeGeometry(wingShape(len, wid), { depth: top - y, bevelEnabled: true, bevelThickness: 0.8, bevelSize: 0.8, bevelSegments: 2, curveSegments: 20 });
      g.rotateX(-Math.PI / 2); g.translate(0, y, 0); uvScale(g, 1 / 7, 1 / 7);
      const m = shadow(new T.Mesh(g, burjMat)); m.rotation.y = w * 2 * Math.PI / 3 + Math.PI / 2; BURJ.add(m);
      // setback terrace rim in brushed steel
      const rim = new T.Mesh(new T.ExtrudeGeometry(wingShape(len + 1.2, wid + 1.2), { depth: 1.6, bevelEnabled: false }), M.steel); rim.geometry.rotateX(-Math.PI / 2); rim.geometry.translate(0, top - 1, -0.6); rim.rotation.y = m.rotation.y; BURJ.add(rim);
      y = top;
    }
  }
  const core = shadow(new T.Mesh(uvScale(new T.CylinderGeometry(9, 15, 660, 6, 8), 2, 20), burjMat)); core.position.y = 330; BURJ.add(core);
  const c2 = shadow(new T.Mesh(uvScale(new T.CylinderGeometry(5.5, 9, 80, 6), 1, 4), burjMat)); c2.position.y = 700; BURJ.add(c2);
  const sp = new T.Mesh(new T.CylinderGeometry(0.7, 5.5, 90, 16), M.chrome); sp.position.y = 785; BURJ.add(sp);
  for (let i = 0; i < 5; i++) { const ring = new T.Mesh(new T.TorusGeometry(4.6 - i * 0.8, 0.25, 6, 24), M.steel); ring.rotation.x = Math.PI / 2; ring.position.y = 745 + i * 14; BURJ.add(ring); }
  const tip = new T.Mesh(new T.SphereGeometry(1.8, 12, 8), M.beacon.clone()); tip.position.y = 829; BURJ.add(tip); BURJ.userData.tip = tip;
  // podium: lobby pavilions on the three sides, a reflecting pool ring
  for (let w = 0; w < 3; w++) { const a = w * 2 * Math.PI / 3 + Math.PI / 2 + Math.PI / 3; const p = box(34, 9, 20, M.white, Math.cos(a) * 82, 4.5, Math.sin(a) * 82, BURJ); p.rotation.y = -a; }
  const pool = new T.Mesh(new T.RingGeometry(92, 104, 72), M.lake); pool.rotation.x = -Math.PI / 2; pool.position.y = 0.7; BURJ.add(pool);
})();
// floor highlight bands (clipped copies of the cladding)
const up = new T.SpotLight(0xeaf3ff, 1.6e6, 1800, 0.42, 0.9, 2); up.position.set(0, 2, 360); up.target.position.set(0, 420, 0); S.add(up); S.add(up.target);
const BANDS = [];
for (let i = 0; i < 6; i++) {
  const lo = new T.Plane(new T.Vector3(0, 1, 0), 0), hi = new T.Plane(new T.Vector3(0, -1, 0), 0);
  const m = new T.MeshStandardMaterial({ color: 0xffffff, emissive: 0xffffff, emissiveIntensity: 1, roughness: 0.4, transparent: true, opacity: 0, clippingPlanes: [lo, hi], depthWrite: false });
  const g = new T.Group(); BURJ.children.forEach((c) => { if (c.material === burjMat) { const k = new T.Mesh(c.geometry, m); k.position.copy(c.position); k.rotation.copy(c.rotation); k.scale.setScalar(1.03); g.add(k); } });
  g.visible = false; S.add(g); BANDS.push({ g, m, lo, hi });
}

// ================= Burj window cleaning: 12 cradles (3 wings x 4) on cables from rooftop tracks, cleaners, rope climbers near the top
const WIN = { g: [], climbers: [] };
(function () {
  const wingLen = (w, y) => { for (let k = 0; k < 10; k++) { const top = Math.min(600, 170 + k * 46 + w * 15.5); if (y < top) return 58 * Math.pow(1 - k / 10.5, 0.85) + 8; } return 12; };
  WIN.wingLen = wingLen;
  const cradleM = new T.MeshStandardMaterial({ color: 0xe9eef2, metalness: 0.5, roughness: 0.35 }), orange = new T.MeshStandardMaterial({ color: 0xff8a2a, roughness: 0.6, emissive: 0x552200, emissiveIntensity: 0.4 });
  const cableM = new T.MeshBasicMaterial({ color: 0x2b2f35 });
  for (let wg = 0; wg < 3; wg++) for (let i = 0; i < 4; i++) {
    const a = wg * 2 * Math.PI / 3 + Math.PI / 2, dir = new T.Vector3(-Math.sin(a), 0, -Math.cos(a)), side = new T.Vector3(Math.cos(a), 0, -Math.sin(a));
    const g = new T.Group(); S.add(g);
    const c = new T.Group(); g.add(c);
    add(shadow(new T.Mesh(new T.BoxGeometry(7, 1.2, 2.6), cradleM)), 0, 0, 0, c); add(new T.Mesh(new T.BoxGeometry(7, 1.1, 0.15), orange), 0, 1.1, 1.2, c);
    for (const x of [-3.4, 3.4]) add(new T.Mesh(new T.BoxGeometry(0.15, 1.1, 2.6), cradleM), x, 1.1, 0, c);
    for (const x of [-1.6, 1.6]) { add(new T.Mesh(new T.CapsuleGeometry(0.32, 1.0, 4, 8), orange), x, 1.4, 0, c); add(new T.Mesh(new T.SphereGeometry(0.3, 8, 6), new T.MeshStandardMaterial({ color: 0xffffff })), x, 2.3, 0, c); }
    const cab = add(new T.Mesh(new T.CylinderGeometry(0.06, 0.06, 1, 4), cableM), 0, 0, 0, g); const cab2 = add(new T.Mesh(new T.CylinderGeometry(0.06, 0.06, 1, 4), cableM), 0, 0, 0, g);
    c.scale.setScalar(1.7); WIN.g.push({ g, c, cab, cab2, wg, i, dir, side, a });
  }
  // rooftop-style rails at levels 40, 73 and 109 (horizontal tracks on the wing tips)
  for (const y of [151, 276, 412]) for (let wg = 0; wg < 3; wg++) { const a = wg * 2 * Math.PI / 3 + Math.PI / 2, L = wingLen(wg, y - 1); const r = new T.Mesh(new T.BoxGeometry(26, 1.4, 1.4), M.steel); r.position.set(-Math.sin(a) * (L + 1.2), y, -Math.cos(a) * (L + 1.2)); r.rotation.y = a; S.add(r); }
  // rope access climbers near the top of the core
  for (let i = 0; i < 4; i++) { const g = new T.Group(); S.add(g); add(new T.Mesh(new T.CapsuleGeometry(0.3, 0.9, 4, 8), new T.MeshStandardMaterial({ color: 0xff8a2a, emissive: 0x552200, emissiveIntensity: 0.5 })), 0, 0, 0, g);
    g.children[0].scale.setScalar(2.4); const rope = add(new T.Mesh(new T.CylinderGeometry(0.12, 0.12, 1, 4), new T.MeshBasicMaterial({ color: 0xf2f2f2 })), 0, 0, 0, g); WIN.climbers.push({ g, rope, a: i * Math.PI / 2 + 0.3 }); }
})();
// ================= towers
const TOWERS = new T.Group(); S.add(TOWERS); const BEACONS = [];
function crown(g, h, w, d, kind) {
  if (kind === 0) { const c = box(w * 0.82, h * 0.05, d * 0.82, TM[3], 0, h + h * 0.025, 0, g); const f = box(w * 0.6, h * 0.04, d * 0.6, M.steel, 0, h * 1.07, 0, g); }
  if (kind === 1) { const r = new T.Mesh(new T.CylinderGeometry(Math.max(w, d) * 0.42, Math.max(w, d) * 0.5, h * 0.04, 32), M.steel); r.position.y = h * 1.02; g.add(r); const a = new T.Mesh(new T.CylinderGeometry(0.4, 1.0, h * 0.1, 6), M.steel); a.position.y = h * 1.09; g.add(a); }
  if (kind === 2) { const fin = box(w * 0.1, h * 0.16, d * 0.9, M.steel, w * 0.35, h * 1.08, 0, g); }
  if (h > 180) { const b = new T.Mesh(new T.SphereGeometry(1.4, 8, 6), M.beacon); b.position.y = h * (kind === 1 ? 1.12 : 1.1); g.add(b); BEACONS.push(b); }
}
function tower(x, z, h, w, d, shape, mat, rot = 0) {
  const g = new T.Group(); g.position.set(x, 0, z); g.rotation.y = rot; let geo;
  if (shape === 'cyl') geo = new T.CylinderGeometry(w * 0.5, w * 0.52, h, 32, 1);
  else if (shape === 'oval') { const s = new T.Shape(); s.absellipse(0, 0, w / 2, d / 2, 0, Math.PI * 2); geo = new T.ExtrudeGeometry(s, { depth: h, bevelEnabled: false, curveSegments: 32 }); geo.rotateX(-Math.PI / 2); geo.translate(0, -h / 2, 0); }
  else if (shape === 'twist') { geo = new T.BoxGeometry(w, h, d, 1, 40, 1); const p = geo.attributes.position, v = new T.Vector3(); for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); const a = (v.y / h + 0.5) * Math.PI / 2; const c = Math.cos(a), s = Math.sin(a); p.setXYZ(i, v.x * c - v.z * s, v.y, v.x * s + v.z * c); } geo.computeVertexNormals(); }
  else if (shape === 'step') { geo = new T.BoxGeometry(w, h * 0.7, d); geo.translate(0, -h * 0.15, 0); const up = shadow(new T.Mesh(uvScale(new T.BoxGeometry(w * 0.72, h * 0.3, d * 0.72), w * 0.72 / 32, h * 0.3 / 32), mat)); up.position.y = h * 0.85; g.add(up); }
  else geo = new T.BoxGeometry(w, h, d);
  uvScale(geo, Math.max(w, d) / 32, h / 32);
  const m = shadow(new T.Mesh(geo, mat)); m.position.y = h / 2; g.add(m);
  // podium base
  if (h > 90) box(w * 1.5, 12, d * 1.5, M.stone, 0, 6, 0, g);
  crown(g, h, w, d, shape === 'cyl' ? 1 : (rnd() * 3) | 0);
  TOWERS.add(g); return g;
}
const free = (x, z) => Math.hypot(x - 1150, z + 250) > 520 && Math.hypot(x, z) > 300 && Math.hypot(x - 260, (z - 330) * 2.3) > 560 && Math.abs(z - SZR) > 60 && z > SHORE + 120 && Math.hypot(x, z - 700) > 300;
// Sheikh Zayed Road: the famous two walls of towers
for (let x = -9000; x < 9000; x += 58 + rnd() * 50) for (const side of [-1, 1]) {
  const z = SZR + side * (80 + rnd() * 40), far = Math.abs(x) / 9000, h = 120 + Math.pow(rnd(), 1.3) * 300 * (1 - far * 0.5) + (Math.abs(x) < 2500 ? 50 : 0);
  if (Math.abs(x - 1500) < 90 || Math.abs(x - 1850) < 110) continue;
  const r = rnd(); tower(x, z, h, 30 + rnd() * 18, 28 + rnd() * 16, r < 0.22 ? 'cyl' : r < 0.32 ? 'oval' : r < 0.42 ? 'step' : 'box', TM[(rnd() * 6) | 0], rnd() < 0.3 ? 0.3 : 0);
}
// Downtown and Business Bay
for (let i = 0; i < 220; i++) {
  const a = rnd() * Math.PI * 2, r = 380 + Math.pow(rnd(), 0.8) * 2600, x = Math.cos(a) * r, z = Math.sin(a) * r * 0.85 + 300;
  if (!free(x, z)) continue;
  const h = 60 + Math.pow(rnd(), 1.8) * 300 * (1 - r / 3400); const q = rnd();
  tower(x, z, h, 26 + rnd() * 26, 24 + rnd() * 24, q < 0.2 ? 'cyl' : q < 0.3 ? 'oval' : q < 0.42 ? 'step' : 'box', TM[(rnd() * 6) | 0], rnd() * 0.6);
}
// low-rise carpet (villas and mid-rise) with lit windows
for (let i = 0; i < 380; i++) { const x = (rnd() - 0.5) * 26000, z = SHORE + 150 + rnd() * 14000; if (!free(x, z) || Math.hypot(x, z) < 3200) continue; tower(x, z, 10 + rnd() * 30, 24 + rnd() * 40, 24 + rnd() * 40, 'box', TM[2]); }
// Marina (far west) with Cayan Tower
for (let i = 0; i < 80; i++) { const x = -9600 + (rnd() - 0.5) * 1800, z = SHORE + 150 + rnd() * 900; const q = rnd(); tower(x, z, 150 + rnd() * 260, 28 + rnd() * 14, 28 + rnd() * 14, q < 0.4 ? 'cyl' : q < 0.6 ? 'oval' : 'box', TM[(rnd() * 6) | 0]); }
tower(-9300, SHORE + 400, 306, 34, 34, 'twist', TM[1]);   // Cayan Tower

// ================= landmarks
const LM = {};
// Dubai Mall: long low curved mall south of the lake, with a sandstone facade and a glass atrium
(function () {
  const g = new T.Group(); g.position.set(260, 0, 760); S.add(g);
  const sh = new T.Shape(); sh.moveTo(-520, 0); sh.quadraticCurveTo(0, -140, 520, 0); sh.lineTo(520, 160); sh.lineTo(-520, 160); sh.closePath();
  const geo = new T.ExtrudeGeometry(sh, { depth: 32, bevelEnabled: true, bevelSize: 2, bevelThickness: 2 }); geo.rotateX(-Math.PI / 2);
  const roof = canvasTex(256, 256, (c, W2, H2) => { c.fillStyle = '#e2d2b4'; c.fillRect(0, 0, W2, H2); c.fillStyle = 'rgba(120,170,190,0.85)'; for (let x = 8; x < W2; x += 32) c.fillRect(x, 20, 16, H2 - 40); c.fillStyle = 'rgba(190,150,80,0.6)'; for (let y = 0; y < H2; y += 64) c.fillRect(0, y, W2, 3); });
  const em = canvasTex(256, 256, (c, W2, H2) => { c.fillStyle = '#000'; c.fillRect(0, 0, W2, H2); c.fillStyle = 'rgba(255,215,150,0.7)'; for (let x = 8; x < W2; x += 32) c.fillRect(x, 20, 16, H2 - 40); });
  roof.repeat.set(1 / 120, 1 / 120); em.repeat.set(1 / 120, 1 / 120);
  shadow(add(new T.Mesh(geo, [new T.MeshStandardMaterial({ color: 0xffffff, map: roof, emissive: 0xffffff, emissiveMap: em, emissiveIntensity: 0.5, roughness: 0.6 }), new T.MeshStandardMaterial({ color: 0xd9c3a0, roughness: 0.7, emissive: 0xffc98a, emissiveIntensity: 0.15 })]), 0, 0, 0, g));
  const at = new T.Mesh(new T.CylinderGeometry(70, 70, 260, 32, 1, true, 0, Math.PI), new T.MeshPhysicalMaterial({ color: 0x9fd0de, metalness: 0.2, roughness: 0.05, transparent: true, opacity: 0.8, clearcoat: 1, emissive: 0xffe0b0, emissiveIntensity: 0.25 }));
  at.rotation.z = Math.PI / 2; at.position.set(0, 32, 60); g.add(at);
  LM.mall = g;
})();
// Address Downtown: curved tower with a stepped crown by the lake
(function () { const g = tower(620, 120, 302, 44, 30, 'oval', TM[3], -0.5); const c = new T.Mesh(new T.CylinderGeometry(10, 16, 60, 24), M.steel); c.position.y = 330; g.add(c); LM.address = g; })();
// Dubai Fountain: jets in the lake that dance
// Dubai Fountain (owner topic 21 Dec): 275 m long, five circles and two arcs, shooters fire up, oarsmen swing,
// 6,600 lights and 25 projectors. Lake frame: centre (260, 330), long axis rotated -0.35.
const JETS = []; const FT = {};
(function () {
  const geo = new T.CylinderGeometry(0.35, 1.5, 1, 8, 1, true); geo.translate(0, 0.5, 0);
  FT.mat = new T.MeshBasicMaterial({ color: 0xeaf7ff, transparent: true, opacity: 0.55, blending: T.AdditiveBlending, depthWrite: false });
  const add_ = (x, z, g, u) => JETS.push({ x, z, g, u });
  for (let i = 0; i <= 60; i++) { const u = i / 60, x = -137 + u * 274; add_(x, 36 * Math.sin(u * Math.PI), 'arcA', u); add_(x, -36 * Math.sin(u * Math.PI), 'arcB', u); }
  [-110, -55, 0, 55, 110].forEach((cx, ci) => { const r = [14, 18, 24, 18, 14][ci]; for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2; add_(cx + Math.cos(a) * r, Math.sin(a) * r, 'c' + ci, i / 14); } });
  FT.inst = new T.InstancedMesh(geo, FT.mat, JETS.length); S.add(FT.inst);
  FT.mist = new T.InstancedMesh(new T.SphereGeometry(1, 10, 8), new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.07, blending: T.AdditiveBlending, depthWrite: false }), JETS.length); S.add(FT.mist);
  FT.lights = new T.InstancedMesh(new T.CircleGeometry(2.2, 12), new T.MeshBasicMaterial({ color: 0xffe2a8, transparent: true, opacity: 0.9, blending: T.AdditiveBlending, depthWrite: false }), JETS.length); S.add(FT.lights);
  FT.w = (x, z) => [260 + x * Math.cos(-0.35) - z * Math.sin(-0.35), 330 + x * Math.sin(-0.35) + z * Math.cos(-0.35)];
  LM.jets = FT.inst;
})();
// Emirates Towers: two triangular towers with sloped tops
(function () {
  for (const [x, z, h, s] of [[1800, SZR + 140, 355, 46], [1920, SZR + 200, 309, 40]]) {
    const sh = new T.Shape(); sh.moveTo(0, s * 0.62); sh.lineTo(-s * 0.55, -s * 0.32); sh.lineTo(s * 0.55, -s * 0.32); sh.closePath();
    const g = new T.ExtrudeGeometry(sh, { depth: h, bevelEnabled: false }); g.rotateX(-Math.PI / 2); uvScale(g, 1 / 32, h / 32 / 10);
    // sloped crown: cut the top with a tilted wedge
    const pos = g.attributes.position; for (let i = 0; i < pos.count; i++) if (pos.getY(i) > h - 1) pos.setY(i, h - 40 + (pos.getZ(i) + s * 0.6) * 0.9);
    g.computeVertexNormals();
    const m = shadow(new T.Mesh(g, TM[0])); m.position.set(x, 0, z); m.rotation.y = 0.5; S.add(m);
    const sp = new T.Mesh(new T.CylinderGeometry(0.3, 1.2, 40, 6), M.steel); sp.position.set(x, h + 15, z); S.add(sp);
  }
})();
// Museum of the Future: silver torus with a window pattern, on a green mound
(function () {
  const tex = canvasTex(512, 128, (g, w, h) => { g.fillStyle = '#c9d2d8'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(40,60,75,0.8)'; g.lineWidth = 3; for (let i = 0; i < 70; i++) { g.beginPath(); const x = rnd() * w, y = rnd() * h; g.moveTo(x, y); g.bezierCurveTo(x + 20, y - 15, x + 40, y + 10, x + 70 * rnd(), y + 5); g.stroke(); } }, true);
  const em = canvasTex(512, 128, (g, w, h) => { g.fillStyle = '#000'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(255,220,160,0.9)'; g.lineWidth = 3; for (let i = 0; i < 70; i++) { g.beginPath(); const x = rnd() * w, y = rnd() * h; g.moveTo(x, y); g.bezierCurveTo(x + 20, y - 15, x + 40, y + 10, x + 70 * rnd(), y + 5); g.stroke(); } }, true);
  const mu = new T.Mesh(new T.TorusGeometry(36, 17, 32, 96), new T.MeshPhysicalMaterial({ color: 0xffffff, map: tex, emissive: 0xffffff, emissiveMap: em, emissiveIntensity: 0.8, metalness: 1, roughness: 0.15, clearcoat: 1, envMapIntensity: 1.6 }));
  mu.scale.set(1, 1.3, 0.85); mu.position.set(1500, 72, SZR + 120); mu.rotation.y = 0.35; shadow(mu); S.add(mu);
  const hill = new T.Mesh(new T.SphereGeometry(70, 32, 12, 0, Math.PI * 2, 0, Math.PI / 2), M.grass); hill.scale.set(1, 0.28, 1); hill.position.set(1500, 0, SZR + 120); S.add(hill);
  LM.museum = mu;
})();
// Dubai Frame: two gold towers joined by a glass bridge, with a filigree pattern
(function () {
  const tex = canvasTex(128, 512, (g, w, h) => { g.fillStyle = '#c9a23c'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(255,236,170,0.8)'; g.lineWidth = 2; for (let y = 0; y < h; y += 32) for (let x = 0; x < w; x += 32) { g.beginPath(); g.arc(x + 16, y + 16, 12, 0, 6.28); g.stroke(); g.beginPath(); g.moveTo(x, y + 16); g.lineTo(x + 32, y + 16); g.moveTo(x + 16, y); g.lineTo(x + 16, y + 32); g.stroke(); } });
  const mat = new T.MeshStandardMaterial({ color: 0xffffff, map: tex, metalness: 0.9, roughness: 0.3, envMapIntensity: 1.4 });
  const g = new T.Group(); g.position.set(3000, 0, 1800); g.rotation.y = -0.6; S.add(g);
  for (const x of [-48, 48]) shadow(add(new T.Mesh(new T.BoxGeometry(20, 150, 20), mat), x, 75, 0, g));
  shadow(add(new T.Mesh(new T.BoxGeometry(116, 18, 20), mat), 0, 150, 0, g));
  add(new T.Mesh(new T.BoxGeometry(76, 10, 16), new T.MeshPhysicalMaterial({ color: 0x9fd0de, transparent: true, opacity: 0.6, metalness: 0.2, roughness: 0.05 })), 0, 146, 0, g);
  LM.frame = g;
})();
// Burj Al Arab: white sail on its island, X brace, helipad, blue night glow
(function () {
  const g = new T.Group(); g.position.set(-5400, 0, SHORE - 650); g.rotation.y = 0.5; S.add(g);
  const isl = new T.Mesh(new T.CylinderGeometry(70, 82, 6, 48), M.stone); isl.position.y = 1; g.add(isl);
  const bridge = new T.Mesh(new T.BoxGeometry(10, 2, 300), M.white); bridge.position.set(0, 3, 220); g.add(bridge);
  const s = new T.Shape(); s.moveTo(-28, 0); s.quadraticCurveTo(110, 90, 6, 321); s.lineTo(-10, 321); s.lineTo(-28, 0);
  const sail = shadow(new T.Mesh(new T.ExtrudeGeometry(s, { depth: 70, bevelEnabled: true, bevelSize: 2, bevelThickness: 2, curveSegments: 32 }), new T.MeshPhysicalMaterial({ color: 0xffffff, roughness: 0.4, clearcoat: 0.5, emissive: 0xbfe2ff, emissiveIntensity: 0.35, side: T.DoubleSide })));
  sail.position.set(0, 0, -35); g.add(sail);
  const mast = shadow(new T.Mesh(new T.BoxGeometry(8, 330, 14), M.white)); mast.position.set(-24, 165, 0); g.add(mast);
  for (const sgn of [-1, 1]) { const b = new T.Mesh(new T.BoxGeometry(3, 240, 3), M.white); b.position.set(-30, 160, sgn * 30); b.rotation.x = sgn * 0.28; g.add(b); }
  const heli = new T.Mesh(new T.CylinderGeometry(12, 12, 1.5, 32), M.white); heli.position.set(40, 212, 0); g.add(heli);
  LM.sail = g;
})();
// Ain Dubai: observation wheel on Bluewaters
const WHEEL = new T.Group(); (function () {
  WHEEL.position.set(-9100, 0, SHORE - 500); S.add(WHEEL);
  const rim = new T.Group(); rim.position.y = 130; WHEEL.add(rim);
  rim.add(new T.Mesh(new T.TorusGeometry(115, 2.2, 8, 96), M.steel)); rim.add(new T.Mesh(new T.TorusGeometry(108, 1.2, 6, 96), M.blueLED));
  for (let i = 0; i < 32; i++) { const a = i / 32 * Math.PI * 2; const sp = new T.Mesh(new T.CylinderGeometry(0.4, 0.4, 112, 4), M.steel); sp.position.set(Math.cos(a) * 56, Math.sin(a) * 56, 0); sp.rotation.z = a + Math.PI / 2; rim.add(sp); const cab = new T.Mesh(new T.CapsuleGeometry(3, 6, 4, 8), new T.MeshPhysicalMaterial({ color: 0xcfe8f2, emissive: 0xffe7b8, emissiveIntensity: 0.6, roughness: 0.1 })); cab.rotation.z = Math.PI / 2; cab.position.set(Math.cos(a) * 119, Math.sin(a) * 119, 0); rim.add(cab); }
  for (const sgn of [-1, 1]) { const leg = new T.Mesh(new T.CylinderGeometry(2.5, 4, 150, 8), M.steel); leg.position.set(sgn * 40, 65, 0); leg.rotation.z = sgn * 0.3; WHEEL.add(leg); }
  WHEEL.userData.rim = rim;
  const isl = new T.Mesh(new T.CylinderGeometry(260, 280, 4, 48), M.stone); isl.position.y = 0; WHEEL.add(isl);
})();
// ================= Palm Jumeirah, real layout (owner 21 Dec: "structure is not right"):
// a 2 km trunk from the shore, 16 fronds fanning out from the trunk plus the spine, frond tips on a circle,
// and the crescent breakwater wrapping around the top with openings at both ends; Atlantis at the crescent apex.
const PALMX = -7300, PCZ = SHORE - 3000, PRH = 1700, CR0 = 2160, CR1 = 2300, PHI = 128 * Math.PI / 180;
const PP = (phi, r) => [PALMX + r * Math.sin(phi), PCZ - r * Math.cos(phi)];   // phi from north, clockwise seen from above
const PB = { fronds: [], hotels: [] };
(function () {
  const sandM = new T.MeshStandardMaterial({ color: 0xead3a2, roughness: 1 }), beachM = new T.MeshStandardMaterial({ color: 0xf3e2bd, roughness: 1 });
  const villa = new T.InstancedMesh(new T.BoxGeometry(16, 8, 13), new T.MeshStandardMaterial({ color: 0xffffff, roughness: 0.7, emissive: 0xffd9a0, emissiveIntensity: 0.25 }), 2600);
  const roof = new T.InstancedMesh(new T.BoxGeometry(17, 1.2, 14), new T.MeshStandardMaterial({ color: 0xffffff, roughness: 0.8 }), 2600);
  const pools = new T.InstancedMesh(new T.BoxGeometry(8, 0.6, 4), new T.MeshBasicMaterial({ color: 0x3fd6e8 }), 2600);
  S.add(villa); S.add(roof); S.add(pools); PB.villas = [villa, roof, pools];
  const VC = [0xf6efe3, 0xe9d8bf, 0xf2e6d6, 0xd9c7aa], RC = [0xb5643c, 0x9c5a3a, 0xd8cfc0, 0x6f6a64];
  const d = new T.Object3D(); let vi = 0;
  function strip(x0, z0, x1, z1, w, mat, y, h) { const L = Math.hypot(x1 - x0, z1 - z0), a = Math.atan2(z1 - z0, x1 - x0);
    const m = new T.Mesh(new T.BoxGeometry(L, h, w), mat); m.position.set((x0 + x1) / 2, y, (z0 + z1) / 2); m.rotation.y = -a; m.receiveShadow = true; S.add(m);
    const cap = new T.Mesh(new T.CylinderGeometry(w / 2, w / 2, h, 24), mat); cap.position.set(x1, y, z1); cap.receiveShadow = true; S.add(cap); return [m, cap]; }
  // trunk: from the shore bridge to the top of the crown
  const tTop = PCZ - PRH * 0.92;
  PB.fronds.push(...strip(PALMX, SHORE - 120, PALMX, tTop, 360, beachM, 0.4, 2), ...strip(PALMX, SHORE - 120, PALMX, tTop, 300, sandM, 1.6, 2.4));
  add(new T.Mesh(new T.BoxGeometry(40, 3, 240), M.white), PALMX, 3, SHORE - 10);
  // monorail down the middle of the trunk
  add(shadow(new T.Mesh(new T.BoxGeometry(5, 2, SHORE - 120 - tTop), M.white)), PALMX, 14, (SHORE - 120 + tTop) / 2);
  // apartment blocks along the trunk (the Shoreline and Golden Mile)
  for (let z = SHORE - 300; z > PCZ + 700; z -= 70) for (const sx of [-1, 1]) PB.hotels.push(tower(PALMX + sx * (95 + rnd() * 20), z, 30 + rnd() * 25, 40, 50, 'box', TM[(rnd() * 3) | 0 ? 2 : 5]));
  // 16 fronds fanning out: roots along the trunk, tips on the crown circle
  for (const side of [-1, 1]) for (let k = 0; k < 8; k++) {
    const phi = (14 + k * 16.5) * Math.PI / 180, rz = PCZ - PRH * 0.55 * Math.cos(phi), [tx, tz] = PP(side * phi, PRH);
    const x0 = PALMX + side * 150, z0 = rz;
    PB.fronds.push(...strip(x0, z0, tx, tz, 96, beachM, 0.4, 2), ...strip(x0, z0, tx, tz, 66, sandM, 1.6, 2.4));
    const gs = strip(x0, z0, tx, tz, 10, M.grass, 2.9, 0.2); PB.fronds.push(...gs);
    const L = Math.hypot(tx - x0, tz - z0), ux = (tx - x0) / L, uz = (tz - z0) / L, nx = -uz, nz = ux, ang = Math.atan2(uz, ux);
    for (let s = 40; s < L - 20; s += 26) for (const v of [-1, 1]) { if (vi >= 2600) break;
      const x = x0 + ux * s + nx * v * 19, z = z0 + uz * s + nz * v * 19;
      d.position.set(x, 6.8, z); d.rotation.set(0, -ang, 0); d.updateMatrix(); villa.setMatrixAt(vi, d.matrix); villa.setColorAt(vi, CLR(VC[(rnd() * 4) | 0]));
      d.position.y = 11.4; d.updateMatrix(); roof.setMatrixAt(vi, d.matrix); roof.setColorAt(vi, CLR(RC[(rnd() * 4) | 0]));
      d.position.set(x + nx * v * 13, 3.2, z + nz * v * 13); d.updateMatrix(); pools.setMatrixAt(vi, d.matrix); vi++;
    }
  }
  villa.count = roof.count = pools.count = vi;
  // hotels along the inside of the crescent
  for (let i = 0; i < 22; i++) { const phi = -1.95 + i * (3.9 / 21); if (Math.abs(phi) < 0.12) continue; const [x, z] = PP(phi, (CR0 + CR1) / 2); PB.hotels.push(tower(x, z, 28 + rnd() * 40, 70, 34, 'box', TM[(rnd() * 2) | 0 ? 1 : 5], -phi)); }
  // Atlantis at the apex of the crescent: twin wings, a central arch, the royal suite bridge on top
  const [ax, az] = PP(0, (CR0 + CR1) / 2); const at = new T.Group(); at.position.set(ax, 0, az); S.add(at);
  const pink = towerMat(2, 0xf3c3ae); pink.map = pink.map.clone(); pink.map.repeat.set(3, 3); pink.map.needsUpdate = true;
  for (const x of [-38, 38]) { shadow(add(new T.Mesh(new T.BoxGeometry(44, 100, 34), pink), x, 50, 0, at)); shadow(add(new T.Mesh(new T.BoxGeometry(110, 56, 30), pink), x * 2.6, 28, 0, at)); add(new T.Mesh(new T.ConeGeometry(14, 24, 4), M.gold), x, 112, 0, at); }
  const arch = new T.Mesh(new T.TorusGeometry(30, 7, 10, 32, Math.PI), pink); arch.position.y = 78; at.add(arch);
  shadow(add(new T.Mesh(new T.BoxGeometry(90, 16, 34), pink), 0, 114, 0, at));
  LM.atlantis = at;
})();
{ const n = window.__palmI(); palmMeshes.forEach((m) => { m.count = n; m.instanceMatrix.needsUpdate = true; }); }

// ================= Palm construction story pieces (rock breakwater, waves, rainbowing dredgers, crane barge)
(function () {
  const rockTex = canvasTex(256, 256, (g, w2, h2) => { g.fillStyle = '#8a8073'; g.fillRect(0, 0, w2, h2); for (let i = 0; i < 900; i++) { const v = 90 + rnd() * 90; g.fillStyle = `rgb(${v + 10},${v},${v - 12})`; g.beginPath(); g.ellipse(rnd() * w2, rnd() * h2, 3 + rnd() * 7, 2 + rnd() * 5, rnd() * 3, 0, 6.3); g.fill(); } });
  rockTex.repeat.set(40, 2);
  const th0 = Math.PI / 2 - PHI, th1 = Math.PI / 2 + PHI;   // shape angles: theta = 90 deg minus phi
  const sh = new T.Shape(); sh.absarc(0, 0, CR1, th0, th1, false); sh.absarc(0, 0, CR0, th1, th0, true);
  const cg = new T.ExtrudeGeometry(sh, { depth: 8, bevelEnabled: true, bevelThickness: 2, bevelSize: 14, bevelSegments: 3, curveSegments: 128 }); cg.rotateX(-Math.PI / 2);
  const cres = shadow(new T.Mesh(cg, [new T.MeshStandardMaterial({ color: 0xead3a2, roughness: 1 }), new T.MeshStandardMaterial({ color: 0xffffff, map: rockTex, roughness: 0.95 })]));
  cres.position.set(PALMX, -6, PCZ); S.add(cres); PB.cres = cres;
  const n = 2200, bm = new T.InstancedMesh(new T.IcosahedronGeometry(4, 0), new T.MeshStandardMaterial({ color: 0x8f8476, roughness: 0.95, flatShading: true }), n); PB.rocks = []; PB.d = new T.Object3D();
  for (let i = 0; i < n; i++) { const phi = -PHI + 2 * PHI * (i / n), [x, z] = PP(phi, CR1 + 8 + rnd() * 14); PB.rocks.push([x, z, 0.6 + rnd() * 0.9, rnd() * 6]); }
  S.add(bm); bm.castShadow = true; PB.boulders = bm;
  PB.waves = []; for (let i = 0; i < 4; i++) { const m = new T.Mesh(new T.RingGeometry(1, 1.005, 200, 1, th0, th1 - th0), new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0, depthWrite: false, side: T.DoubleSide })); m.rotation.x = -Math.PI / 2; m.position.set(PALMX, 0.2, PCZ); S.add(m); PB.waves.push(m); }
  const foam = new T.Mesh(new T.RingGeometry(CR1 + 10, CR1 + 34, 200, 1, th0, th1 - th0), new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.5, depthWrite: false, side: T.DoubleSide })); foam.rotation.x = -Math.PI / 2; foam.position.set(PALMX, 0.25, PCZ); S.add(foam); PB.foam = foam;
  PB.ships = []; const hull = new T.MeshPhysicalMaterial({ color: 0xc23b2f, roughness: 0.5, clearcoat: 0.4 }), deckM = new T.MeshStandardMaterial({ color: 0xf2efe8 });
  const jetM = new T.MeshStandardMaterial({ color: 0xe7c98e, roughness: 1, transparent: true, opacity: 0.95 });
  PB.shipPos = [[PALMX - 1950, PCZ + 150, Math.PI], [PALMX + 1950, PCZ - 250, 0]];
  for (const [sx, sz, ry] of PB.shipPos) { const g = new T.Group(); g.position.set(sx, 0, sz); g.rotation.y = ry; S.add(g);
    add(shadow(new T.Mesh(new T.BoxGeometry(120, 10, 26), hull)), 0, 4, 0, g); add(new T.Mesh(new T.BoxGeometry(30, 16, 22), deckM), 40, 16, 0, g); add(new T.Mesh(new T.CylinderGeometry(2, 2, 14, 8), deckM), 48, 30, 0, g);
    const jet = new T.InstancedMesh(new T.SphereGeometry(11, 8, 6), jetM, 60); g.add(jet); PB.ships.push({ g, jet }); }
  const [bx, bz] = PP(-50 * Math.PI / 180, CR1 + 110); PB.barge = [bx, bz];
  const cb = new T.Group(); cb.position.set(bx, 0, bz); cb.rotation.y = 50 * Math.PI / 180; S.add(cb);
  add(shadow(new T.Mesh(new T.BoxGeometry(60, 6, 30), new T.MeshStandardMaterial({ color: 0x3a4652, roughness: 0.6 }))), 0, 2, 0, cb);
  const boom = new T.Group(); boom.position.set(10, 6, 0); cb.add(boom); const yel = new T.MeshStandardMaterial({ color: 0xf2b632, roughness: 0.5, metalness: 0.3 });
  add(new T.Mesh(new T.BoxGeometry(12, 12, 12), yel), 0, 6, 0, boom); const arm = add(new T.Mesh(new T.BoxGeometry(3, 3, 80), yel), 0, 30, -30, boom); arm.rotation.x = 0.7;
  const cable = add(new T.Mesh(new T.CylinderGeometry(0.25, 0.25, 1, 4), M.steel), 0, 0, 0, boom); const rock = add(new T.Mesh(new T.IcosahedronGeometry(6, 0), new T.MeshStandardMaterial({ color: 0x8f8476, flatShading: true })), 0, 0, 0, boom);
  PB.crane = { cb, boom, cable, rock };
  window.PALM = { PX: PALMX, CZ: PCZ, RH: PRH, R0: CR0, R1: CR1, barge: PB.barge, ships: PB.shipPos, pp: PP };
})();

// ================= life: traffic, metro, boats
const LANE = 3.6, NC = 900;
const carBody = new T.InstancedMesh(new T.BoxGeometry(4.6, 1.5, 1.9), new T.MeshPhysicalMaterial({ color: 0xffffff, metalness: 0.6, roughness: 0.3, clearcoat: 1 }), NC);
const carHead = new T.InstancedMesh(new T.BoxGeometry(0.3, 0.4, 1.6), M.head, NC), carTail = new T.InstancedMesh(new T.BoxGeometry(0.3, 0.4, 1.6), M.tail, NC);
S.add(carBody); S.add(carHead); S.add(carTail);
const CARCOL = [0xf4f4f2, 0x1b1d22, 0x9aa3ab, 0x2b3f5c, 0x7a1f24, 0xd6cbb2];
const CARS = []; for (let i = 0; i < NC; i++) { const r = ROADS[i % 3 === 0 ? 0 : (rnd() * ROADS.length) | 0]; const lanes = r.lanes, lane = (rnd() * lanes) | 0; CARS.push({ r, lane, off: rnd() * r.L, v: 18 + rnd() * 10 }); carBody.setColorAt(i, CLR(CARCOL[(rnd() * 6) | 0])); }
const TRAIN = new T.Group(); (function () {
  const via = shadow(new T.Mesh(new T.BoxGeometry(28000, 2.5, 9), M.white)); via.position.set(0, 13, SZR + 52); S.add(via);
  const pil = new T.InstancedMesh(new T.CylinderGeometry(1.4, 1.8, 13, 8), M.white, 500); const d = new T.Object3D(); for (let i = 0; i < 500; i++) { d.position.set(-14000 + i * 56, 6.5, SZR + 52); d.updateMatrix(); pil.setMatrixAt(i, d.matrix); } S.add(pil);
  // Dubai Metro car (Red Line style): white and silver shell, continuous dark glass window band, grey skirt, bogies
  const body = new T.MeshPhysicalMaterial({ color: 0xf4f6f7, metalness: 0.15, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.08, emissive: 0x3a3f44, emissiveIntensity: 0.6 });
  const glassB = new T.MeshPhysicalMaterial({ color: 0x0b1118, metalness: 0.5, roughness: 0.06, clearcoat: 1 });
  const skirt = new T.MeshStandardMaterial({ color: 0x5d646b, roughness: 0.6 }), dark = new T.MeshStandardMaterial({ color: 0x1a1d21, roughness: 0.7 });
  const inner = new T.MeshBasicMaterial({ color: 0xffe7c2 }), doorM = new T.MeshStandardMaterial({ color: 0xc9ced3, metalness: 0.2, roughness: 0.4, emissive: 0x30353a, emissiveIntensity: 0.5 });
  const sec = new T.Shape(); const hw = 1.5, hh = 1.75, r = 0.55;
  sec.moveTo(-hw + r, -hh); sec.lineTo(hw - r, -hh); sec.quadraticCurveTo(hw, -hh, hw, -hh + r); sec.lineTo(hw, hh - r); sec.quadraticCurveTo(hw, hh, hw - r, hh); sec.lineTo(-hw + r, hh); sec.quadraticCurveTo(-hw, hh, -hw, hh - r); sec.lineTo(-hw, -hh + r); sec.quadraticCurveTo(-hw, -hh, -hw + r, -hh);
  const carG = new T.ExtrudeGeometry(sec, { depth: 21, bevelEnabled: false, curveSegments: 6 }); carG.rotateY(Math.PI / 2); carG.translate(-10.5, 0, 0);
  for (let i = 0; i < 5; i++) {
    const x = i * 23; shadow(add(new T.Mesh(carG, body), x, 0, 0, TRAIN));
    for (const sd of [-1, 1]) {
      add(new T.Mesh(new T.BoxGeometry(20.2, 1.15, 0.06), glassB), x, 0.55, sd * 1.52, TRAIN);
      add(new T.Mesh(new T.BoxGeometry(19.4, 0.5, 0.02), inner), x, 0.45, sd * 1.49, TRAIN).material = new T.MeshBasicMaterial({ color: 0xffe7c2, transparent: true, opacity: 0.18 });
      for (let d = 0; d < 4; d++) { add(new T.Mesh(new T.BoxGeometry(1.5, 2.6, 0.05), doorM), x - 7.5 + d * 5, -0.15, sd * 1.53, TRAIN); add(new T.Mesh(new T.BoxGeometry(1.3, 1.0, 0.07), glassB), x - 7.5 + d * 5, 0.5, sd * 1.535, TRAIN); }
      add(new T.Mesh(new T.BoxGeometry(21, 0.45, 0.05), skirt), x, -1.5, sd * 1.5, TRAIN);
    }
    add(new T.Mesh(new T.BoxGeometry(18, 0.35, 2.4), skirt), x, 1.85, 0, TRAIN);
    for (const bx of [-7, 7]) add(new T.Mesh(new T.BoxGeometry(3, 0.8, 2.6), dark), x + bx, -2.1, 0, TRAIN);
    if (i < 4) add(new T.Mesh(new T.BoxGeometry(2.2, 3.0, 2.7), dark), x + 11.5, -0.05, 0, TRAIN);
  }
  TRAIN.position.set(0, 16.5, SZR + 52); S.add(TRAIN);
  // stations: gold shell pods
  const ribT = canvasTex(64, 512, (g, w2, h2) => { g.fillStyle = '#c9a25a'; g.fillRect(0, 0, w2, h2); for (let y = 0; y < h2; y += 32) { g.fillStyle = '#e7c98a'; g.fillRect(0, y, w2, 6); g.fillStyle = '#9c7a3e'; g.fillRect(0, y + 6, w2, 2); } });
  ribT.wrapS = ribT.wrapT = T.RepeatWrapping; ribT.repeat.set(8, 1);
  const shellM = new T.MeshPhysicalMaterial({ map: ribT, metalness: 0.75, roughness: 0.28, clearcoat: 0.6, side: T.DoubleSide });
  for (const x of [-2600, 0, 2600]) { const st = new T.Group(); st.position.set(x, 12, SZR + 52); S.add(st);
    const sh = new T.Mesh(new T.SphereGeometry(1, 48, 16, 0, Math.PI * 2, 0, Math.PI / 2), shellM); sh.scale.set(58, 15, 17); shadow(add(sh, 0, 1.2, 0, st));
    add(new T.Mesh(new T.BoxGeometry(110, 1.2, 30), M.white), 0, 1.0, 0, st);
    for (const z of [-9.5, 9.5]) add(new T.Mesh(new T.BoxGeometry(100, 0.5, 5), new T.MeshStandardMaterial({ color: 0xd8dde1 })), 0, 2.2, z, st);
    const band = new T.Mesh(new T.CylinderGeometry(1, 1, 1, 48, 1, true), new T.MeshBasicMaterial({ color: 0xffe2a8, transparent: true, opacity: 0.55, side: T.DoubleSide })); band.scale.set(57.5, 1.2, 16.7); add(band, 0, 2.4, 0, st);
    for (let k = -2; k <= 2; k++) add(new T.Mesh(new T.BoxGeometry(6, 12, 12), M.white), k * 20, -6, 0, st); }
})();
const BOATS = []; (function () {
  const hull = new T.MeshPhysicalMaterial({ color: 0xffffff, roughness: 0.2, clearcoat: 1 }), deck = new T.MeshStandardMaterial({ color: 0x2b3a44 }), wakeM = new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.45, depthWrite: false });
  for (let i = 0; i < 26; i++) { const b = new T.Group(); const L = 18 + rnd() * 30;
    const h = new T.Mesh(new T.CapsuleGeometry(L * 0.12, L, 4, 10), hull); h.rotation.z = Math.PI / 2; h.scale.set(1, 1, 0.8); h.position.y = 1; b.add(h);
    add(new T.Mesh(new T.BoxGeometry(L * 0.45, L * 0.12, L * 0.16), deck), -L * 0.05, L * 0.16, 0, b);
    const w = new T.Mesh(new T.PlaneGeometry(L * 4, L * 0.5), wakeM); w.rotation.x = -Math.PI / 2; w.position.set(-L * 2.4, 0.3, 0); b.add(w);
    const x0 = -9000 + rnd() * 12000, z0 = SHORE - 200 - rnd() * 3000; b.position.set(x0, 0, z0); b.rotation.y = rnd() * Math.PI * 2; S.add(b); BOATS.push({ b, x0, z0, v: 4 + rnd() * 6 }); }
})();

// ================= Salik gate, green city water story, DIFC
const SALIK = new T.Group(); SALIK.position.set(-600, 0, SZR); S.add(SALIK);
(function () { for (const z of [-36, 36]) add(shadow(new T.Mesh(new T.BoxGeometry(2.4, 11, 2.4), M.steel)), 0, 5.5, z, SALIK);
  add(shadow(new T.Mesh(new T.BoxGeometry(3, 3, 76), M.steel)), 0, 11, 0, SALIK);
  for (let z = -30; z <= 30; z += 6) add(new T.Mesh(new T.BoxGeometry(0.6, 0.8, 2.2), M.blueLED), 1.6, 9.6, z, SALIK);
  add(new T.Mesh(new T.BoxGeometry(0.5, 3.4, 26), new T.MeshStandardMaterial({ color: 0x0f6a64, emissive: 0x1f9e8f, emissiveIntensity: 0.6 })), 1.8, 13.8, 0, SALIK); })();
const GW = {};
(function () {
  // green verges along Sheikh Zayed Road and the park strips
  for (const z of [SZR - 40, SZR + 40]) plane(28000, 14, M.grass, 0, 0.45, z);
  plane(28000, 8, M.grass, 0, 0.5, SZR);
  // desalination plant on the coast
  const dp = new T.Group(); dp.position.set(5200, 0, SHORE + 140); S.add(dp); GW.desal = dp;
  const hall = new T.MeshStandardMaterial({ color: 0xeef0f0, roughness: 0.6 }), blue = new T.MeshStandardMaterial({ color: 0x2b6cb0, roughness: 0.5 });
  for (let i = 0; i < 4; i++) { shadow(add(new T.Mesh(new T.BoxGeometry(220, 26, 40), hall), 0, 13, -80 + i * 52, dp)); add(new T.Mesh(new T.BoxGeometry(222, 4, 41), blue), 0, 22, -80 + i * 52, dp); }
  const stripe = canvasTex(32, 128, (g, w2, h2) => { for (let y = 0; y < h2; y += 32) { g.fillStyle = '#e8e8e8'; g.fillRect(0, y, w2, 16); g.fillStyle = '#c0392b'; g.fillRect(0, y + 16, w2, 16); } });
  for (let i = 0; i < 4; i++) { const st = shadow(new T.Mesh(new T.CylinderGeometry(5, 7, 150, 16), new T.MeshStandardMaterial({ map: stripe, roughness: 0.6 }))); st.position.set(-90 + i * 60, 75, 140); dp.add(st); }
  for (let i = 0; i < 5; i++) shadow(add(new T.Mesh(new T.CylinderGeometry(26, 26, 30, 32), hall), 140 + (i % 3) * 60, 15, -60 + ((i / 3) | 0) * 70, dp));
  // seawater intake pipes running into the sea
  for (let i = 0; i < 3; i++) { const pp = new T.Mesh(new T.CylinderGeometry(3, 3, 700, 12), new T.MeshStandardMaterial({ color: 0x5f6b75, metalness: 0.6, roughness: 0.4 })); pp.rotation.x = Math.PI / 2; pp.position.set(-40 + i * 40, 2, -480); dp.add(pp); }
  // treatment plant: round clarifiers with turning bridges, rectangular basins
  const tp = new T.Group(); tp.position.set(4300, 0, 2400); S.add(tp); GW.plant = tp; GW.bridges = [];
  const conc = new T.MeshStandardMaterial({ color: 0xd8d2c6, roughness: 0.85 }), tw = new T.MeshPhysicalMaterial({ color: 0x2f8f8a, normalMap: waterN, normalScale: new T.Vector2(0.3, 0.3), roughness: 0.15, clearcoat: 0.6 });
  for (let i = 0; i < 6; i++) { const x = -150 + (i % 3) * 110, z = -60 + ((i / 3) | 0) * 120;
    shadow(add(new T.Mesh(new T.CylinderGeometry(46, 46, 6, 48, 1, true), conc), x, 3, z, tp)); add(new T.Mesh(new T.CircleGeometry(45, 48), tw), x, 5, z, tp).rotation.x = -Math.PI / 2;
    const br = new T.Group(); br.position.set(x, 7, z); tp.add(br); add(new T.Mesh(new T.BoxGeometry(92, 1.6, 3), M.steel), 0, 0, 0, br); add(new T.Mesh(new T.CylinderGeometry(3, 3, 4, 12), M.steel), 0, 0, 0, br); GW.bridges.push(br); }
  for (let i = 0; i < 4; i++) { shadow(add(new T.Mesh(new T.BoxGeometry(160, 6, 34), conc), 220, 3, -90 + i * 50, tp)); const wt = add(new T.Mesh(new T.PlaneGeometry(156, 30), tw), 220, 5.5, -90 + i * 50, tp); wt.rotation.x = -Math.PI / 2; }
  shadow(add(new T.Mesh(new T.BoxGeometry(60, 18, 40), hall), -40, 9, 160, tp));
  // recycled water network: glowing pipes from the plant into the city, with flow
  const flow = canvasTex(256, 8, (g, w2, h2) => { const gr = g.createLinearGradient(0, 0, w2, 0); gr.addColorStop(0, 'rgba(60,220,230,0.15)'); gr.addColorStop(0.5, 'rgba(160,255,250,1)'); gr.addColorStop(1, 'rgba(60,220,230,0.15)'); g.fillStyle = gr; g.fillRect(0, 0, w2, h2); });
  GW.flow = flow; GW.pipes = [];
  const routes = [[[4300, 2400], [3000, 1600], [1500, 900], [400, 300], [0, 0]], [[4300, 2400], [3600, 900], [2400, SZR + 50], [0, SZR + 50], [-4000, SZR + 50]], [[4300, 2400], [1800, 2600], [-600, 2000], [-2600, 900], [-3800, SZR + 50]], [[4300, 2400], [5600, 900], [5000, SZR + 50], [8000, SZR + 50]]];
  routes.forEach((rt) => { const curve = new T.CatmullRomCurve3(rt.map(([x, z]) => new T.Vector3(x, 1.5, z))); const tex = flow.clone(); tex.needsUpdate = true; tex.wrapS = T.RepeatWrapping; tex.repeat.set(curve.getLength() / 300, 1);
    const m = new T.Mesh(new T.TubeGeometry(curve, 200, 16, 8, false), new T.MeshBasicMaterial({ color: 0xffffff, map: tex, transparent: true, opacity: 0, blending: T.AdditiveBlending, depthWrite: false }));
    S.add(m); GW.pipes.push({ m, tex, curve }); });
  // pumping stations along the routes
  GW.pumps = []; GW.pipes.forEach((p) => { for (let u = 0.2; u < 0.95; u += 0.25) { const q = p.curve.getPoint(u); const b = add(shadow(new T.Mesh(new T.BoxGeometry(14, 8, 10), hall)), q.x + 14, 4, q.z, S); const l = add(new T.Mesh(new T.SphereGeometry(3, 10, 8), new T.MeshBasicMaterial({ color: 0x6ff3ff, transparent: true, opacity: 0 })), q.x + 14, 10, q.z); GW.pumps.push({ b, l, u }); } });
  // sprinklers on the verges and in the park
  GW.spr = []; const sp = new T.InstancedMesh(new T.SphereGeometry(0.9, 6, 4), new T.MeshBasicMaterial({ color: 0xbff8ff, transparent: true, opacity: 0.9, depthWrite: false, blending: T.AdditiveBlending }), 6000); S.add(sp); GW.sprMesh = sp;
  for (let x = -1500; x <= 1500; x += 50) for (const z of [SZR - 40, SZR + 40]) GW.spr.push([x, z]);
  for (let a = 0; a < Math.PI * 2; a += 0.35) GW.spr.push([Math.cos(a) * 120, Math.sin(a) * 120]);
})();
// DIFC: The Gate (a square arch), towers around Gate Avenue, the courts, and a glowing boundary
const DIFC = {};
(function () {
  const gx = 1150, gz = SZR + 340, g = new T.Group(); g.position.set(gx, 0, gz); g.rotation.y = 0.0; S.add(g); DIFC.gate = g;
  const stone = new T.MeshPhysicalMaterial({ color: 0xd9cdb8, roughness: 0.55, clearcoat: 0.2, emissive: 0x4a3c2a, emissiveIntensity: 0.6 });
  const sh = new T.Shape(); sh.moveTo(-45, 0); sh.lineTo(45, 0); sh.lineTo(45, 86); sh.lineTo(-45, 86); sh.lineTo(-45, 0);
  const hole = new T.Path(); hole.moveTo(-24, 14); hole.lineTo(-24, 62); hole.lineTo(24, 62); hole.lineTo(24, 14); hole.lineTo(-24, 14); sh.holes.push(hole);
  const geo = new T.ExtrudeGeometry(sh, { depth: 86, bevelEnabled: false }); geo.translate(0, 0, -43);
  const gm = towerMat(1); gm.map = gm.map.clone(); gm.map.repeat.set(1 / 12, 1 / 12); gm.emissiveMap = gm.emissiveMap.clone(); gm.emissiveMap.repeat.set(1 / 12, 1 / 12);
  shadow(add(new T.Mesh(geo, gm), 0, 0, 0, g));
  shadow(add(new T.Mesh(new T.BoxGeometry(94, 3, 90), stone), 0, 87.5, 0, g)); add(new T.Mesh(new T.BoxGeometry(96, 1.2, 92), M.gold), 0, 89.4, 0, g);
  const glass = towerMat(3); for (const x of [-46, 46]) shadow(add(new T.Mesh(uvScale(new T.BoxGeometry(2, 84, 84), 3, 3), glass), x, 43, 0, g));
  add(new T.Mesh(new T.BoxGeometry(48, 1, 86), new T.MeshBasicMaterial({ color: 0xffd28a })), 0, 61.5, 0, g);
  // Gate Avenue towers
  tower(gx - 260, gz - 40, 300, 44, 44, 'box', TM[0]); tower(gx + 240, gz + 60, 326, 70, 26, 'box', TM[3]); tower(gx - 150, gz + 230, 240, 36, 36, 'cyl', TM[5]); tower(gx + 120, gz + 260, 200, 40, 30, 'step', TM[1]);
  // courts building: low stone hall with columns
  const ct = new T.Group(); ct.position.set(gx - 250, 0, gz + 150); ct.rotation.y = Math.PI; S.add(ct); DIFC.courts = ct;
  shadow(add(new T.Mesh(new T.BoxGeometry(110, 22, 50), stone), 0, 11, 0, ct)); shadow(add(new T.Mesh(new T.BoxGeometry(120, 4, 58), M.gold), 0, 24, 0, ct));
  for (let i = 0; i < 9; i++) shadow(add(new T.Mesh(new T.CylinderGeometry(1.6, 1.8, 20, 12), M.white), -48 + i * 12, 10, -28, ct));
  // boundary of the district: a glowing gold dashed outline
  const pts = [[gx - 420, gz - 220], [gx + 420, gz - 220], [gx + 420, gz + 400], [gx - 420, gz + 400], [gx - 420, gz - 220]].map(([x, z]) => new T.Vector3(x, 2, z));
  const dash = canvasTex(64, 8, (c2, w2, h2) => { c2.fillStyle = 'rgba(255,214,140,1)'; c2.fillRect(0, 0, 40, h2); });
  dash.repeat.set(60, 1); DIFC.dash = dash;
  DIFC.edge = new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts, false, 'catmullrom', 0.0), 400, 4, 6, false), new T.MeshBasicMaterial({ map: dash, color: 0xffffff, transparent: true, opacity: 0, blending: T.AdditiveBlending, depthWrite: false })); S.add(DIFC.edge);
  const fillM = new T.MeshBasicMaterial({ color: 0xffc860, transparent: true, opacity: 0, depthWrite: false, blending: T.AdditiveBlending });
  DIFC.fill = plane(840, 620, fillM, gx, 1.2, gz + 90);
})();

// ================= Metro control room (Al Rashidiya), a separate set far below the city
const OCC = {};
(function () {
  const g = new T.Group(); g.position.set(0, -40000, 0); g.visible = false; S.add(g); OCC.g = g;
  const floorM = new T.MeshStandardMaterial({ color: 0x1a2230, roughness: 0.4, metalness: 0.2 }), wallM = new T.MeshStandardMaterial({ color: 0x0e1520, roughness: 0.8 });
  add(new T.Mesh(new T.BoxGeometry(80, 1, 60), floorM), 0, -0.5, 0, g);
  const back = add(new T.Mesh(new T.BoxGeometry(80, 22, 1), wallM), 0, 11, -24, g);
  for (const x of [-40, 40]) add(new T.Mesh(new T.BoxGeometry(1, 22, 60), wallM), x, 11, 0, g);
  add(new T.Mesh(new T.BoxGeometry(80, 1, 60), wallM), 0, 22, 0, g);
  // the video wall: a network map that redraws every frame (red and green lines, stations, moving trains)
  const cv2 = document.createElement('canvas'); cv2.width = 2048; cv2.height = 640; OCC.cv = cv2; OCC.ctx = cv2.getContext('2d');
  OCC.tex = new T.CanvasTexture(cv2); OCC.tex.colorSpace = T.SRGBColorSpace; OCC.tex.wrapS = T.RepeatWrapping; OCC.tex.repeat.x = -1;
  const wall = new T.Mesh(new T.CylinderGeometry(30, 30, 12, 64, 1, true, Math.PI * 0.75, Math.PI * 0.5), new T.MeshBasicMaterial({ map: OCC.tex, side: T.BackSide }));
  wall.position.set(0, 10, 6); g.add(wall);
  const scr = new T.MeshBasicMaterial({ color: 0x7fd8ff }), deskM = new T.MeshStandardMaterial({ color: 0x2a3444, roughness: 0.5 }), person = new T.MeshStandardMaterial({ color: 0x3a4658, roughness: 0.7 }), head = new T.MeshStandardMaterial({ color: 0xc9a07a, roughness: 0.8 });
  for (let r = 0; r < 3; r++) for (let i = 0; i < 6; i++) { if (r * 6 + i >= 18) continue; const x = -20 + i * 8, z = -4 + r * 9;
    add(new T.Mesh(new T.BoxGeometry(6, 1.0, 2.2), deskM), x, 1.0, z, g);
    for (const dx of [-1.6, 0, 1.6]) { const m = add(new T.Mesh(new T.PlaneGeometry(1.4, 0.9), scr), x + dx, 2.1, z - 0.6, g); m.rotation.x = -0.15; }
    add(new T.Mesh(new T.CapsuleGeometry(0.35, 0.8, 4, 8), person), x, 1.6, z + 1.3, g); add(new T.Mesh(new T.SphereGeometry(0.26, 10, 8), head), x, 2.45, z + 1.3, g); }
  OCC.lamp = new T.PointLight(0x9fd0ff, 600, 90, 1.3); OCC.lamp.position.set(0, 14, -6); g.add(OCC.lamp); const l2 = new T.PointLight(0xffd9a8, 300, 70, 1.4); l2.position.set(0, 12, 20); g.add(l2);
  OCC.draw = (t) => { const c = OCC.ctx; c.fillStyle = '#06101c'; c.fillRect(0, 0, 2048, 640);
    c.strokeStyle = 'rgba(80,140,200,0.15)'; c.lineWidth = 1; for (let x = 0; x < 2048; x += 64) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, 640); c.stroke(); } for (let y = 0; y < 640; y += 64) { c.beginPath(); c.moveTo(0, y); c.lineTo(2048, y); c.stroke(); }
    const red = [[80, 520], [300, 470], [600, 420], [900, 330], [1150, 260], [1400, 200], [1650, 170], [1960, 120]], green = [[700, 90], [900, 180], [1080, 250], [1150, 260], [1260, 350], [1400, 470], [1620, 560]];
    const line = (pts, col) => { c.strokeStyle = col; c.lineWidth = 10; c.lineJoin = 'round'; c.beginPath(); pts.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.stroke(); };
    line(red, '#e0413a'); line(green, '#3cc36a');
    const along = (pts, u) => { const n = pts.length - 1, f = u * n, i = Math.min(n - 1, Math.floor(f)), k = f - i; return [pts[i][0] + (pts[i + 1][0] - pts[i][0]) * k, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * k]; };
    [[red, 35], [green, 20]].forEach(([pts, ns]) => { for (let i = 0; i <= ns; i++) { const [x, y] = along(pts, i / ns); c.fillStyle = '#ffffff'; c.beginPath(); c.arc(x, y, 6, 0, 7); c.fill(); } });
    [[red, 9], [green, 6]].forEach(([pts, nt], li) => { for (let i = 0; i < nt; i++) { const u = ((i / nt) + t * 0.01 * (i % 2 ? 1 : -1) + 5) % 1; const [x, y] = along(pts, u); c.fillStyle = '#ffd36a'; c.shadowColor = '#ffd36a'; c.shadowBlur = 16; c.fillRect(x - 10, y - 10, 20, 20); c.shadowBlur = 0; } });
    c.fillStyle = 'rgba(160,210,255,0.8)'; c.font = '28px sans-serif'; c.fillText('RED LINE', 90, 590); c.fillText('GREEN LINE', 1500, 610); OCC.tex.needsUpdate = true; };
})();
// metro: Dubai Metro cab ends, a raked white nose with a black glass face and LED headlights
(function () { const nose = new T.MeshPhysicalMaterial({ color: 0xf4f6f7, metalness: 0.15, roughness: 0.3, clearcoat: 1, emissive: 0x3a3f44, emissiveIntensity: 0.6 }), face = new T.MeshPhysicalMaterial({ color: 0x06090d, metalness: 0.6, roughness: 0.04, clearcoat: 1 });
  const hl = new T.MeshBasicMaterial({ color: 0xfff6de }), red = new T.MeshBasicMaterial({ color: 0xd8342c });
  const prof = new T.Shape(); prof.moveTo(0, -1.75); prof.lineTo(2.2, -1.75); prof.quadraticCurveTo(3.1, -1.7, 3.15, -0.9); prof.quadraticCurveTo(3.1, 0.6, 2.2, 1.35); prof.quadraticCurveTo(1.4, 1.75, 0, 1.75); prof.lineTo(0, -1.75);
  const ng = new T.ExtrudeGeometry(prof, { depth: 2.7, bevelEnabled: true, bevelThickness: 0.15, bevelSize: 0.15, bevelSegments: 4, curveSegments: 18 }); ng.translate(0, 0, -1.35);
  const fp = new T.Shape(); fp.moveTo(2.95, -0.55); fp.quadraticCurveTo(3.17, 0.0, 3.12, 0.35); fp.quadraticCurveTo(2.95, 0.95, 2.2, 1.4); fp.quadraticCurveTo(1.6, 1.68, 0.9, 1.78); fp.lineTo(0.9, 1.55); fp.lineTo(2.9, -0.55);
  const fg = new T.ExtrudeGeometry(fp, { depth: 2.75, bevelEnabled: true, bevelThickness: 0.06, bevelSize: 0.06, bevelSegments: 2, curveSegments: 18 }); fg.translate(0, 0, -1.375);
  for (const [x, sd] of [[-10.5, -1], [4 * 23 + 10.5, 1]]) {
    const g = new T.Group(); g.position.set(x, 0, 0); if (sd < 0) g.scale.x = -1; TRAIN.add(g);
    shadow(add(new T.Mesh(ng, nose), 0, 0, 0, g)); add(new T.Mesh(fg, face), 0.04, 0, 0, g);
    for (const z of [-1.0, 1.0]) { add(new T.Mesh(new T.BoxGeometry(0.1, 0.16, 0.5), hl), 3.1, -0.95, z, g); add(new T.Mesh(new T.BoxGeometry(0.08, 0.06, 0.6), red), 3.12, -1.2, z, g); }
    const pl = new T.PointLight(0xfff2d8, 40, 30, 1.6); pl.position.set(4.2, -0.9, 0); g.add(pl); }
})();
// Salik scanners: a light cone under the gantry flashes as each car passes
const SAL = { cones: [] };
(function () { for (let l = 0; l < 12; l++) { const m = new T.Mesh(new T.ConeGeometry(1.8, 9, 16, 1, true), new T.MeshBasicMaterial({ color: 0x7fe0ff, transparent: true, opacity: 0, blending: T.AdditiveBlending, depthWrite: false, side: T.DoubleSide })); m.position.set(-600, 5, SZR + (l - 5.5) * LANE); S.add(m); SAL.cones.push(m); } })();
// ================= Supercars (plates and police reels): real proportions, wheels, lights, Dubai plates, optional police livery
const CARS3 = [];
function plateTex(code, num) { return canvasTex(520, 110, (g, w2, h2) => { g.fillStyle = '#ffffff'; g.fillRect(0, 0, w2, h2); g.strokeStyle = '#111'; g.lineWidth = 6; g.strokeRect(3, 3, w2 - 6, h2 - 6);
  g.fillStyle = '#c8102e'; g.font = 'bold 20px sans-serif'; g.fillText('DUBAI', 18, 40); g.fillStyle = '#111'; g.font = 'bold 54px sans-serif'; g.fillText(code, 22, 96);
  g.font = 'bold 84px sans-serif'; g.textAlign = 'right'; g.fillText(num, w2 - 26, 92); }, false); }
function makeCar(opt) {
  const g = new T.Group(); S.add(g);
  const paint = new T.MeshPhysicalMaterial({ color: opt.color ?? 0x101418, metalness: 0.7, roughness: 0.22, clearcoat: 1, clearcoatRoughness: 0.05, envMapIntensity: 1.6 });
  const sh = new T.Shape(); sh.moveTo(-2.3, 0.32); sh.lineTo(2.25, 0.32); sh.quadraticCurveTo(2.42, 0.36, 2.4, 0.62); sh.lineTo(1.25, 0.86); sh.quadraticCurveTo(0.6, 1.12, 0.05, 1.16); sh.lineTo(-0.7, 1.14); sh.quadraticCurveTo(-1.6, 1.05, -2.25, 0.86); sh.quadraticCurveTo(-2.42, 0.6, -2.3, 0.32);
  const body = new T.ExtrudeGeometry(sh, { depth: 1.9, bevelEnabled: true, bevelThickness: 0.08, bevelSize: 0.08, bevelSegments: 4, curveSegments: 24 }); body.translate(0, 0, -0.95);
  const b = shadow(new T.Mesh(body, paint)); g.add(b);
  const gs = new T.Shape(); gs.moveTo(1.15, 0.88); gs.quadraticCurveTo(0.55, 1.08, 0.05, 1.1); gs.lineTo(-0.6, 1.09); gs.quadraticCurveTo(-1.3, 1.02, -1.6, 0.9); gs.lineTo(1.15, 0.88);
  const glass = new T.ExtrudeGeometry(gs, { depth: 1.7, bevelEnabled: false }); glass.translate(0, 0.02, -0.85);
  g.add(new T.Mesh(glass, new T.MeshPhysicalMaterial({ color: 0x0a0f14, metalness: 0.2, roughness: 0.05, clearcoat: 1, envMapIntensity: 2 })));
  const tyre = new T.MeshStandardMaterial({ color: 0x151515, roughness: 0.9 }), rim = new T.MeshStandardMaterial({ color: 0xcfd6dc, metalness: 1, roughness: 0.2 });
  for (const x of [1.45, -1.4]) for (const z of [-0.98, 0.98]) { const wh = new T.Group(); wh.position.set(x, 0.36, z); g.add(wh);
    const ty = new T.Mesh(new T.CylinderGeometry(0.36, 0.36, 0.3, 28), tyre); ty.rotation.x = Math.PI / 2; wh.add(ty);
    const rm = new T.Mesh(new T.CylinderGeometry(0.25, 0.25, 0.32, 10), rim); rm.rotation.x = Math.PI / 2; wh.add(rm); }
  const head = new T.MeshBasicMaterial({ color: 0xf4fbff }), tail = new T.MeshBasicMaterial({ color: 0xff2a20 });
  for (const z of [-0.65, 0.65]) { add(new T.Mesh(new T.BoxGeometry(0.06, 0.07, 0.5), head), 2.4, 0.66, z, g).rotation.y = 0.2 * Math.sign(z); }
  add(new T.Mesh(new T.BoxGeometry(0.05, 0.06, 1.8), tail), -2.36, 0.8, 0, g);
  const pm = new T.MeshBasicMaterial({ map: plateTex(opt.code ?? 'P', opt.num ?? '7') });
  const pr = add(new T.Mesh(new T.PlaneGeometry(0.52, 0.11), pm), -2.47, 0.56, 0, g); pr.rotation.y = -Math.PI / 2;
  const pf = add(new T.Mesh(new T.PlaneGeometry(0.52, 0.11), pm), 2.52, 0.45, 0, g); pf.rotation.y = Math.PI / 2;
  const car = { g, paint, pm, setPlate: (c, n) => { pm.map = plateTex(c, n); pm.needsUpdate = true; } };
  if (opt.police) {
    const green = new T.MeshBasicMaterial({ color: 0x0b6b3a });
    for (const z of [-1.0, 1.0]) { add(new T.Mesh(new T.BoxGeometry(4.2, 0.16, 0.02), green), -0.05, 0.62, z * 1.03, g); add(new T.Mesh(new T.BoxGeometry(3.6, 0.06, 0.02), new T.MeshBasicMaterial({ color: 0xc9a24f })), 0, 0.52, z * 1.03, g);
      const txt = canvasTex(256, 64, (c, w2, h2) => { c.fillStyle = 'rgba(0,0,0,0)'; c.clearRect(0, 0, w2, h2); c.fillStyle = '#0b6b3a'; c.font = 'bold 44px sans-serif'; c.textAlign = 'center'; c.fillText('POLICE', w2 / 2, 48); }, false);
      const tp = add(new T.Mesh(new T.PlaneGeometry(1.1, 0.28), new T.MeshBasicMaterial({ map: txt, transparent: true })), -0.2, 0.78, z * 1.045, g); tp.rotation.y = z > 0 ? 0 : Math.PI; }
    const bar = add(new T.Group(), 0.15, 1.2, 0, g); car.lr = add(new T.Mesh(new T.BoxGeometry(0.2, 0.08, 0.5), new T.MeshBasicMaterial({ color: 0xff2020 })), 0, 0, -0.27, bar); car.lb = add(new T.Mesh(new T.BoxGeometry(0.2, 0.08, 0.5), new T.MeshBasicMaterial({ color: 0x2060ff })), 0, 0, 0.27, bar);
  }
  CARS3.push(car); return car;
}
const KEY = new T.SpotLight(0xfff1dc, 0, 40, 0.6, 0.6, 1.2); S.add(KEY); S.add(KEY.target); const RIM = new T.PointLight(0x8fc8ff, 0, 30, 1.5); S.add(RIM);
const SUPER = makeCar({ color: 0x0c0d10, code: 'P', num: '7' }), SUPER2 = makeCar({ color: 0xb8892f, code: 'AA', num: '9' }), POLICE = makeCar({ color: 0xf6f7f8, police: true, code: '', num: '999' });
const PATROL = (() => { const c = makeCar({ color: 0xf6f7f8, police: true, code: '', num: '999' }); c.g.scale.set(1.05, 1.25, 1.05); return c; })();
// ================= Air taxi: eVTOL with six tilting rotors, vertiports at DXB and Dubai Marina, the airport
const AIR = {};
(function () {
  const g = new T.Group(); S.add(g); AIR.g = g;
  const white = new T.MeshPhysicalMaterial({ color: 0xf6f8fa, metalness: 0.2, roughness: 0.25, clearcoat: 1 }), navy = new T.MeshStandardMaterial({ color: 0x14223a, roughness: 0.4 }), glassM = new T.MeshPhysicalMaterial({ color: 0x0b1620, roughness: 0.05, metalness: 0.3, clearcoat: 1 });
  const fus = new T.Mesh(new T.CapsuleGeometry(0.85, 5.8, 8, 20), white); fus.rotation.z = Math.PI / 2; fus.scale.set(1, 1, 0.9); g.add(fus);
  const can = new T.Mesh(new T.SphereGeometry(0.9, 20, 12, 0, Math.PI * 2, 0, Math.PI / 2.2), glassM); can.position.set(2.2, 0.25, 0); can.scale.set(1.8, 0.9, 0.95); g.add(can);
  add(new T.Mesh(new T.BoxGeometry(1.4, 0.18, 11.6), white), 0.2, 0.9, 0, g);
  for (const s of [-1, 1]) { const v = add(new T.Mesh(new T.BoxGeometry(1.2, 0.12, 2.6), white), -3.4, 1.0, s * 1.0, g); v.rotation.x = -s * 0.6; }
  add(new T.Mesh(new T.BoxGeometry(5.5, 0.08, 0.02), navy), 0, -0.1, 0.78, g); add(new T.Mesh(new T.BoxGeometry(5.5, 0.08, 0.02), navy), 0, -0.1, -0.78, g);
  AIR.rotors = [];
  const pos = [[0.6, 1.0, -5.2], [0.6, 1.0, -2.6], [0.6, 1.0, 2.6], [0.6, 1.0, 5.2], [-3.6, 1.7, -2.0], [-3.6, 1.7, 2.0]];
  pos.forEach(([x, y, z]) => { const p = new T.Group(); p.position.set(x, y, z); g.add(p);
    add(new T.Mesh(new T.CylinderGeometry(0.22, 0.22, 1.4, 12), white), 0, 0, 0, p).rotation.z = Math.PI / 2;
    const disc = new T.Group(); disc.position.set(0.0, 0.45, 0); p.add(disc);
    for (let b = 0; b < 5; b++) { const bl = new T.Mesh(new T.BoxGeometry(1.35, 0.03, 0.16), navy); bl.position.x = 0.65; const arm = new T.Group(); arm.rotation.y = b * Math.PI * 2 / 5; arm.add(bl); disc.add(arm); }
    const blur = new T.Mesh(new T.CircleGeometry(1.4, 32), new T.MeshBasicMaterial({ color: 0xbfd6e6, transparent: true, opacity: 0.18, depthWrite: false, side: T.DoubleSide })); blur.rotation.x = -Math.PI / 2; disc.add(blur);
    AIR.rotors.push({ p, disc }); });
  AIR.nav = [add(new T.Mesh(new T.SphereGeometry(0.15, 8, 6), new T.MeshBasicMaterial({ color: 0xff3030 })), 0.2, 0.9, -5.85, g), add(new T.Mesh(new T.SphereGeometry(0.15, 8, 6), new T.MeshBasicMaterial({ color: 0x30ff60 })), 0.2, 0.9, 5.85, g)];
  g.scale.setScalar(1.0);
  // vertiports: building with a lit landing deck on the roof
  function vport(x, z, rot) { const v = new T.Group(); v.position.set(x, 0, z); v.rotation.y = rot; S.add(v);
    shadow(add(new T.Mesh(new T.BoxGeometry(70, 22, 46), towerMat(3)), 0, 11, 0, v)); add(new T.Mesh(new T.CylinderGeometry(19, 19, 1.2, 48), new T.MeshStandardMaterial({ color: 0x2b3440, roughness: 0.7 })), 0, 22.6, 0, v);
    add(new T.Mesh(new T.TorusGeometry(15, 0.35, 8, 64), new T.MeshBasicMaterial({ color: 0x9fe8ff })), 0, 23.3, 0, v).rotation.x = Math.PI / 2;
    const hT = canvasTex(128, 128, (c, w2, h2) => { c.clearRect(0, 0, w2, h2); c.fillStyle = '#ffffff'; c.fillRect(30, 20, 16, 88); c.fillRect(82, 20, 16, 88); c.fillRect(30, 56, 68, 16); }, false);
    const hp = add(new T.Mesh(new T.PlaneGeometry(14, 14), new T.MeshBasicMaterial({ map: hT, transparent: true })), 0, 23.3, 0, v); hp.rotation.x = -Math.PI / 2;
    return v; }
  AIR.dxb = [7200, 1700]; AIR.mar = [-9150, SHORE + 380];
  vport(AIR.dxb[0], AIR.dxb[1], 0.2); vport(AIR.mar[0], AIR.mar[1], -0.3);
  TOWERS.children.forEach((g) => { if (Math.hypot(g.position.x - AIR.mar[0], g.position.z - AIR.mar[1]) < 120) g.visible = false; });
  // Dubai International: runways, a long terminal, parked jets
  for (const dz of [0, 380]) plane(4200, 60, M.asphalt, 9600, 0.45, 2700 + dz, 0.1);
  const term = shadow(new T.Mesh(new T.CylinderGeometry(60, 60, 900, 24, 1, false, 0, Math.PI), new T.MeshPhysicalMaterial({ color: 0xdfe8ee, metalness: 0.6, roughness: 0.2, clearcoat: 1, emissive: 0xffe2b0, emissiveIntensity: 0.25 })));
  term.rotation.z = Math.PI / 2; term.rotation.y = 0.1; term.scale.set(1, 1, 0.45); term.position.set(9000, 0, 2200); S.add(term);
  const jetM = new T.MeshPhysicalMaterial({ color: 0xf4f6f8, roughness: 0.3, clearcoat: 0.6 }), tailM = new T.MeshStandardMaterial({ color: 0xc8102e });
  for (let i = 0; i < 8; i++) { const j = new T.Group(); j.position.set(8650 + i * 95, 0, 2330 + (i % 2) * 10); j.rotation.y = Math.PI / 2 + 0.1; S.add(j);
    const f = new T.Mesh(new T.CapsuleGeometry(3.2, 60, 6, 14), jetM); f.rotation.z = Math.PI / 2; f.position.y = 5; j.add(f);
    add(new T.Mesh(new T.BoxGeometry(10, 0.8, 62), jetM), 2, 4, 0, j); add(new T.Mesh(new T.BoxGeometry(8, 12, 0.6), tailM), -30, 11, 0, j); }
  AIR.path = new T.CatmullRomCurve3([[AIR.dxb[0], 26, AIR.dxb[1]], [AIR.dxb[0] - 200, 220, AIR.dxb[1] - 300], [4000, 420, -300], [1200, 480, -1100], [-2500, 430, -1300], [-6500, 380, -1250], [AIR.mar[0] + 400, 160, AIR.mar[1] - 100], [AIR.mar[0], 26, AIR.mar[1]]].map((p) => new T.Vector3(...p)));
  window.AIRP = (u) => { const v = AIR.path.getPointAt(Math.max(0, Math.min(1, u))); return [v.x, v.y, v.z]; }; window.AIRV = { dxb: AIR.dxb, mar: AIR.mar };
})();
// ================= Cloud seeding: cumulus clouds, a twin turboprop with salt flares, rain shafts, a Doppler radar
const RN = {};
(function () {
  const C0 = new T.Vector3(22000, 0, 16000); RN.c = C0;
  const cm = new T.MeshStandardMaterial({ color: 0xffffff, roughness: 1, emissive: 0xffe6d0, emissiveIntensity: 0.18 });
  const n = 1400, cl = new T.InstancedMesh(new T.IcosahedronGeometry(1, 2), cm, n); const d = new T.Object3D(); let k = 0; RN.clouds = [];
  for (let c = 0; c < 7; c++) { const cx = C0.x + (c - 3) * 900 + (rnd() - 0.5) * 300, cz = C0.z + (rnd() - 0.5) * 1600, base = 1500 + rnd() * 200, big = c === 3 ? 1.7 : 0.8 + rnd() * 0.6; RN.clouds.push([cx, base, cz, big]);
    for (let i = 0; i < 190 && k < n; i++) { const u = rnd(), r = (1 - u * 0.6) * 380 * big; const a = rnd() * 6.283; const y = base + Math.pow(u, 0.8) * 1100 * big;
      d.position.set(cx + Math.cos(a) * r * rnd(), y, cz + Math.sin(a) * r * rnd()); d.scale.setScalar((90 + rnd() * 140) * big * (1 - u * 0.4)); d.updateMatrix(); cl.setMatrixAt(k++, d.matrix); } }
  cl.count = k; S.add(cl); RN.cloudMesh = cl;
  const p = new T.Group(); S.add(p); RN.plane = p; const wm = new T.MeshPhysicalMaterial({ color: 0xf2f4f6, roughness: 0.3, clearcoat: 0.6 }), red = new T.MeshStandardMaterial({ color: 0xc8102e });
  const f = new T.Mesh(new T.CapsuleGeometry(0.9, 11, 8, 16), wm); f.rotation.z = Math.PI / 2; p.add(f);
  add(new T.Mesh(new T.BoxGeometry(2.2, 0.25, 17), wm), 0.6, 0.1, 0, p); add(new T.Mesh(new T.BoxGeometry(1.4, 0.2, 5.6), wm), -6.0, 2.4, 0, p); add(new T.Mesh(new T.BoxGeometry(1.8, 2.6, 0.2), red), -6.1, 1.2, 0, p);
  RN.props = []; for (const z of [-3.2, 3.2]) { add(new T.Mesh(new T.CapsuleGeometry(0.45, 2.4, 6, 12), wm), 1.6, 0.0, z, p).rotation.z = Math.PI / 2; const pr = add(new T.Mesh(new T.CircleGeometry(1.4, 24), new T.MeshBasicMaterial({ color: 0x9aa8b4, transparent: true, opacity: 0.25, side: T.DoubleSide, depthWrite: false })), 3.0, 0, z, p); pr.rotation.y = Math.PI / 2; RN.props.push(pr); }
  for (const z of [-5.5, -4.7, 4.7, 5.5]) add(new T.Mesh(new T.CylinderGeometry(0.12, 0.12, 0.9, 8), red), 0.6, -0.4, z, p).rotation.z = Math.PI / 2;
  p.scale.setScalar(3.0);
  RN.flare = new T.InstancedMesh(new T.SphereGeometry(1, 8, 6), new T.MeshBasicMaterial({ color: 0xffd9a0, transparent: true, opacity: 0.85, blending: T.AdditiveBlending, depthWrite: false }), 400); S.add(RN.flare);
  RN.smoke = new T.InstancedMesh(new T.SphereGeometry(1, 8, 6), new T.MeshStandardMaterial({ color: 0xd9dde2, transparent: true, opacity: 0.35, depthWrite: false }), 400); S.add(RN.smoke);
  RN.rain = new T.InstancedMesh(new T.CylinderGeometry(0.6, 0.6, 30, 4), new T.MeshBasicMaterial({ color: 0xcfe6ff, transparent: true, opacity: 0.35, depthWrite: false }), 3000); S.add(RN.rain);
  RN.drops = []; for (let i = 0; i < 3000; i++) RN.drops.push([C0.x + (rnd() - 0.5) * 1100, C0.z + (rnd() - 0.5) * 1100, rnd()]);
  const rd = new T.Group(); rd.position.set(C0.x - 2400, 0, C0.z + 2600); S.add(rd); RN.radar = rd;
  add(new T.Mesh(new T.CylinderGeometry(4, 6, 30, 12), M.white), 0, 15, 0, rd); add(new T.Mesh(new T.SphereGeometry(9, 24, 16), M.white), 0, 36, 0, rd);
  RN.beam = add(new T.Mesh(new T.ConeGeometry(500, 3800, 32, 1, true), new T.MeshBasicMaterial({ color: 0x6fe8a0, transparent: true, opacity: 0, blending: T.AdditiveBlending, depthWrite: false, side: T.DoubleSide })), 0, 36, 0, rd);
  RN.beam.geometry.translate(0, -1900, 0); RN.beam.geometry.rotateX(Math.PI / 2 + 0.25);
})();

// ================= UAE map table (real emirate borders), far from the city
const MAP = new T.Group(); MAP.position.set(0, -20000, 0); MAP.visible = false; S.add(MAP);
const MAPK = 600, mf = Math.cos(24.5 * Math.PI / 180);
const mp = (lo, la) => [(lo - 54.3) * MAPK * mf, -(la - 24.3) * MAPK];
const EMCOL = { abu: 0xe9c07a, dubai: 0x2fb3a4, sharjah: 0x6f8fd6, ajman: 0xe6826a, umm: 0xb48ad8, ras: 0x7cc47a, fujairah: 0xf0a24a };
const EMESH = {}, PINS = {};
const EMC = { abu: [54.37, 24.47], dubai: [55.27, 25.2], sharjah: [55.39, 25.35], ajman: [55.44, 25.41], umm: [55.55, 25.56], ras: [55.94, 25.79], fujairah: [56.33, 25.13] };
function shapeOf(ring) { return new T.Shape(ring.map(([lo, la]) => { const [x, z] = mp(lo, la); return new T.Vector2(x, z); })); }
function mini(g) { // tiny landmark icons on the map
  const [bx, bz] = mp(55.27, 25.2); const b = new T.Group(); b.position.set(bx, 31, bz);
  for (let i = 0; i < 4; i++) add(new T.Mesh(new T.CylinderGeometry(2.6 - i * 0.6, 3.2 - i * 0.6, 14, 6), M.chrome), 0, 7 + i * 14, 0, b);
  add(new T.Mesh(new T.CylinderGeometry(0.15, 0.9, 16, 6), M.chrome), 0, 64, 0, b); g.add(b);
  const [mx, mz] = mp(54.47, 24.41); const m = new T.Group(); m.position.set(mx, 31, mz);
  add(new T.Mesh(new T.BoxGeometry(20, 3, 14), M.white), 0, 1.5, 0, m);
  for (const [x, z, r] of [[0, 0, 4], [-6, 0, 2.4], [6, 0, 2.4], [0, -5, 2], [0, 5, 2]]) add(new T.Mesh(new T.SphereGeometry(r, 16, 8, 0, Math.PI * 2, 0, Math.PI / 2), M.white), x, 3, z, m);
  for (const [x, z] of [[-10, -7], [10, -7], [-10, 7], [10, 7]]) add(new T.Mesh(new T.CylinderGeometry(0.5, 0.7, 12, 8), M.white), x, 7, z, m);
  g.add(m);
  // Hajar mountains along the east
  const mtn = new T.MeshStandardMaterial({ color: 0xa7835e, roughness: 1 });
  for (let i = 0; i < 40; i++) { const la = 24.2 + i * 0.045, lo = 56.0 + Math.sin(i * 0.7) * 0.06 + (la - 24.2) * 0.1; const [x, z] = mp(lo, la); const c = new T.Mesh(new T.ConeGeometry(7 + rnd() * 6, 8 + rnd() * 10, 5), mtn); c.position.set(x, 34, z); c.castShadow = true; g.add(c); }
  // Liwa dunes in the south of Abu Dhabi
  for (let i = 0; i < 60; i++) { const [x, z] = mp(53.2 + rnd() * 1.6, 23.05 + rnd() * 0.25); const c = new T.Mesh(new T.SphereGeometry(10 + rnd() * 8, 10, 6, 0, Math.PI * 2, 0, Math.PI / 2), new T.MeshStandardMaterial({ color: 0xe2a96a, roughness: 1 })); c.scale.set(1.6, 0.35, 0.8); c.position.set(x, 31, z); g.add(c); }
}
function buildMap(G) {
  const studio = new T.Mesh(new T.PlaneGeometry(300000, 300000), new T.MeshPhysicalMaterial({ color: 0x0f4f5f, normalMap: waterN, normalScale: new T.Vector2(0.15, 0.15), roughness: 0.15, clearcoat: 0.8, envMapIntensity: 1.0 }));
  studio.rotation.x = -Math.PI / 2; studio.position.y = -2; studio.receiveShadow = true; MAP.add(studio);
  const nb = new T.MeshStandardMaterial({ color: 0x8c7b66, roughness: 0.95 });
  for (const k of ['OMN', 'SAU', 'QAT', 'IRN']) for (const ring of G[k]) { const g = new T.ExtrudeGeometry(shapeOf(ring), { depth: 10, bevelEnabled: false }); g.rotateX(Math.PI / 2); g.translate(0, 10, 0); const m = new T.Mesh(g, nb); m.receiveShadow = true; MAP.add(m); }
  for (const k in window.EMI) {
    const top = new T.MeshPhysicalMaterial({ color: EMCOL[k], roughness: 0.45, clearcoat: 0.6, clearcoatRoughness: 0.2, emissive: EMCOL[k], emissiveIntensity: 0 });
    const grp = new T.Group();
    for (const ring of window.EMI[k]) {
      const g = new T.ExtrudeGeometry(shapeOf(ring), { depth: 30, bevelEnabled: true, bevelThickness: 2, bevelSize: 1.2, bevelSegments: 3 }); g.rotateX(Math.PI / 2); g.translate(0, 30, 0);
      grp.add(shadow(new T.Mesh(g, [top, M.gold])));
      const pts = ring.map(([lo, la]) => { const [x, z] = mp(lo, la); return new T.Vector3(x, 31.6, z); });
      grp.add(new T.Line(new T.BufferGeometry().setFromPoints(pts), new T.LineBasicMaterial({ color: 0xfff1c8 })));
    }
    MAP.add(grp); EMESH[k] = { grp, top };
    const [x, z] = mp(...EMC[k]); const pg = new T.Group(); pg.position.set(x, 32, z);
    const beamM = new T.MeshBasicMaterial({ color: 0xffd98a, transparent: true, opacity: 0, depthWrite: false, blending: T.AdditiveBlending });
    const b = new T.Mesh(new T.CylinderGeometry(1.6, 4, 1, 16, 1, true), beamM); pg.add(b);
    const dot = new T.Mesh(new T.SphereGeometry(4, 16, 12), M.gold); pg.add(dot); dot.scale.setScalar(0.001);
    MAP.add(pg); PINS[k] = { g: pg, b, beamM, dot };
  }
  mini(MAP);
}

// ================= per frame
const tmpV = new T.Vector3(), d3 = new T.Object3D();
// ================= Deep sewer tunnels: cut-away section under Downtown (s.sew)
const SEW = {};
(function () {
  const ZC = 250, X0 = -1800, X1 = 1800, Y0 = -45, Y1 = -90, RT = 6; SEW.ZC = ZC;
  SEW.cy = (x) => Y0 + (Y1 - Y0) * (x - X0) / (X1 - X0);
  SEW.cut = new T.Plane(new T.Vector3(0, 0, -1), ZC);
  SEW.xcut = new T.Plane(new T.Vector3(-1, 0, 0), X1);
  // the cut face: soil strata behind the tunnel
  const strata = canvasTex(512, 2048, (g, w, h) => {
    const bands = [[0, 0.02, '#3a3a3c'], [0.02, 0.05, '#8c7556'], [0.05, 0.22, '#c9a66b'], [0.22, 0.30, '#b48c55'], [0.30, 0.48, '#a07a4a'], [0.48, 0.52, '#8a6a42'], [0.52, 0.75, '#7a5d3c'], [0.75, 1, '#5d4733']];
    bands.forEach(([a, b, c]) => { g.fillStyle = c; g.fillRect(0, a * h, w, (b - a) * h + 1); });
    for (let i = 0; i < 60000; i++) { const y = Math.random() * h; g.fillStyle = `rgba(${Math.random() < 0.5 ? '255,240,210' : '40,28,18'},${0.05 + Math.random() * 0.12})`; g.fillRect(Math.random() * w, y, 1 + Math.random() * 4, 1 + Math.random() * 2); }
    for (let i = 0; i < 260; i++) { g.fillStyle = 'rgba(60,45,30,0.35)'; g.beginPath(); g.ellipse(Math.random() * w, h * (0.3 + Math.random() * 0.7), 3 + Math.random() * 10, 2 + Math.random() * 6, 0, 0, 7); g.fill(); }
  });
  strata.repeat.set(140, 1); strata.wrapT = T.ClampToEdgeWrapping;
  const faceM = new T.MeshStandardMaterial({ map: strata, emissiveMap: strata, emissive: 0xffffff, emissiveIntensity: 0.32, roughness: 1 });
  const face = new T.Mesh(new T.PlaneGeometry(9000, 420), faceM); face.position.set(0, -210.5, ZC - RT - 0.8); S.add(face);
  const lip = new T.Mesh(new T.BoxGeometry(9000, 0.8, 0.8), new T.MeshBasicMaterial({ color: 0xffd38a })); lip.position.set(0, -0.6, ZC - 0.4); S.add(lip);
  SEW.section = [face, lip];
  // tunnel in its own frame: local x along the tunnel
  const L = Math.hypot(X1 - X0, Y1 - Y0), ang = Math.atan2(Y1 - Y0, X1 - X0);
  const grp = new T.Group(); grp.position.set((X0 + X1) / 2, (Y0 + Y1) / 2, ZC); grp.rotation.z = ang; S.add(grp); SEW.grp = grp; SEW.L = L; SEW.ang = ang;
  const ringT = canvasTex(64, 64, (g, w, h) => { g.fillStyle = '#b9b5ac'; g.fillRect(0, 0, w, h); for (let i = 0; i < 400; i++) { g.fillStyle = `rgba(0,0,0,${Math.random() * 0.08})`; g.fillRect(Math.random() * w, Math.random() * h, 2, 2); } g.fillStyle = '#6d6a64'; g.fillRect(0, 0, w, 3); g.fillRect(0, 0, 2, h); });
  ringT.repeat.set(6, L / 1.6);
  const clipT = [SEW.xcut];
  const shellM = new T.MeshStandardMaterial({ map: ringT, color: 0xffffff, roughness: 0.85, side: T.DoubleSide, emissive: 0x2a2622, emissiveIntensity: 0.6, clippingPlanes: clipT });
  const shell = new T.Mesh(new T.CylinderGeometry(RT, RT, L, 48, 1, true), shellM); shell.rotation.z = Math.PI / 2; grp.add(shell); shell.receiveShadow = true;
  const rimM = new T.MeshStandardMaterial({ color: 0x8f8a80, roughness: 0.7, clippingPlanes: clipT });
  const rim = new T.Mesh(new T.CylinderGeometry(RT + 0.6, RT + 0.6, L, 48, 1, true), rimM); rim.rotation.z = Math.PI / 2; grp.add(rim);
  // water in the invert and a flowing sheen
  const wM = new T.MeshPhysicalMaterial({ color: 0x5f8f7e, normalMap: waterN, normalScale: new T.Vector2(0.5, 0.5), roughness: 0.18, clearcoat: 0.7, clippingPlanes: clipT, emissive: 0x2a5a4c, emissiveIntensity: 0.9 });
  const water = new T.Mesh(new T.PlaneGeometry(L, RT * 1.5), wM); water.rotation.x = -Math.PI / 2; water.position.y = -RT * 0.62; grp.add(water);
  const fl = canvasTex(256, 16, (g, w, h) => { for (let i = 0; i < 60; i++) { const x = Math.random() * w, l = 20 + Math.random() * 60; const gr = g.createLinearGradient(x, 0, x + l, 0); gr.addColorStop(0, 'rgba(170,255,230,0)'); gr.addColorStop(0.7, 'rgba(170,255,230,0.9)'); gr.addColorStop(1, 'rgba(170,255,230,0)'); g.fillStyle = gr; g.fillRect(x, Math.random() * h, l, 1.5); } });
  fl.repeat.set(L / 60, 1); SEW.flowT = fl;
  const sheen = new T.Mesh(new T.PlaneGeometry(L, RT * 1.4), new T.MeshBasicMaterial({ map: fl, transparent: true, opacity: 0, blending: T.AdditiveBlending, depthWrite: false, clippingPlanes: clipT })); sheen.rotation.x = -Math.PI / 2; sheen.position.y = -RT * 0.6; grp.add(sheen); SEW.sheen = sheen;
  // tunnel lights along the crown
  const nl = Math.floor(L / 25); const lamps = new T.InstancedMesh(new T.BoxGeometry(2.2, 0.35, 0.6), new T.MeshBasicMaterial({ color: 0xffd9a0, clippingPlanes: clipT }), nl);
  for (let i = 0; i < nl; i++) { d3.position.set(-L / 2 + i * 25, RT * 0.86, -RT * 0.35); d3.rotation.set(0, 0, 0); d3.scale.setScalar(1); d3.updateMatrix(); lamps.setMatrixAt(i, d3.matrix); } grp.add(lamps);
  SEW.glow = new T.PointLight(0xffd9a0, 0, 90, 1.6); grp.add(SEW.glow);
  // tunnel boring machine
  const tbm = new T.Group(); grp.add(tbm); SEW.tbm = tbm;
  const yel = new T.MeshStandardMaterial({ color: 0xf2b705, metalness: 0.5, roughness: 0.35, emissive: 0x3a2a00, emissiveIntensity: 0.5 });
  const dark = new T.MeshStandardMaterial({ color: 0x2c2f33, metalness: 0.7, roughness: 0.35 });
  const sh = new T.Mesh(new T.CylinderGeometry(RT - 0.2, RT - 0.2, 14, 40, 1, true), new T.MeshStandardMaterial({ color: 0xf2b705, metalness: 0.5, roughness: 0.35, side: T.DoubleSide })); sh.rotation.z = Math.PI / 2; sh.position.x = -7; tbm.add(sh);
  const head = new T.Group(); head.position.x = 0.6; tbm.add(head); SEW.head = head;
  const disc = new T.Mesh(new T.CylinderGeometry(RT - 0.1, RT - 0.1, 1.2, 40), dark); disc.rotation.z = Math.PI / 2; head.add(disc);
  for (let i = 0; i < 6; i++) { const sp = new T.Mesh(new T.BoxGeometry(1.4, RT * 1.9, 0.9), yel); sp.rotation.x = i * Math.PI / 6; sp.position.x = 0.8; head.add(sp); }
  for (let i = 0; i < 36; i++) { const a = Math.random() * 6.28, r = Math.random() * (RT - 0.8); const ct = new T.Mesh(new T.ConeGeometry(0.25, 0.7, 8), M.steel); ct.rotation.z = -Math.PI / 2; ct.position.set(1.5, Math.cos(a) * r, Math.sin(a) * r); head.add(ct); }
  const hub = new T.Mesh(new T.SphereGeometry(1.2, 16, 12), yel); hub.position.x = 1.4; head.add(hub);
  for (let i = 0; i < 3; i++) { const gb = new T.Mesh(new T.BoxGeometry(10, 3, 3.6), i % 2 ? dark : yel); gb.position.set(-20 - i * 12, -RT * 0.45, 0); tbm.add(gb); const lt = new T.Mesh(new T.BoxGeometry(0.6, 0.4, 0.4), new T.MeshBasicMaterial({ color: 0xff7a2a })); lt.position.set(-20 - i * 12, -RT * 0.45 + 1.8, 1.9); tbm.add(lt); }
  SEW.tbmLight = new T.SpotLight(0xffe2b0, 0, 120, 0.8, 0.5, 1.2); SEW.tbmLight.position.set(-30, 2, 0); SEW.tbmLight.target.position.set(2, 0, 0); tbm.add(SEW.tbmLight); tbm.add(SEW.tbmLight.target);
  // dust at the cutter face
  SEW.dust = new T.InstancedMesh(new T.SphereGeometry(0.35, 6, 4), new T.MeshStandardMaterial({ color: 0xcaa56c, roughness: 1, emissive: 0x3a2a14, emissiveIntensity: 0.6 }), 160); tbm.add(SEW.dust);
  SEW.dustSeed = Array.from({ length: 160 }, () => [Math.random(), Math.random() * 6.28, Math.random()]);
  // shafts from the street down to the tunnel, and link sewers feeding them
  const dash = canvasTex(16, 64, (g, w, h) => { g.fillStyle = 'rgba(130,240,220,1)'; g.fillRect(0, 0, w, 24); }); dash.repeat.set(1, 12); SEW.dash = dash;
  SEW.shafts = []; SEW.links = [];
  [-1350, -800, -250, 300, 850, 1400].forEach((x, i) => { const yb = SEW.cy(x); const hgt = -yb;
    const sm = new T.Mesh(new T.CylinderGeometry(3.2, 3.2, hgt, 24, 1, true), new T.MeshStandardMaterial({ color: 0xaaa59b, roughness: 0.8, side: T.DoubleSide, emissive: 0x24211d, emissiveIntensity: 0.6 })); sm.position.set(x, yb / 2, ZC); S.add(sm);
    const fm = new T.Mesh(new T.CylinderGeometry(1.3, 1.3, hgt, 10, 1, true), new T.MeshBasicMaterial({ map: dash.clone(), transparent: true, opacity: 0, blending: T.AdditiveBlending, depthWrite: false })); fm.material.map.needsUpdate = true; fm.material.map.repeat.set(1, hgt / 6); fm.position.set(x, yb / 2, ZC - 1.5); S.add(fm);
    SEW.shafts.push({ sm, fm, i });
    for (const sgn of [-1, 1]) { const pts = [new T.Vector3(x + sgn * 260, -5, ZC - RT), new T.Vector3(x + sgn * 120, -7, ZC - RT), new T.Vector3(x + sgn * 4, -9, ZC - RT)];
      const tx = dash.clone(); tx.needsUpdate = true; tx.wrapS = T.RepeatWrapping; tx.rotation = Math.PI / 2; tx.repeat.set(1, 30);
      const lm = new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts), 40, 1.1, 6, false), new T.MeshBasicMaterial({ color: 0x8ff0dc, transparent: true, opacity: 0, blending: T.AdditiveBlending, depthWrite: false })); S.add(lm); SEW.links.push(lm); } });
  // the old system: pump stations at street level, linked by pumped mains
  SEW.pumps = []; const hall = new T.MeshStandardMaterial({ color: 0xdedad2, roughness: 0.6 });
  const spots = [[-1500, -200], [-1100, 120], [-760, -420], [-420, 180], [-150, -260], [180, 160], [520, -330], [760, 120], [1080, -180], [1380, 140], [-1300, -560], [1250, -520], [-560, -40], [420, -60]];
  spots.forEach((sp0, i) => { const x = sp0[0] * 0.45, z = sp0[1] * 0.45; sp0[0] = x; sp0[1] = z; const b = shadow(new T.Mesh(new T.BoxGeometry(18, 9, 14), hall)); b.position.set(x, 4.5, z); S.add(b);
    const roof = new T.Mesh(new T.BoxGeometry(19, 1, 15), M.steel); roof.position.set(x, 9.5, z); S.add(roof);
    const l = new T.Mesh(new T.SphereGeometry(7, 16, 12), new T.MeshBasicMaterial({ color: 0xff3a2a, transparent: true })); l.position.set(x, 17, z); S.add(l);
    const beam = new T.Mesh(new T.CylinderGeometry(4, 14, 140, 16, 1, true), new T.MeshBasicMaterial({ color: 0xff4a30, transparent: true, opacity: 0, blending: T.AdditiveBlending, depthWrite: false, side: T.DoubleSide })); beam.position.set(x, 88, z); S.add(beam);
    SEW.pumps.push({ b, roof, l, beam, x, z, i }); });
  const red = canvasTex(256, 8, (g, w, h) => { const gr = g.createLinearGradient(0, 0, w, 0); gr.addColorStop(0, 'rgba(255,80,50,0.1)'); gr.addColorStop(0.5, 'rgba(255,140,90,1)'); gr.addColorStop(1, 'rgba(255,80,50,0.1)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
  SEW.mains = []; for (let i = 0; i < spots.length - 1; i++) { const a = spots[i], b = spots[(i * 5 + 3) % spots.length];
    const c = new T.CatmullRomCurve3([new T.Vector3(a[0], 1.2, a[1]), new T.Vector3((a[0] + b[0]) / 2, 1.2, (a[1] + b[1]) / 2 + 60), new T.Vector3(b[0], 1.2, b[1])]); const tx = red.clone(); tx.needsUpdate = true; tx.wrapS = T.RepeatWrapping; tx.repeat.set(c.getLength() / 120, 1);
    const m = new T.Mesh(new T.TubeGeometry(c, 60, 4.5, 6, false), new T.MeshBasicMaterial({ map: tx, transparent: true, opacity: 0, blending: T.AdditiveBlending, depthWrite: false })); S.add(m); SEW.mains.push({ m, tx }); }
  [grp, ...SEW.section, ...SEW.shafts.flatMap((o) => [o.sm, o.fm]), ...SEW.links].forEach((o) => (o.visible = false));
})();

function proj(p) { tmpV.copy(p).project(cam); const z = cam.position.distanceTo(p); return [(tmpV.x + 1) / 2 * W, (1 - tmpV.y) / 2 * H, tmpV.z < 1 ? z : -1]; }
function apply(t, s) {
  // light: dusk (default), golden, or day
  const tod = s.tod ?? 1.3; // 0 day, 1 golden, 1.3 dusk, 1.7 night
  const k1 = Math.min(tod, 1), k2 = Math.max(0, Math.min(1, (tod - 1) / 0.7));
  const mix3 = (a, b, c) => CLR(a).lerp(CLR(b), k1).lerp(CLR(c), k2);
  skyU.zen.value = mix3(0x3b74b8, 0x274a7d, 0x0b1a33); skyU.up.value = mix3(0x7fb0e0, 0x5a7fb0, 0x213f68); skyU.mid.value = mix3(0xbcd6ea, 0xd99a82, 0x6b6a92);
  skyU.hor.value = mix3(0xeef1ee, 0xffc58a, 0xf09a58); skyU.glow.value = mix3(0xffffff, 0xffd59a, 0xffb36b); skyU.night.value = k2; skyU.t.value = t;
  const el = 0.85 - k1 * 0.72 - k2 * 0.16, az = s.sunAz ?? -2.25; skyU.sunDir.value.set(Math.cos(az) * Math.cos(el), Math.sin(el), Math.sin(az) * Math.cos(el));
  const c0 = new T.Vector3(s.sx ?? 0, s.sy ?? 0, s.sz ?? 0);
  sun.position.copy(skyU.sunDir.value).multiplyScalar(7000).add(c0); sun.target.position.copy(c0); sun.target.updateMatrixWorld();
  sun.color = mix3(0xfff4e6, 0xffbb77, 0xff9a5a); sun.intensity = s.sun ?? (3.0 - k2 * 1.6); hemi.intensity = 1.0 - k2 * 0.3; hemi.color = mix3(0xcfe0ff, 0xa8c0e8, 0x6f8fc8);
  S.fog.color = mix3(0xd7e2ea, 0xd9a88e, 0x8a7a8e); S.fog.near = s.fogNear ?? 4000; S.fog.far = s.fogFar ?? 30000;
  R.toneMappingExposure = s.exposure ?? (1.05 + k2 * 0.1);
  const key = tod.toFixed(2) + az.toFixed(2); if (key !== envKey) { envKey = key; setEnv(); }
  const lit = Math.max(0, (tod - 0.9) / 0.6), L = Math.min(1, lit);
  TM.forEach((m) => (m.emissiveIntensity = 1.4 * L)); burjMat.emissiveIntensity = 0.15 + 0.9 * L; M.lamp.color = CLR(P.lamp).multiplyScalar(0.3 + 1.2 * L);
  // camera
  cam.position.set(...s.cam); cam.lookAt(...s.look); cam.fov = s.fov ?? 40; cam.updateProjectionMatrix(); if (s.roll) cam.rotateZ(s.roll); cam.updateMatrixWorld(true);
  // beacons blink
  const blink = (Math.sin(t * 3.2) > 0.2) ? 1 : 0.15; M.beacon.color.setRGB(1 * blink, 0.16 * blink, 0.12 * blink); BURJ.userData.tip.material.color.setRGB(blink, 0.2 * blink, 0.15 * blink);
  // Burj bands
  BANDS.forEach((b, i) => { const d = (s.bands || [])[i]; if (!d || d.a <= 0) { b.g.visible = false; return; } b.g.visible = true; b.lo.constant = -d.y0; b.hi.constant = d.y1; b.m.color.set(d.col); b.m.emissive.set(d.col); b.m.opacity = 0.7 * d.a; b.m.emissiveIntensity = 0.7 + 0.6 * (d.pulse ? (0.5 + 0.5 * Math.sin(t * 5)) : 1); });
  // traffic
  CARS.forEach((c, i) => { const r = c.r, dir = c.lane < r.lanes / 2 ? 1 : -1; let s_ = ((c.off + dir * c.v * t * 2.2) % r.L + r.L) % r.L; if (s.dense && r === ROADS[0]) { const W = s.dense[1]; s_ = s.dense[0] + 14000 - W / 2 + (((c.off * 7.3 + dir * c.v * t * 2.2) % W) + W) % W; } const lo = (c.lane - r.lanes / 2 + 0.5) * LANE;
    const x = r.x0 + Math.cos(r.a) * s_ - Math.sin(r.a) * lo, z = r.z0 + Math.sin(r.a) * s_ + Math.cos(r.a) * lo; d3.position.set(x, (s.clear && Math.hypot(x - s.clear[0], z - s.clear[1]) < s.clear[2]) ? -50 : 1.3, z); d3.rotation.set(0, -r.a + (dir < 0 ? Math.PI : 0), 0); d3.updateMatrix(); carBody.setMatrixAt(i, d3.matrix);
    d3.translateX(2.35); d3.updateMatrix(); carHead.setMatrixAt(i, d3.matrix); d3.translateX(-4.7); d3.updateMatrix(); carTail.setMatrixAt(i, d3.matrix); });
  carBody.instanceMatrix.needsUpdate = carHead.instanceMatrix.needsUpdate = carTail.instanceMatrix.needsUpdate = true;
  M.head.color = CLR(P.head).multiplyScalar(0.4 + 1.4 * L); M.tail.color = CLR(P.tail).multiplyScalar(0.4 + 1.4 * L);
  TRAIN.position.x = ((t * 28 + (s.trainX ?? 0) + 4000) % 9000) - 4500;
  BOATS.forEach((o) => { o.b.position.x = o.x0 + Math.cos(-o.b.rotation.y) * o.v * t * 3; o.b.position.z = o.z0 + Math.sin(-o.b.rotation.y) * o.v * t * 3; o.b.position.y = 0.4 * Math.sin(t * 1.3 + o.x0); });
  WHEEL.userData.rim.rotation.z = t * 0.02;
  waterN.offset.set(t * 0.004, t * 0.006);
  // fountain: s.fnt = {on, mode: 0 wave, 1 tall shooters, 2 oarsmen dance, 3 rings, col, lights, hi: group to highlight}
  { const f = Object.assign({ on: s.fountain ?? 1, mode: 0, col: 0xeaf7ff, lights: 0.6, hi: null }, s.fnt || {});
    FT.mat.color.set(f.col); FT.lights.material.color.set(f.col === 0xeaf7ff ? 0xffe2a8 : f.col);
    JETS.forEach((j, i) => {
      let h = 0, tilt = 0; const ring = j.g[0] === 'c';
      if (f.mode === 0) h = 18 + 60 * Math.max(0, Math.sin(t * 2.2 - j.u * 9)) ** 2 + (ring ? 20 : 0);
      else if (f.mode === 1) h = ring ? 30 + 20 * Math.sin(t * 3 + i) : 40 + 110 * Math.max(0, Math.sin(t * 1.4 - j.u * 2.0)) ** 0.6;
      else if (f.mode === 2) { h = 45 + 15 * Math.sin(t * 2 + j.u * 5); tilt = 0.55 * Math.sin(t * 2.4 + j.u * 7 + (j.g === 'arcB' ? Math.PI : 0)); }
      else { h = ring ? 50 + 40 * Math.max(0, Math.sin(t * 3 - +j.g[1])) : 12 + 6 * Math.sin(t * 4 + i); }
      if (f.hi && !j.g.startsWith(f.hi)) h *= 0.35;
      h *= f.on;
      const [x, z] = FT.w(j.x, j.z);
      d3.position.set(x, 0.8, z); d3.rotation.set(0, -0.35, tilt); d3.scale.set(1, Math.max(0.01, h), 1); d3.updateMatrix(); FT.inst.setMatrixAt(i, d3.matrix);
      const ty = Math.cos(tilt) * h;
      d3.position.set(x - Math.sin(tilt) * h * Math.cos(-0.35), ty, z + Math.sin(tilt) * h * Math.sin(-0.35)); d3.rotation.set(0, 0, 0); d3.scale.setScalar(Math.max(0.01, f.on * (2 + h * 0.035))); d3.updateMatrix(); FT.mist.setMatrixAt(i, d3.matrix);
      d3.position.set(x, 0.9, z); d3.rotation.set(-Math.PI / 2, 0, 0); d3.scale.setScalar(Math.max(0.01, f.lights * f.on)); d3.updateMatrix(); FT.lights.setMatrixAt(i, d3.matrix); });
    FT.inst.instanceMatrix.needsUpdate = FT.mist.instanceMatrix.needsUpdate = FT.lights.instanceMatrix.needsUpdate = true; d3.rotation.set(0, 0, 0); d3.scale.set(1, 1, 1); }

  // Palm construction controls: s.palm = {cres, fronds, villas, rain, crane, waves}
  { const pp = Object.assign({ cres: 1, fronds: 1, villas: 1, rain: 0, crane: 0, waves: 1 }, s.palm || {});
    PB.cres.position.y = -14 + 14 * pp.cres; PB.cres.visible = pp.cres > 0.01;
    PB.hotels.forEach((h) => { h.visible = pp.villas > 0.02; h.scale.y = Math.max(0.001, pp.villas); }); LM.atlantis.visible = pp.villas > 0.02; LM.atlantis.scale.y = Math.max(0.001, pp.villas);
    PB.rocks.forEach(([x, z, sc, r], i) => { const on = Math.max(0, Math.min(1, pp.cres * 1.25 - (i / PB.rocks.length) * 0.25)); PB.d.position.set(x, -4 + 7 * on, z); PB.d.rotation.set(r, r * 1.7, 0); PB.d.scale.setScalar(sc * Math.max(0.001, on)); PB.d.updateMatrix(); PB.boulders.setMatrixAt(i, PB.d.matrix); });
    PB.boulders.instanceMatrix.needsUpdate = true;
    PB.waves.forEach((m, i) => { const u = ((t * 0.08 + i / PB.waves.length) % 1); const r = CR1 + 40 + (1 - u) * 520; m.scale.set(r, r, 1); m.material.opacity = pp.waves * pp.cres * 0.55 * Math.sin(u * Math.PI); });
    PB.foam.material.opacity = (0.35 + 0.2 * Math.sin(t * 2)) * pp.cres * pp.waves;
    PB.fronds.forEach((m) => { if (m.userData.y0 === undefined) m.userData.y0 = m.position.y; m.position.y = m.userData.y0 - 7 * (1 - pp.fronds); m.visible = pp.fronds > 0.01; });
    PB.villas.forEach((m) => { m.visible = pp.villas > 0.02; m.scale.y = Math.max(0.001, pp.villas); });
    PB.ships.forEach((o, k) => { o.g.visible = pp.rain > 0.01; for (let i = 0; i < 60; i++) { const u = ((i / 60) + t * 0.35) % 1; d3.position.set(-60 - u * 420 * pp.rain, 20 + Math.sin(u * Math.PI) * 160 * pp.rain, 0); d3.rotation.set(0, 0, 0); d3.scale.setScalar(pp.rain * (0.6 + u)); d3.updateMatrix(); o.jet.setMatrixAt(i, d3.matrix); } o.jet.instanceMatrix.needsUpdate = true; d3.scale.setScalar(1); });
    const cr = PB.crane; cr.cb.visible = pp.crane > 0.01; const drop = (t * 0.25) % 1; const ry = 60 - drop * 62; cr.rock.position.set(0, ry, -60); cr.cable.position.set(0, (ry + 52) / 2 + 2, -60); cr.cable.scale.y = Math.max(1, 52 - ry); cr.boom.rotation.y = 0.15 * Math.sin(t * 0.5); }
  // green water story controls: s.green = {pipes, pumps, spray}; DIFC: s.difc = {edge}
  { const gr = Object.assign({ pipes: 0, pumps: 0, spray: 0 }, s.green || {});
    GW.pipes.forEach((p, i) => { p.m.material.opacity = Math.max(0, Math.min(1, gr.pipes * 1.6 - i * 0.15)); p.tex.offset.x = -t * 0.6; });
    GW.pumps.forEach((p, i) => { const on = Math.max(0, Math.min(1, gr.pumps * GW.pumps.length - i)); p.l.material.opacity = on * (0.6 + 0.4 * Math.sin(t * 4 + i)); p.l.scale.setScalar(0.5 + on); });
    GW.bridges.forEach((b, i) => (b.rotation.y = t * 0.15 + i));
    let n = 0; if (gr.spray > 0) GW.spr.forEach(([x, z], si) => { const a0 = t * 1.2 + si; for (let j = 0; j < 18 && n < 6000; j++) { const u = ((j / 18) + t * 0.9) % 1, dir = a0 + Math.sin(t + j) * 0.25; d3.position.set(x + Math.cos(dir) * u * 18 * gr.spray, 0.5 + Math.sin(u * Math.PI) * 5, z + Math.sin(dir) * u * 14 * gr.spray); d3.rotation.set(0, 0, 0); d3.scale.setScalar(gr.spray * (1.2 - u * 0.5)); d3.updateMatrix(); GW.sprMesh.setMatrixAt(n++, d3.matrix); } });
    GW.sprMesh.count = n; GW.sprMesh.instanceMatrix.needsUpdate = true; d3.scale.setScalar(1);
    const df = Object.assign({ edge: 0 }, s.difc || {}); DIFC.edge.material.opacity = df.edge; DIFC.dash.offset.x = -t * 0.4; DIFC.fill.material.opacity = 0.12 * df.edge; }
  // window cleaning: s.win = {on, prog 0..1 (cradles travel down), climb 0..1}
  { const wn = Object.assign({ on: 0, prog: 0, climb: 0 }, s.win || {});
    WIN.g.forEach((o) => { o.g.visible = wn.on > 0.01; if (!o.g.visible) return;
      const top = [585, 470, 360, 250][o.i] - 8 * o.wg, span = [110, 110, 110, 230][o.i];
      const y = top - span * wn.prog + 0.6 * Math.sin(t * 1.3 + o.i);
      const L = WIN.wingLen(o.wg, y) - 3.5, off = (o.i % 2 ? 1 : -1) * 4;
      o.c.position.set(o.dir.x * L + o.side.x * off, y, o.dir.z * L + o.side.z * off); o.c.rotation.y = o.a;
      const hTop = Math.min(600, top + 40), len = hTop - y;
      [o.cab, o.cab2].forEach((cb, k) => { const sx = (k ? 3 : -3); cb.position.set(o.c.position.x + o.side.x * sx, y + len / 2, o.c.position.z + o.side.z * sx); cb.scale.y = len; }); });
    WIN.climbers.forEach((c, i) => { c.g.visible = wn.climb > 0.01; const y = 700 - 40 * ((wn.climb + i * 0.23) % 1); const r = 15 - 6 * Math.min(1, y / 660) + 0.8; const rr = y > 660 ? 6.2 : r;
      c.g.position.set(Math.cos(c.a) * rr, y, Math.sin(c.a) * rr); c.rope.position.set(0, (740 - y) / 2, 0); c.rope.scale.y = 740 - y; }); }
  // metro control room, Salik flashes, supercars, air taxi, cloud seeding
  OCC.g.visible = !!s.occ; if (s.occ) OCC.draw(t);
  { const sl = s.salik ?? 0; SAL.cones.forEach((c) => (c.material.opacity *= 0.82));
    if (sl > 0) CARS.forEach((c, i) => { if (c.r !== ROADS[0]) return; const m = new T.Matrix4(); carBody.getMatrixAt(i, m); const x = m.elements[12], z = m.elements[14]; if (Math.abs(x + 600) < 5) { const l = Math.round((z - SZR) / LANE + 5.5); if (l >= 0 && l < 12) SAL.cones[l].material.opacity = 0.75 * sl; } }); }
  CARS3.forEach((c) => (c.g.visible = false)); KEY.intensity = 0; RIM.intensity = 0;
  for (const [key, car] of [['car', SUPER], ['car2', SUPER2], ['police', POLICE], ['patrol', PATROL]]) { const o = s[key]; if (!o) continue; car.g.visible = true; car.g.position.set(...o.p); car.g.rotation.y = o.ry ?? 0;
    KEY.intensity = s.key ?? 900; KEY.position.set(o.p[0] + 6, o.p[1] + 7, o.p[2] + 6); KEY.target.position.set(...o.p); KEY.target.updateMatrixWorld(); RIM.intensity = (s.key ?? 900) * 0.25; RIM.position.set(o.p[0] - 5, o.p[1] + 3, o.p[2] - 5);
    if (o.plate && car._pl !== o.plate.join()) { car.setPlate(...o.plate); car._pl = o.plate.join(); }
    if (car.lr) { const ph = Math.sin(t * 9) > 0; car.lr.material.color.set(ph ? 0xff2020 : 0x330000); car.lb.material.color.set(ph ? 0x001033 : 0x2060ff); } }
  { const a = s.air; AIR.g.visible = !!a; if (a) { const u = Math.max(0, Math.min(1, a.u)); const p0 = AIR.path.getPointAt(u), p1 = AIR.path.getPointAt(Math.min(1, u + 0.002)); AIR.g.position.copy(p0); if (a.y !== undefined) AIR.g.position.y = a.y;
      const yaw = Math.atan2(-(p1.z - p0.z), p1.x - p0.x); AIR.g.rotation.set(0, a.yaw ?? yaw, 0); AIR.g.scale.setScalar(a.scale ?? 1);
      AIR.rotors.forEach((r, i) => { r.p.rotation.z = -(a.tilt ?? 0) * Math.PI / 2; r.disc.rotation.y = t * 40 + i; }); AIR.nav.forEach((n) => (n.visible = Math.sin(t * 6) > 0)); } }
  { const r = s.rain; RN.plane.visible = RN.flare.visible = RN.smoke.visible = RN.rain.visible = RN.cloudMesh.visible = !!r;
    if (r) { const o = r.off || [0, 0]; RN.cloudMesh.material.color.setHex(r.dark ? 0x7d858f : 0xffffff); RN.cloudMesh.material.emissiveIntensity = r.dark ? 0.04 : 0.18; RN.cloudMesh.position.set(o[0], 0, o[1]); RN.rain.position.set(o[0], 0, o[1]); const c = RN.c; const u = r.fly ?? 0; RN.plane.position.set(c.x + o[0] - 2400 + u * 4800, r.py ?? 1650, c.z + o[1] - 300 + Math.sin(u * 3) * 200); RN.plane.rotation.set(0.04 * Math.sin(t), 0, 0.03 * Math.sin(t * 0.7));
      RN.props.forEach((p) => (p.rotation.x = t * 30));
      for (let i = 0; i < 400; i++) { const age = i / 400; const on = (r.flares ?? 0) > 0 ? 1 : 0; const z = (i % 2 ? 1 : -1) * 15; d3.position.set(RN.plane.position.x - age * 900 * on, RN.plane.position.y - 5 + age * 60, RN.plane.position.z + z + Math.sin(i) * 6 * age); d3.rotation.set(0, 0, 0);
        d3.scale.setScalar(on * (1 - age) * 4 + 0.001); d3.updateMatrix(); RN.flare.setMatrixAt(i, d3.matrix); d3.scale.setScalar(on * (4 + age * 30) * (1 - age * 0.5) + 0.001); d3.updateMatrix(); RN.smoke.setMatrixAt(i, d3.matrix); }
      RN.flare.instanceMatrix.needsUpdate = RN.smoke.instanceMatrix.needsUpdate = true;
      const rr = r.rain ?? 0; RN.drops.forEach(([x, z, o], i) => { const y = 1500 - (((t * 0.35 + o) % 1) * 1500); d3.position.set(x, y, z); d3.scale.setScalar(rr > 0 ? 1 : 0.0001); d3.updateMatrix(); RN.rain.setMatrixAt(i, d3.matrix); }); RN.rain.instanceMatrix.needsUpdate = true; d3.scale.setScalar(1);
      RN.beam.material.opacity = 0.12 * (r.radar ?? 0); RN.radar.rotation.y = t * 0.8; } }
  // map
  MAP.visible = !!s.map; if (s.map) { if (!MAP.children.length) buildMap(window.GULF);
    for (const k in EMESH) { const e = EMESH[k], up = (s.lift || {})[k] ?? 0, dim = s.dim ?? 0, hi = (s.glow || {})[k] ?? 0;
      e.grp.position.y = up * 90; e.top.emissiveIntensity = 0.45 * hi; e.top.color.set(EMCOL[k]).lerp(CLR(0x46606a), dim * (1 - Math.max(hi, Math.max(0, up)))); }
    for (const k in PINS) { const p = PINS[k], v = (s.pins || {})[k] ?? 0, up = (s.lift || {})[k] ?? 0; p.g.position.y = 32 + up * 90; p.dot.scale.setScalar(Math.max(0.001, v)); p.beamM.opacity = 0.55 * v; p.b.scale.y = 1 + 120 * v; p.b.position.y = p.b.scale.y / 2; } }
  // deep sewer tunnels: s.sew = {cut, dig 0..1 (TBM position), spin, flow, shafts, links, pumps (0..1 still on), mains, glow}
  { const w = Object.assign({ cut: 0, dig: 1, spin: 0, flow: 0, shafts: 0, links: 0, pumps: -1, mains: 0, glow: 0 }, s.sew || {});
    const on = w.cut > 0; R.clippingPlanes = on ? [SEW.cut] : [];
    [SEW.grp, ...SEW.section, ...SEW.shafts.flatMap((o) => [o.sm, o.fm]), ...SEW.links].forEach((o) => (o.visible = on));
    const xd = -1800 + 3600 * w.dig; SEW.xcut.constant = xd;
    const lx = (xd - 0) / Math.cos(SEW.ang); SEW.tbm.position.set(lx - 0.6, 0, 0); SEW.tbm.visible = on && w.dig < 0.999;
    SEW.head.rotation.x = t * 2.2 * w.spin; SEW.tbmLight.intensity = on ? 2600 : 0; SEW.glow.position.set(lx - 40, 2, 0); SEW.glow.intensity = on ? 900 * (w.glow || 1) : 0;
    SEW.dustSeed.forEach(([a, th, sp], i) => { const u = (a + t * (0.6 + sp)) % 1; d3.position.set(2 - u * 10, Math.cos(th) * 4.5 * (1 - u * 0.4) - u * 3, Math.sin(th) * 4.5); d3.rotation.set(0, 0, 0); d3.scale.setScalar(w.spin > 0.05 ? (1 - u) * 1.4 : 0.001); d3.updateMatrix(); SEW.dust.setMatrixAt(i, d3.matrix); }); SEW.dust.instanceMatrix.needsUpdate = true; d3.scale.setScalar(1);
    SEW.sheen.material.opacity = 0.75 * w.flow; SEW.flowT.offset.x = -t * 0.9;
    SEW.shafts.forEach((o) => { o.fm.material.opacity = Math.max(0, Math.min(1, w.shafts * 6 - o.i)) * 0.9; o.fm.material.map.offset.y = t * 1.2; });
    SEW.links.forEach((m, i) => (m.material.opacity = Math.max(0, Math.min(1, w.links * 12 - i)) * 0.85));
    SEW.pumps.forEach((p) => { const vis = w.pumps >= 0; p.b.visible = p.roof.visible = p.l.visible = p.beam.visible = vis; if (!vis) return;
      const alive = p.i < w.pumps * SEW.pumps.length; const pulse = 0.65 + 0.35 * Math.sin(t * 5 + p.i);
      p.l.material.color.setHex(alive ? 0xff3a2a : 0x3a3f44); p.l.material.opacity = 1; p.beam.material.opacity = alive ? 0.55 * pulse : 0; });
    SEW.mains.forEach((o, i) => { o.m.material.opacity = w.mains * 0.9 * Math.min(1, Math.max(0, w.pumps * SEW.pumps.length - i * 0.9)); o.tx.offset.x = -t * 0.5; }); }
  // anchors
  const A = {};
  A.tip = proj(new T.Vector3(0, 828, 0));
  for (const [k, y] of Object.entries(s.ys || {})) A['y' + k] = proj(new T.Vector3(0, y, 0));
  for (const [k, v] of Object.entries(s.pts || {})) A[k] = proj(new T.Vector3(...v));
  A.train = proj(TRAIN.position.clone().add(new T.Vector3(46, 0, 0)));
  if (WIN.g[1].g.visible) A.cradle = proj(WIN.g[1].c.position.clone()); if (WIN.climbers[0].g.visible) A.climber = proj(WIN.climbers[0].g.position.clone());
  return A;
}
window.DXB = { ready: true, frame(t, q = 0.93) { const s = window.SHOT(t); const a = apply(t, s); R.render(S, cam); return { j: cv.toDataURL('image/jpeg', q).split(',')[1], a }; } };
})();
