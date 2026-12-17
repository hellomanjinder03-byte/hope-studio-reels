// Bubble (XAU Explained Hindi): a glass price tower climbs $10 to $100 in the rain while everyone laughs at the one
// man who didn't buy; then the top half falls. Voice, captions and labels are laid on top after the render.
const APPEAR = [2.55, 5.51, 6.13, 7.39, 7.98, 8.58, 10.65, 11.72, 16.98, 17.43];
const FALL = { 9: 21.67, 8: 22.06, 7: 22.45, 6: 22.85, 5: 23.24, 4: 23.63 };
const BH = 1.02, FIELD = [15, 0, -9];

const blockMoves = {};
APPEAR.forEach((t, i) => {
  const first = i === 0 || i === 8;
  blockMoves['b' + i] = [{ t: 0, v: 0 }, { t: t - .05, v: 0 }, { t: t + .45, v: 1, ease: 'fall', sound: 'knock', pitch: 1.15 - i * .03, db: i < 3 || i > 7 ? 0 : -5 }];
  if (!first && i > 2 && i < 8) blockMoves['b' + i][2].db = -6;
});
Object.entries(FALL).forEach(([i, t], k) => {
  blockMoves['f' + i] = [{ t: 0, v: 0 }, { t, v: 0 }, k === 0 ? { t: t + .9, v: 1, ease: 'fall', pull: .12, wind: .3, sound: 'hit', db: 2 } : k === 5 ? { t: t + .9, v: 1, ease: 'fall', sound: 'thud' } : { t: t + .9, v: 1, ease: 'fall', quiet: 'part of the collapse, one hit and one thud carry it' }];
});

film({
  title: 'Bubble (Hindi)', seconds: 40.7, stage: '3d', size: [1080, 1920],
  look: { light: 'backlit', floor: '#05070d', backdrop: '#0a1020', accent: '#ffc94d', haze: .05, edge: .3, key: '#ffe1b0', rim: '#5a72d8', fill: '#1a2440', fillP: .6, from: [1.5, 7, 4], radius: 6 },
  lens: { blur: .25, bloom: .55, exposure: 1.12, grain: .03, vignette: .5, saturation: 1.08 },

  moves: {
    ...blockMoves,
    red: [{ t: 0, v: 0 }, { t: 21.4, v: 0 }, { t: 21.9, v: 1, ease: 'soft', quiet: 'the colour change rides on the first fall' }],
    sign: [{ t: 0, v: 0 }, { t: 13.6, v: 0 }, { t: 14.8, v: 1, ease: 'settle', sound: 'creak', db: -4 }, { t: 16.9, v: 1 }, { t: 17.6, v: 0, ease: 'in', sound: 'air', db: -6 }],
    sell: [{ t: 0, v: 0 }, { t: 17.6, v: 0 }, { t: 18.5, v: 1, ease: 'io', pull: .12, sound: 'slide', db: -4 }],
    newbuyer: [{ t: 0, v: 0 }, { t: 23.8, v: 0 }, { t: 25.2, v: 1, ease: 'out', sound: 'tap', db: -4 }],
    bell: [{ t: 0, v: 0 }, { t: 26.7, v: 0 }, { t: 27.5, v: 1, ease: 'out', sound: 'air', db: -8 }, { t: 29.3, v: 1 }, { t: 29.9, v: 0, ease: 'in', quiet: 'leaves with the camera move' }],
    cross: [{ t: 0, v: 0 }, { t: 28.38, v: 0 }, { t: 28.7, v: 1, ease: 'snap', sound: 'click', db: 2 }],
    grow: [{ t: 0, v: 0 }, { t: 29.5, v: 0 }, { t: 31.1, v: 1, ease: 'out', sound: 'riser', at: 31.1, db: -6 }],
    crash: [{ t: 0, v: 0 }, { t: 32.16, v: 0 }, { t: 32.8, v: 1, ease: 'fall', sound: 'thud', db: 3 }],
    rise: [{ t: 0, v: 0 }, { t: 33.6, v: 0 }, { t: 40.5, v: 1, ease: 'soft', quiet: 'slow growth under the voice' }],
    tower: [{ t: 0, v: 1 }, { t: 2.2, v: 1 }, { t: 2.45, v: 0, ease: 'in', sound: 'whoosh', db: -4 }],
  },
  follows: {
    signSwing: { of: 'sign', swing: 1.1, damp: .12, gain: .5 },
    bellSwing: { of: 'bell', swing: .9, damp: .15, gain: .3 },
  },
  light: {
    key: [{ t: 0, v: 1 }, { t: 21.2, v: 1 }, { t: 21.7, v: 1.35 }, { t: 26.6, v: 1.1 }],
    color: [{ t: 0, v: '#ffe1b0' }, { t: 21.3, v: '#ffe1b0' }, { t: 21.8, v: '#ff9a8a' }, { t: 26.6, v: '#ffe1b0' }],
    flash: [{ t: 0, v: 0 }, { t: .35, v: 0 }, { t: .45, v: 1, ease: 'out' }, { t: 1.0, v: 0, ease: 'soft' }, { t: 21.5, v: 0 }, { t: 21.6, v: 1, ease: 'out' }, { t: 22.3, v: 0, ease: 'soft' }],
  },
  focus: [{ t: 0, on: 'tower' }, { t: 2.4, on: 'base', over: .4 }, { t: 7.0, on: 'mid', over: 1.5 }, { t: 13.6, on: 'signM', over: .6 },
    { t: 16.9, on: 'top', over: .6 }, { t: 21.4, on: 'tower', over: .8 }, { t: 26.6, on: 'bellM', over: .6 }, { t: 29.6, on: 'field', over: 1 }, { t: 33.5, on: 'aman', over: 1 }],
  camera: [
    { t: 0, pos: [1.2, 3.4, 13.2], look: [-1.3, 4.4, 1.2], fov: 58 },
    { t: 2.3, pos: [2.6, 3.2, 11.0], look: [-1.3, 4.2, 1.2], fov: 58 },
    { t: 2.9, pos: [5.4, 1.8, 9.6], look: [.3, 1.3, 0], fov: 50 },
    { t: 6.9, pos: [4.4, 2.8, 8.4], look: [.3, 2.2, 0], fov: 50 },
    { t: 7.6, pos: [4.2, 3.2, 8.2], look: [0, 3.2, 0], fov: 50 },
    { t: 10.0, pos: [4.4, 6.2, 8.8], look: [0, 6.0, 0], fov: 50 },
    { t: 11.8, pos: [7.6, 7.0, 6.9], look: [.6, 6.2, 0], fov: 52 },
    { t: 13.5, pos: [8.8, 7.0, 4.7], look: [.6, 6.2, 0], fov: 52 },
    { t: 14.3, pos: [.2, 8.4, 6.6], look: [-1.6, 8.0, .4], fov: 46 },
    { t: 16.8, pos: [-.4, 8.2, 5.2], look: [-1.6, 8.0, .4], fov: 46 },
    { t: 17.6, pos: [3.2, 11.8, 5.6], look: [.8, 10.3, 0], fov: 50 },
    { t: 18.6, pos: [3.4, 11.6, 5.8], look: [.8, 10.0, 0], fov: 50 },
    { t: 20.8, pos: [5.0, 9.0, 8.5], look: [1.8, 2.5, 1.6], fov: 50 },
    { t: 22.0, pos: [7.0, 5.2, 13], look: [-.6, 3.2, .5], fov: 54 },
    { t: 26.4, pos: [5.6, 4.0, 10.5], look: [-.6, 3.2, .5], fov: 54 },
    { t: 27.2, pos: [2.2, 9.6, 6.2], look: [0, 10.0, 0], fov: 50 },
    { t: 29.3, pos: [2.0, 9.8, 5.8], look: [0, 10.0, 0], fov: 50 },
    { t: 29.95, pos: [10, 11.5, 6], look: [13, 2.5, -7.5], fov: 52 },
    { t: 30.5, pos: [16, 14, 4], look: [15, 1.8, -9], fov: 54 },
    { t: 33.3, pos: [15.6, 13.4, 3.4], look: [15, 1.8, -9], fov: 54 },
    { t: 34.4, pos: [1.2, 2.4, 9.0], look: [-2.4, 1.3, 2.4], fov: 46 },
    { t: 40.7, pos: [-.4, 2.0, 7.4], look: [-2.9, 1.2, 2.5], fov: 44, ease: 'soft' },
  ],
  sound: {
    bed: { s: 'tense', db: -4 }, hush: [[21.0, 21.6]],
    cues: [{ t: .45, s: 'rumble', db: -2, for: 'thunder with the lightning' }, { t: 21.62, s: 'rumble', db: 1, for: 'thunder as the top falls' },
      { t: 37.3, s: 'pop', db: -3, for: 'save and share box' }],
  },

  setup(D) {
    const T = D.THREE;
    D.person = (shirt, s, o = {}) => {
      const g = D.group([0, 0, 0]); D.scene.remove(g); const body = D.group([0, 0, 0], g);
      const skin = D.mat(o.skin || '#e8b98f', { rough: .6 }), pants = D.mat(o.pants || '#22262f', { rough: .8 }), sh = D.mat(shirt, { rough: .55, sheen: .4 });
      const legs = [-1, 1].map((k) => { const lg = D.group([k * .055 * s, .45 * s, 0], body); D.add(new T.CapsuleGeometry(.045 * s, .34 * s, 6, 12), pants, [0, -.21 * s, 0], lg); D.add(D.box(.09 * s, .05 * s, .16 * s, .02 * s), D.mat('#111', { rough: .5 }), [0, -.43 * s, .03 * s], lg); return lg; });
      const torso = D.group([0, .45 * s, 0], body);
      D.add(new T.CapsuleGeometry(.105 * s, .2 * s, 8, 16), sh, [0, .17 * s, 0], torso);
      D.add(new T.CylinderGeometry(.035 * s, .04 * s, .06 * s, 12), skin, [0, .34 * s, 0], torso);
      const head = D.group([0, .45 * s, 0], torso);
      D.add(new T.SphereGeometry(.095 * s, 24, 18), skin, [0, 0, 0], head);
      D.add(new T.SphereGeometry(.098 * s, 24, 18, 0, Math.PI * 2, 0, 1.25), D.mat(o.hair || '#2a1d14', { rough: .9 }), [0, .012 * s, -.004 * s], head);
      [-1, 1].forEach((k) => { D.add(new T.SphereGeometry(.013 * s, 10, 8), D.mat('#111'), [k * .034 * s, .012 * s, .088 * s], head); const br = D.add(D.box(.032 * s, .006 * s, .006 * s, .002 * s), D.mat('#1a1210'), [k * .034 * s, .04 * s, .09 * s], head); br.rotation.z = -k * .2; });
      const mouth = D.add(new T.TorusGeometry(.018 * s, .004 * s, 6, 12, Math.PI), D.mat('#5a1a14'), [0, -.03 * s, .09 * s], head); mouth.rotation.z = Math.PI;
      const arms = [-1, 1].map((k) => { const a = D.group([k * .135 * s, .28 * s, 0], torso); D.add(new T.CapsuleGeometry(.032 * s, .25 * s, 6, 10), sh, [0, -.15 * s, 0], a); D.add(new T.SphereGeometry(.036 * s, 12, 10), skin, [0, -.31 * s, 0], a); return a; });
      if (o.chest) { const c = document.createElement('canvas'); c.width = 256; c.height = 128; const x = c.getContext('2d'); x.fillStyle = '#f5f2ea'; x.beginPath(); x.roundRect(8, 8, 240, 112, 18); x.fill(); x.fillStyle = '#c08a10'; x.font = '78px Anton'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(o.chest, 128, 70); const tx = new T.CanvasTexture(c); tx.colorSpace = T.SRGBColorSpace; const pl = new T.Mesh(new T.PlaneGeometry(.16 * s, .08 * s), new T.MeshBasicMaterial({ map: tx, transparent: true })); pl.position.set(0, .2 * s, .108 * s); torso.add(pl); }
      D.contact(g, .22 * s);
      return { g, body, legs, torso, head, arms, shirt: sh, s };
    };
    D.pose = (p, kind, t, ph) => {
      const w = t * 6 + ph * 7, S = Math.sin(w); let bob = 0, lean = 0, aZ = [.12, .12], aX = [0, 0], lX = [0, 0], hX = 0;
      if (kind === 'stand') { aZ = [.12 + .02 * Math.sin(t * 1.7 + ph), .12]; hX = .04 * Math.sin(t * .9 + ph); }
      if (kind === 'laugh') { bob = Math.abs(Math.sin(w * 1.3)) * .03; lean = -.18 + .06 * Math.sin(w * 1.3); aX = [-.7, -.7]; aZ = [.35, .35]; hX = -.25; }
      if (kind === 'point') { aX = [0, -1.55]; aZ = [.15, .05]; bob = Math.abs(Math.sin(w * 1.3)) * .02; lean = -.05; hX = -.1; }
      if (kind === 'climb') { aZ = [2.6 + .35 * S, 2.6 - .35 * S]; lX = [.45 * S, -.45 * S]; }
      if (kind === 'cheer') { aZ = [2.5 + .2 * Math.sin(w * 1.4), 2.5 + .2 * Math.cos(w * 1.4)]; bob = Math.abs(Math.sin(w)) * .05; hX = -.15; }
      if (kind === 'sell') { aX = [-1.3, -1.3]; aZ = [.25, .25]; }
      if (kind === 'panic') { aZ = [2.4 + .5 * Math.sin(w * 2), 2.4 + .5 * Math.cos(w * 2)]; lean = .12 * Math.sin(w); }
      if (kind === 'walk') { lX = [.5 * S, -.5 * S]; aX = [-.4 * S, .4 * S]; bob = Math.abs(S) * .02; }
      p.body.position.y = bob * p.s; p.torso.rotation.x = lean; p.head.rotation.x = hX;
      p.arms.forEach((a, i) => { const k = i ? 1 : -1; a.rotation.set(aX[i], 0, k * aZ[i]); });
      p.legs.forEach((l, i) => { l.rotation.x = lX[i]; });
    };
    D.floor('#05070d', { rough: .55 });
    const canvasTex = (w, h, paint) => { const c = document.createElement('canvas'); c.width = w; c.height = h; paint(c.getContext('2d'), w, h); const tx = new T.CanvasTexture(c); tx.colorSpace = T.SRGBColorSpace; tx.anisotropy = 8; return tx; };
    const label = (txt, bg, fg, w = 512, h = 128, font = 'Anton', size = 84) => canvasTex(w, h, (g) => {
      g.fillStyle = bg; const r = h / 2.2; g.beginPath(); g.roundRect(6, 6, w - 12, h - 12, r); g.fill();
      g.fillStyle = fg; g.font = `${size}px ${font}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, w / 2, h / 2 + 4); });
    D.sprite = (tx, sc) => { const s = new T.Sprite(new T.SpriteMaterial({ map: tx, transparent: true, depthWrite: false })); s.scale.set(sc[0], sc[1], 1); D.scene.add(s); return s; };

    // ---- the price tower: glass blocks, gold ledges, traders
    D.blocks = []; D.ledges = []; D.tags = [];
    const tower = D.group([0, 0, 0]); D.tower = tower; D.mark('tower', () => [0, 5, 0]);
    for (let i = 0; i < 10; i++) {
      const g = D.group([0, i * BH, 0], tower);
      const mat = D.mat('#19c486', { rough: .12, clearcoat: 1, clearcoatRoughness: .1, glow: .32, glowColor: '#0fa36c', transparent: true, opacity: .93 });
      D.add(D.box(2.0, .98, 2.0, .07), mat, [0, .49, 0], g);
      const inner = D.mat('#0c3b2c', { rough: .5 }); D.add(D.box(1.7, .7, 1.7, .05), inner, [0, .49, 0], g);   // dark core gives the glass depth
      const trim = D.mat('#d9b25a', { rough: .3, metal: .9 }); D.add(D.box(2.04, .05, 2.04, .02), trim, [0, .02, 0], g);
      const tx = canvasTex(512, 256, (c, w, h) => { c.fillStyle = '#ffffff'; c.font = '190px Anton'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('$' + (i + 1) * 10, w / 2, h / 2 + 10); });
      const face = new T.Mesh(new T.PlaneGeometry(1.7, .85), new T.MeshBasicMaterial({ map: tx, transparent: true, depthWrite: false }));
      face.position.set(0, .49, 1.012); g.add(face);
      // ledge and trader
      const ledge = D.group([1.6, i * BH - .02, .25], tower);
      D.add(D.box(1.1, .07, 1.3, .02), D.mat('#6e5222', { rough: .5, metal: .6 }), [0, 0, 0], ledge);
      const p = D.person('#22d38f', .8); p.g.position.set(0, .04, .05); ledge.add(p.g);
      D.blocks.push({ g, mat, face }); D.ledges.push({ g: ledge, p });
      const tag = D.sprite(label('PAID $' + (i + 1) * 10, '#ffc94d', '#121214', 512, 128, 'Anton', 78), [1.1, .275]); D.tags.push(tag);
    }
    D.mark('base', () => [0, 1.5 + Math.min(2, 0), 0]); D.mark('mid', () => [0, 5.5, 0]); D.mark('top', () => [.8, 9.6, 0]);

    // ---- Aman behind a velvet rope, on a crate
    const crate = D.add(D.box(.9, .55, .7, .03), D.mat('#6b4524', { rough: .8 }), [-3.2, .275, 2.6]); D.contact(crate, .7);
    for (let k = 0; k < 3; k++) D.add(D.box(.92, .04, .72, .01), D.mat('#4a2e17', { rough: .9 }), [-3.2, .12 + k * .16, 2.6]);
    const brass = D.mat('#b8893a', { rough: .5, metal: .8 });
    [-2.0, -4.4].forEach((x) => { D.add(new T.CylinderGeometry(.05, .05, .9, 20), brass, [x, .45, 3.6]); D.add(new T.SphereGeometry(.08, 20, 16), brass, [x, .93, 3.6]); D.add(new T.CylinderGeometry(.2, .22, .05, 24), brass, [x, .025, 3.6]); });
    const pts = []; for (let k = 0; k <= 16; k++) { const u = k / 16; pts.push([-2.0 - 2.4 * u, .86 - .28 * Math.sin(Math.PI * u), 3.6]); }
    D.add(D.tube(pts, .035), D.mat('#a3122a', { rough: .55, sheen: 1, sheenColor: new T.Color('#ff4466') }));
    D.aman = D.person('#14a3a8', 1.25, { pants: '#1f2d55', chest: 'AMAN', skin: '#b9784a', hair: '#1a1210' }); D.aman.g.position.set(-3.2, .55, 2.6); D.aman.g.rotation.y = .35; D.scene.add(D.aman.g);
    D.mark('aman', () => [-3.2, 1.3, 2.6]);
    D.amanTag = D.sprite(label('NAHI KHAREEDA', '#4f7dff', '#ffffff', 640, 128, 'Inter', 64), [1.6, .32]); D.amanTag.position.set(-3.0, 2.35, 2.7); D.amanTag.material.opacity = .85;
    // laughing crowd at the base (hook)
    D.crowd = [0, 1, 2, 3, 4].map((j) => { const p = D.person(j % 2 ? '#22d38f' : '#1db37a', .85); p.g.position.set(-.5 + j * .7, 0, 2.6 + (j % 2) * .5); p.g.rotation.y = -.9; D.scene.add(p.g); return p; });

    // ---- the LAST PRICE sign on cables
    D.signG = D.group([-1.7, 9.6, .6]);
    const stx = canvasTex(900, 460, (c, w, h) => { c.fillStyle = '#f3efe4'; c.beginPath(); c.roundRect(0, 0, w, h, 40); c.fill(); c.fillStyle = '#55555f'; c.font = '64px Inter'; c.textAlign = 'center'; c.fillText('LAST PRICE', w / 2, 110); c.fillStyle = '#0f7a4c'; c.font = '210px Anton'; c.fillText('$80', w / 2, 330); c.fillStyle = '#b8323a'; c.font = 'bold 46px Inter'; c.fillText('JO AAKHRI BUYER NE DIYA', w / 2, 420); });
    D.add(D.box(2.5, 1.3, .06, .03), D.mat('#e9e3d4', { rough: .7 }), [0, -1.95, 0], D.signG);
    const sface = new T.Mesh(new T.PlaneGeometry(2.42, 1.23), new T.MeshBasicMaterial({ map: stx })); sface.position.set(0, -1.95, .035); D.signG.add(sface);
    [-.9, .9].forEach((x) => D.add(new T.CylinderGeometry(.01, .01, 1.3, 6), D.mat('#9aa0ad', { metal: 1, rough: .3 }), [x, -.65, 0], D.signG));
    D.mark('signM', () => [-1.7, 8.0, .6]);

    // ---- FOR SALE, buyers queue, new buyer
    D.forSale = D.sprite(label('FOR SALE: $100', '#ff4d5e', '#ffffff', 640, 128, 'Anton', 76), [1.5, .3]); D.forSale.position.set(1.6, 10.9, .9);
    [3.2, 6.2].forEach((x) => { D.add(new T.CylinderGeometry(.04, .04, .8, 16), brass, [x, .4, 2.2]); D.add(new T.CylinderGeometry(.18, .2, .04, 20), brass, [x, .02, 2.2]); });
    D.add(D.tube([[3.2, .72, 2.2], [4.7, .5, 2.2], [6.2, .72, 2.2]], .025), D.mat('#a3122a', { rough: .5 }));
    D.newb = D.person('#5b8cff', .85); D.scene.add(D.newb.g);
    D.newTag = D.sprite(label('BUYER @ $40', '#5b8cff', '#ffffff', 560, 128, 'Anton', 72), [1.2, .27]);

    // ---- the bell that never rings
    D.bellG = D.group([0, 11.2, 0]);
    D.add(D.lathe([[0, .9], [.12, .88], [.3, .7], [.38, .3], [.48, .06], [.56, 0], [.5, -.02], [0, -.02]]), D.mat('#e0b54a', { rough: .22, metal: 1, side: T.DoubleSide }), [0, -.95, 0], D.bellG);
    D.add(new T.SphereGeometry(.1, 20, 16), D.mat('#a07a2a', { metal: 1, rough: .3 }), [0, -1.0, 0], D.bellG);
    D.add(new T.CylinderGeometry(.015, .015, .6, 6), D.mat('#777', { metal: 1 }), [0, .2, 0], D.bellG);
    D.xMat = D.mat('#ff3b4e', { glow: 1.2 }); D.xBars = [-1, 1].map((s) => { const m = D.add(D.box(1.6, .14, .05, .03), D.xMat, [0, -.55, .65], D.bellG); m.rotation.z = s * .78; return m; });
    D.mark('bellM', () => [0, 10.4, 0]);

    // ---- the field of 40 booms
    D.field = []; for (let i = 0; i < 40; i++) {
      const h = 1.2 + D.rnd(i + 3) * 3.2, red = [1, 3, 4, 7, 8, 10, 13, 15, 16, 18, 21, 22, 24, 27, 29, 31, 33, 35, 36, 38].includes(i);
      const mat = D.mat('#19c486', { rough: .15, clearcoat: 1, glow: .3, glowColor: '#0fa36c' });
      const m = D.add(D.box(1.0, 1, 1.0, .05), mat, [FIELD[0] + (i % 5 - 2) * 1.7, 0, FIELD[2] + (Math.floor(i / 5) - 3.5) * 1.7]);
      D.field.push({ m, h, red, mat });
    }
    D.mark('field', () => [FIELD[0], 2, FIELD[2]]);

    // ---- city skyline with lit windows, rain, specks
    const city = D.mat('#141a2b', { rough: .9 }); const winM = D.glow('#ffcf7a', 1.15);
    const wins = new T.InstancedMesh(new T.PlaneGeometry(.5, .7), winM, 900); let wi = 0; const o = new T.Object3D();
    for (let i = 0; i < 46; i++) {
      const x = (D.rnd(i * 7 + 1) - .5) * 120, z = -24 - D.rnd(i * 7 + 2) * 50, w = 3 + D.rnd(i * 7 + 3) * 4, h = 5 + D.rnd(i * 7 + 4) * 22;
      D.add(new T.BoxGeometry(w, h, w), city, [x, h / 2, z]);
      for (let k = 0; k < 19 && wi < 900; k++) { if (D.rnd(i * 50 + k) < .45) continue; o.position.set(x - w / 2 + .5 + D.rnd(i * 31 + k) * (w - 1), 1 + D.rnd(i * 17 + k) * (h - 2), z + w / 2 + .02); o.updateMatrix(); wins.setMatrixAt(wi++, o.matrix); }
    }
    wins.count = wi; D.scene.add(wins);
    const N = 420, rg = new T.BufferGeometry(); D.rainPos = new Float32Array(N * 6); rg.setAttribute('position', new T.BufferAttribute(D.rainPos, 3));
    D.rain = new T.LineSegments(rg, new T.LineBasicMaterial({ color: '#9fb4ff', transparent: true, opacity: .28 })); D.rain.frustumCulled = false; D.scene.add(D.rain);
    D.dust(140, [30, 16, 20], [4, 6, 0], '#9fb4ff', .25);
    D.sky = D.glow('#cfd8ff', 0); D.bolt = D.add(D.tube([[-6, 30, -40], [-4, 24, -40], [-7, 19, -40], [-5, 12, -40]], .15), D.sky);
  },

  draw(t, m, D) {
    const ease = (x) => x * x * (3 - 2 * x), cl = (x) => Math.max(0, Math.min(1, x));
    const hook = t < 2.45;
    // tower blocks
    for (let i = 0; i < 10; i++) {
      const B = D.blocks[i], L = D.ledges[i];
      let k = hook ? m.tower : m['b' + i];
      let y = i * BH + 4 * (1 - k), x = 0, z = 0, vis = k > .001, rot = 0;
      const f = m['f' + i] || 0;
      if (f > 0) { const s = i % 2 ? 1 : -1; x = s * 3.5 * f; z = 1.5 * f; y = y - (y + .5) * f * f; rot = s * f * 1.2; if (f > .98) vis = false; }
      const redK = FALL[i] !== undefined ? cl((t - FALL[i] + .25) / .25) : m.red;
      B.mat.color.set('#19c486').lerp(new D.THREE.Color('#e5354a'), Math.max(redK, FALL[i] !== undefined ? 0 : 0));
      B.mat.emissive.set('#0fa36c').lerp(new D.THREE.Color('#9a1426'), redK);
      B.g.visible = vis; B.g.position.set(x, y, z); B.g.rotation.set(0, 0, rot);
      // ledge and trader
      const gone = f > .05;
      L.g.visible = vis && !gone && k > .3; L.g.position.y = i * BH - .02 + 4 * (1 - k);
      let pose = 'stand';
      if (hook) pose = i % 3 ? 'laugh' : 'point';
      else if (t < APPEAR[i] + .7) pose = 'climb';
      else if (t > 10 && t < 13.6) pose = 'point';
      else if (i === 9 && t > 17.6 && t < 21.4) pose = 'sell';
      else if (t > 21.4 && t < 26.6) pose = 'panic';
      else if (t < APPEAR[i] + 1.8) pose = 'cheer';
      D.pose(L.p, pose, t, i * .37); L.p.g.rotation.y = hook ? -1.6 : (i === 9 && t > 17.6 ? -.6 - 1.6 * m.sell : -.3);
      L.p.shirt.color.set(t > 21.4 ? '#c9566a' : '#22d38f');
      const tg = D.tags[i], ta = !hook && t > APPEAR[i] + .3 && t < APPEAR[i] + 2.4 && t < 10 ? cl((t - APPEAR[i] - .3) / .25) * cl((APPEAR[i] + 2.4 - t) / .3) : 0;
      tg.visible = ta > 0; tg.material.opacity = ta; tg.position.set(1.6, i * BH + 1.2, .5);
    }
    // crowd only in the hook
    D.crowd.forEach((p, j) => { p.g.visible = hook; D.pose(p, j % 2 ? 'laugh' : 'point', t, j * .5); });
    D.pose(D.aman, 'stand', t, 0); D.amanTag.visible = hook || t > 33.5;
    // sign
    D.signG.visible = m.sign > .01; D.signG.position.y = 9.6 + 2.2 * (1 - m.sign); D.signG.rotation.z = m.signSwing * .25;
    // for sale
    const fs = cl((t - 18.0) / .3) * (t < 21.4 ? 1 : 0); D.forSale.visible = fs > 0; D.forSale.material.opacity = fs;
    // new buyer at $40
    D.newb.g.visible = m.newbuyer > 0; D.newb.g.position.set(2.8 - 2.4 * m.newbuyer, 0, 2.7); D.newb.g.rotation.y = -1.3 * (1 - m.newbuyer) - .2;
    D.pose(D.newb, m.newbuyer < .98 ? 'walk' : 'stand', t, .2);
    const nt = t > 25 && t < 26.6 ? cl((t - 25) / .3) : 0; D.newTag.visible = nt > 0; D.newTag.material.opacity = nt; D.newTag.position.set(.5, 1.3, 2.7);
    // bell
    D.bellG.visible = m.bell > .01; D.bellG.position.y = 11.2 + 1.5 * (1 - m.bell); D.bellG.rotation.z = m.bellSwing * .4;
    D.xBars.forEach((b, s) => { const q = cl(m.cross * 2 - s); b.visible = q > 0; b.scale.x = Math.max(.01, q); });
    // field
    D.field.forEach((F, i) => { const g = cl(m.grow * 1.6 - (i / 40) * .6); let h = F.h * (g * g * (3 - 2 * g));
      if (F.red) { const q = cl((t - 32.16 - (i % 7) * .05) / .5); h *= 1 - .82 * q; F.mat.color.set('#19c486').lerp(new D.THREE.Color('#e5354a'), cl(q * 3)); F.mat.emissive.set('#0fa36c').lerp(new D.THREE.Color('#9a1426'), cl(q * 3)); }
      else h *= 1 + .35 * m.rise;
      F.m.visible = h > .02; F.m.scale.y = Math.max(.02, h); F.m.position.y = Math.max(.02, h) / 2; });
    // rain, each drop from its own start
    const P = D.rainPos; for (let i = 0; i < P.length / 6; i++) {
      const sp = .7 + D.rnd(i + 900) * .6, x0 = (D.rnd(i + 1) - .3) * 34, z0 = (D.rnd(i + 2) - .5) * 26 + 2, y = 22 - ((t * 14 * sp + D.rnd(i + 3) * 22) % 22);
      const x = x0 - t * 1.5 * sp % 6; P.set([x, y, z0, x - .08, y - .55, z0], i * 6); }
    D.rain.geometry.attributes.position.needsUpdate = true;
    D.sky.power(9 * m['light.flash']); D.bolt.visible = m['light.flash'] > .05;
  },
});
