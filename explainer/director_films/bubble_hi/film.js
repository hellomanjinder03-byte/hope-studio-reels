// Bubble v2 (XAU Explained Hindi). Presentation pass after owner feedback 17 Dec 15:06: side on staging, one hero per
// shot, muted world, colour only for meaning, soft sounds that never sit on the voice. Voice, captions, the price
// scoreboard and the beat labels are laid on top by overlay.py.
const TM = {"S": [0.3, 3.55, 7.93, 10.76, 15.32, 19.51, 23.75, 29.3, 34.64], "total": 41.57, "appear": [3.63, 6.31, 6.93, 8.16, 8.72, 9.29, 11.44, 12.58, 19.59, 19.93], "bechne": 20.64, "koi": 22.56, "bubble": 27.71, "ghanti": 30.31, "chaalees": 31.39, "crash": 33.5, "save": 38.88, "jitna": 17.49, "nahi2": 8.37, "agla": 13.63, "bheed": 34.9, "asli8": 37.58, "fall": {"4": 25.6, "5": 25.28, "6": 24.96, "7": 24.64, "8": 24.32, "9": 24.0}};
const S = TM.S, APPEAR = TM.appear, FALL = TM.fall;
const TX = 1.4, BW = 2.4, BH = 1.0, FIELD = [34, 0, 0];
const HOOK_END = S[1] - .05;

const moves = {};
APPEAR.forEach((t, i) => { moves['b' + i] = [{ t: 0, v: 0 }, { t: t - .05, v: 0 }, { t: t + .35, v: 1, ease: 'fall', sound: 'thud', pitch: 1.25, db: i < 3 ? -10 : -15 }]; });
Object.entries(FALL).forEach(([i, t], k) => {
  const end = { t: t + .7, v: 1, ease: 'fall' };
  if (i === '9') Object.assign(end, { pull: .12, wind: .3, sound: 'hit', db: -2 }); else if (i === '4') Object.assign(end, { sound: 'thud', db: -6 }); else end.quiet = 'the collapse is carried by one hit and one thud';
  moves['f' + i] = [{ t: 0, v: 0 }, { t, v: 0 }, end];
});

film({
  title: 'Bubble v3 (Hindi)', seconds: TM.total, stage: '3d', size: [1080, 1920],
  look: { light: 'backlit', floor: '#0d1017', backdrop: '#1a2030', accent: '#ffc94d', haze: .07, edge: .32, key: '#fff0d8', rim: '#8fa3c8', fill: '#2a3142', fillP: .55, from: [-2, 6, 6], radius: 7 },
  lens: { blur: .2, bloom: .35, exposure: 1.1, grain: .03, vignette: .45, saturation: .9 },

  moves: {
    ...moves,
    red: [{ t: 0, v: 0 }, { t: S[6] + .1, v: 0 }, { t: S[6] + .5, v: 1, ease: 'soft', quiet: 'rides on the first fall' }],
    sell: [{ t: 0, v: 0 }, { t: TM.bechne - .3, v: 0 }, { t: TM.bechne + .4, v: 1, ease: 'io', pull: .12, sound: 'slide', db: -16 }],
    newbuyer: [{ t: 0, v: 0 }, { t: FALL['4'] + .6, v: 0 }, { t: FALL['4'] + 1.5, v: 1, ease: 'out', sound: 'tap', db: -16 }],
    bell: [{ t: 0, v: 0 }, { t: S[7] + .1, v: 0 }, { t: S[7] + .8, v: 1, ease: 'out', sound: 'air', db: -18 }],
    cross: [{ t: 0, v: 0 }, { t: TM.ghanti, v: 0 }, { t: TM.ghanti + .3, v: 1, ease: 'snap', sound: 'click', db: -12 }],
    grow: [{ t: 0, v: 0 }, { t: TM.chaalees, v: 0 }, { t: TM.chaalees + 1.0, v: 1, ease: 'out', quiet: 'grows under the voice' }],
    crash: [{ t: 0, v: 0 }, { t: TM.crash, v: 0 }, { t: TM.crash + .45, v: 1, ease: 'fall', sound: 'thud', db: -8 }],
    rise: [{ t: 0, v: 0 }, { t: S[8], v: 0 }, { t: TM.total - .2, v: 1, ease: 'soft', quiet: 'slow growth under the voice' }],
    tower: [{ t: 0, v: 1 }, { t: HOOK_END - .35, v: 1 }, { t: HOOK_END, v: 0, ease: 'in', quiet: 'flashback cut, under the gap' }],
  },
  follows: { bellSwing: { of: 'bell', swing: .8, damp: .12, gain: .35 } },
  light: {
    key: [{ t: 0, v: 1 }, { t: S[6], v: 1 }, { t: S[6] + .4, v: 1.25 }, { t: S[7], v: 1 }],
    color: [{ t: 0, v: '#fff0d8' }, { t: S[6], v: '#fff0d8' }, { t: S[6] + .5, v: '#ffb0a8' }, { t: S[7], v: '#fff0d8' }],
    flash: [{ t: 0, v: 0 }, { t: FALL['9'] - .05, v: 0 }, { t: FALL['9'] + .05, v: 1, ease: 'out' }, { t: FALL['9'] + .7, v: 0, ease: 'soft' }],
  },
  focus: [{ t: 0, on: 'tower' }, { t: S[1], on: 'base', over: .4 }, { t: S[2], on: 'mid', over: .8 }, { t: S[3], on: 'upper', over: .8 },
    { t: S[5], on: 'top', over: .5 }, { t: TM.koi - .5, on: 'queue', over: .6 }, { t: S[6], on: 'tower', over: .5 }, { t: S[7], on: 'bellM', over: .5 },
    { t: TM.chaalees, on: 'field', over: .6 }, { t: S[8], on: 'aman', over: .6 }],
  camera: [
    { t: 0, pos: [0, 5.0, 13.0], look: [0, 5.0, 0], fov: 50 },
    { t: HOOK_END - .1, pos: [0, 5.0, 12.0], look: [0, 5.0, 0], fov: 50 },
    { t: S[1] + .45, pos: [.35, 2.2, 9.0], look: [.35, 2.0, 0], fov: 50 },
    { t: S[2], pos: [.35, 2.8, 9.0], look: [.35, 2.6, 0], fov: 50 },
    { t: S[3], pos: [.35, 4.8, 9.4], look: [.35, 4.6, 0], fov: 50 },
    { t: S[4], pos: [.35, 7.0, 9.6], look: [.35, 6.8, 0], fov: 50 },
    { t: S[5] - .2, pos: [.35, 8.0, 9.0], look: [.35, 7.8, 0], fov: 50 },
    { t: S[5] + .5, pos: [.35, 9.6, 8.6], look: [.35, 9.4, 0], fov: 50 },
    { t: TM.koi - .7, pos: [.35, 9.6, 8.6], look: [.35, 9.4, 0], fov: 50 },
    { t: TM.koi + .1, pos: [-.8, 2.4, 10.0], look: [-.8, 2.2, 0], fov: 50 },
    { t: S[6] + .35, pos: [-.2, 5.0, 15.0], look: [-.2, 5.0, 0], fov: 50 },
    { t: S[7] - .1, pos: [-.2, 4.6, 13.6], look: [-.2, 4.6, 0], fov: 50 },
    { t: S[7] + .6, pos: [TX, 11.3, 7.0], look: [TX, 11.3, 0], fov: 50 },
    { t: TM.chaalees - .45, pos: [TX, 11.3, 6.7], look: [TX, 11.3, 0], fov: 50 },
    { t: TM.chaalees + .15, pos: [FIELD[0], 3.2, 12], look: [FIELD[0], 3.2, 0], fov: 50 },
    { t: S[8] - .2, pos: [FIELD[0], 3.2, 11.4], look: [FIELD[0], 3.2, 0], fov: 50 },
    { t: S[8] + .45, pos: [-1.2, 2.6, 9.5], look: [-1.0, 2.4, 0], fov: 50 },
    { t: TM.total, pos: [-1.6, 1.9, 7.2], look: [-1.6, 1.8, 0], fov: 50, ease: 'soft' },
  ],
  sound: { bed: { s: 'night', db: -14 }, hush: [[FALL['9'] - .6, FALL['9'] + .05]], cues: [{ t: FALL['9'] + .05, s: 'rumble', db: -6, for: 'thunder as the top gives way' }, { t: TM.save, s: 'pop', db: -14, for: 'save and share box' }] },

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

    D.floor('#0d1017', { rough: .6 });
    const canvasTex = (w, h, paint) => { const c = document.createElement('canvas'); c.width = w; c.height = h; paint(c.getContext('2d'), w, h); const tx = new T.CanvasTexture(c); tx.colorSpace = T.SRGBColorSpace; tx.anisotropy = 8; return tx; };
    const label = (txt, bg, fg, w = 512, h = 120, size = 70) => canvasTex(w, h, (g) => { g.fillStyle = bg; g.beginPath(); g.roundRect(4, 4, w - 8, h - 8, 18); g.fill(); g.fillStyle = fg; g.font = `${size}px Anton`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, w / 2, h / 2 + 3); });
    D.sprite = (tx, sc) => { const s = new T.Sprite(new T.SpriteMaterial({ map: tx, transparent: true, depthWrite: false })); s.scale.set(sc[0], sc[1], 1); D.scene.add(s); return s; };
    const steel = D.mat('#3a4150', { rough: .45, metal: .7 });

    // ---- the price tower (hero): big glass blocks, side on, price on the front face
    D.blocks = []; D.ledges = []; D.tags = [];
    D.mark('tower', () => [TX, 5, 0]); D.mark('base', () => [TX - .8, 1.5, 0]); D.mark('mid', () => [TX - .8, 4.2, 0]); D.mark('upper', () => [TX - .8, 6.6, 0]); D.mark('top', () => [TX - .8, 9.4, 0]);
    for (let i = 0; i < 10; i++) {
      const g = D.group([TX, i * BH, 0]);
      const mat = D.mat('#1fae78', { rough: .18, clearcoat: 1, clearcoatRoughness: .15, glow: .18, glowColor: '#0f8a5c', transparent: true, opacity: .95 });
      D.add(D.box(BW, BH - .03, BW, .05), mat, [0, (BH - .03) / 2, 0], g);
      D.add(D.box(BW - .3, BH - .25, BW - .3, .04), D.mat('#0b2f23', { rough: .6 }), [0, BH / 2, 0], g);
      D.add(D.box(BW + .03, .04, BW + .03, .01), D.mat('#9aa4b5', { rough: .35, metal: .8 }), [0, .02, 0], g);
      const tx = canvasTex(512, 256, (c, w, h) => { c.fillStyle = '#f4f6f2'; c.font = '170px Anton'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('$' + (i + 1) * 10, w / 2, h / 2 + 8); });
      const face = new T.Mesh(new T.PlaneGeometry(1.9, .95), new T.MeshBasicMaterial({ map: tx, transparent: true, depthWrite: false })); face.position.set(0, BH / 2, BW / 2 + .012); g.add(face);
      // fire escape ledge on the left of the tower, with a rail
      const ledge = D.group([TX - BW / 2 - .55, i * BH, .35]);
      D.add(D.box(1.1, .06, 1.0, .01), steel, [0, 0, 0], ledge);
      D.add(new T.CylinderGeometry(.015, .015, 1.1, 6), steel, [0, .45, .48], ledge).rotation.z = Math.PI / 2;
      [-.53, .53].forEach((x) => D.add(new T.CylinderGeometry(.015, .015, .45, 6), steel, [x, .23, .48], ledge));
      const p = D.person('#38d39a', .82); p.g.position.set(-.1, .03, 0); ledge.add(p.g);
      D.blocks.push({ g, mat }); D.ledges.push({ g: ledge, p });
      const tag = D.sprite(label('PAID $' + (i + 1) * 10, '#0f1a16', '#5df0b4', 420, 110, 64), [.95, .25]); D.tags.push(tag);
    }
    // ladder rails between the ledges
    [-.98, -.12].forEach((dx) => D.add(new T.CylinderGeometry(.02, .02, 10.4, 6), steel, [TX - BW / 2 - .55 + dx, 5.2, -.1]));
    for (let k = 0; k < 40; k++) D.add(new T.CylinderGeometry(.012, .012, .86, 6), steel, [TX - BW / 2 - .55 - .55, .12 + k * .26, -.1]).rotation.z = Math.PI / 2;

    // ---- Aman (the one who did not buy): bottom left, on a crate behind a velvet rope, blue shirt
    const AX = -2.55;
    const crate = D.add(D.box(.8, .5, .6, .03), D.mat('#7a5230', { rough: .8 }), [AX, .25, .6]); D.contact(crate, .6);
    for (let k = 0; k < 3; k++) D.add(D.box(.82, .035, .62, .01), D.mat('#55361c', { rough: .9 }), [AX, .1 + k * .15, .6]);
    const brass = D.mat('#a8843f', { rough: .45, metal: .8 });
    [AX + .9, AX - .9].forEach((x) => { D.add(new T.CylinderGeometry(.04, .04, .8, 16), brass, [x, .4, 1.3]); D.add(new T.SphereGeometry(.065, 16, 12), brass, [x, .83, 1.3]); D.add(new T.CylinderGeometry(.16, .18, .04, 20), brass, [x, .02, 1.3]); });
    const pts = []; for (let k = 0; k <= 16; k++) { const u = k / 16; pts.push([AX + .9 - 1.8 * u, .76 - .22 * Math.sin(Math.PI * u), 1.3]); }
    D.add(D.tube(pts, .03), D.mat('#8e1a2c', { rough: .6, sheen: 1, sheenColor: new T.Color('#ff5a6e') }));
    D.aman = D.person('#4f86ff', 1.05, { pants: '#22283a', chest: 'AMAN', skin: '#b9784a', hair: '#1a1210' }); D.aman.g.position.set(AX, .5, .6); D.scene.add(D.aman.g);
    D.mark('aman', () => [AX, 1.1, .6]);
    D.amanLight = new T.PointLight('#cfd9ff', 6, 5, 1.4); D.amanLight.position.set(AX + .6, 2.2, 2.2); D.scene.add(D.amanLight);

    // ---- empty buyers' queue at the base (beat 5)
    D.queue = D.group([-.6, 0, 1.9]);
    [-.9, .9].forEach((x) => { D.add(new T.CylinderGeometry(.035, .035, .75, 14), brass, [x, .37, 0], D.queue); D.add(new T.CylinderGeometry(.15, .16, .04, 18), brass, [x, .02, 0], D.queue); });
    D.add(D.tube([[-.9, .68, 0], [0, .5, 0], [.9, .68, 0]], .022), D.mat('#8e1a2c', { rough: .6 }), [0, 0, 0], D.queue);
    D.mark('queue', () => [-.6, 1.0, 1.9]);
    D.newb = D.person('#c9ced8', .85); D.scene.add(D.newb.g);

    // ---- the bell that nobody rings
    D.bellG = D.group([TX, 12.4, 0]);
    D.add(D.lathe([[0, .9], [.12, .88], [.3, .7], [.38, .3], [.48, .06], [.56, 0], [.5, -.02], [0, -.02]]), D.mat('#d8ae4a', { rough: .25, metal: 1, side: T.DoubleSide }), [0, -.95, 0], D.bellG);
    D.add(new T.SphereGeometry(.1, 20, 16), D.mat('#9a7426', { metal: 1, rough: .3 }), [0, -1.0, 0], D.bellG);
    D.add(new T.CylinderGeometry(.015, .015, .8, 6), steel, [0, .3, 0], D.bellG);
    D.xMat = D.mat('#e8404f', { glow: .8 }); D.xBars = [-1, 1].map((s) => { const m = D.add(D.box(1.5, .13, .05, .03), D.xMat, [0, -.55, .65], D.bellG); m.rotation.z = s * .78; return m; });
    D.mark('bellM', () => [TX, 11.3, 0]);

    // ---- 40 booms: a clean front on grid of bars, 8 across, 5 rows
    D.field = []; const reds = [2, 4, 7, 9, 10, 13, 15, 16, 19, 20, 22, 25, 27, 28, 31, 33, 34, 36, 37, 39];
    for (let i = 0; i < 40; i++) {
      const col = i % 8, row = Math.floor(i / 8), mat = D.mat('#2fc489', { rough: .3, glow: .35, glowColor: '#16a06b' });
      const m = D.add(D.box(.42, 1, .3, .04), mat, [FIELD[0] - 2.6 + col * .74, 0, 0]);
      D.field.push({ m, mat, red: reds.includes(i), base: .9 + row * 1.15, h: .7 + D.rnd(i + 5) * .25 });
    }
    D.add(D.box(7, 6.4, .05, .1), D.mat('#121722', { rough: .9 }), [FIELD[0], 3.2, -.4]);
    D.mark('field', () => [FIELD[0], 3.2, 0]);

    // ---- muted city far behind, few dim windows, soft rain
    const city = D.mat('#1b2130', { rough: .95 }); const winM = D.glow('#d9b77a', .55);
    const wins = new T.InstancedMesh(new T.PlaneGeometry(.45, .6), winM, 300); let wi = 0; const o = new T.Object3D();
    for (let i = 0; i < 40; i++) {
      const x = (D.rnd(i * 7 + 1) - .5) * 110, z = -26 - D.rnd(i * 7 + 2) * 40, w = 3 + D.rnd(i * 7 + 3) * 4, h = 4 + D.rnd(i * 7 + 4) * 16;
      D.add(new T.BoxGeometry(w, h, w), city, [x, h / 2, z]);
      for (let k = 0; k < 9 && wi < 300; k++) { if (D.rnd(i * 50 + k) < .55) continue; o.position.set(x - w / 2 + .5 + D.rnd(i * 31 + k) * (w - 1), 1 + D.rnd(i * 17 + k) * (h - 2), z + w / 2 + .02); o.updateMatrix(); wins.setMatrixAt(wi++, o.matrix); }
    }
    wins.count = wi; D.scene.add(wins);
    const N = 260, rg = new T.BufferGeometry(); D.rainPos = new Float32Array(N * 6); rg.setAttribute('position', new T.BufferAttribute(D.rainPos, 3));
    D.rain = new T.LineSegments(rg, new T.LineBasicMaterial({ color: '#aab8d8', transparent: true, opacity: .13 })); D.rain.frustumCulled = false; D.scene.add(D.rain);
    D.sky = D.glow('#dfe6ff', 0); D.bolt = D.add(D.tube([[-9, 28, -40], [-7, 22, -40], [-10, 17, -40], [-8, 11, -40]], .12), D.sky);
  },

  draw(t, m, D) {
    const cl = (x) => Math.max(0, Math.min(1, x)), C = (h) => new D.THREE.Color(h);
    const hook = t < HOOK_END;
    for (let i = 0; i < 10; i++) {
      const B = D.blocks[i], L = D.ledges[i];
      const k = hook ? m.tower : m['b' + i];
      let y = i * BH + 5 * (1 - k), x = TX, z = 0, rot = 0, vis = k > .001;
      const f = m['f' + i] || 0;
      if (f > 0) { x = TX + 3.2 * f; z = 2.5 * f; y = y - (y + .6) * f * f; rot = -f * 1.1; if (f > .98) vis = false; }
      const redK = FALL[i] !== undefined ? cl((t - FALL[i] + .25) / .25) : m.red;
      B.mat.color.copy(C('#1fae78')).lerp(C('#d8394b'), redK); B.mat.emissive.copy(C('#0f8a5c')).lerp(C('#8a1424'), redK);
      B.g.visible = vis; B.g.position.set(x, y, z); B.g.rotation.set(0, 0, rot);
      const gone = f > .05;
      L.g.visible = vis && !gone && k > .3; L.g.position.y = i * BH + 5 * (1 - k);
      let pose = 'stand';
      if (hook) pose = i % 3 ? 'laugh' : 'point';
      else if (t < APPEAR[i] + .6) pose = 'climb';
      else if (i === 9 && t > TM.bechne - .3 && t < S[6]) pose = 'sell';
      else if (t > S[6] && t < S[7]) pose = 'panic';
      else if (t < APPEAR[i] + 1.3) pose = 'cheer';
      D.pose(L.p, pose, t, i * .37);
      L.p.g.rotation.y = hook ? -.9 : (i === 9 && t > TM.bechne - .3 ? -.2 - 1.2 * m.sell : .15);
      L.p.shirt.color.copy(C('#38d39a')).lerp(C('#d86070'), m.red);
      // one PAID label at a time: the newest buyer only
      const next = APPEAR[i + 1] ?? 99, ta = !hook && t > APPEAR[i] + .35 && t < Math.min(next, APPEAR[i] + 2.6) && t < S[4] ? cl((t - APPEAR[i] - .35) / .25) * cl((Math.min(next, APPEAR[i] + 2.6) - t) / .25) : 0;
      D.tags[i].visible = ta > 0; D.tags[i].material.opacity = ta; D.tags[i].position.set(TX - BW / 2 - 1.15, i * BH + 1.05, .6);
    }
    D.pose(D.aman, hook || t > 34.7 ? 'stand' : 'stand', t, 0); D.aman.g.rotation.y = hook ? .55 : .2;
    D.queue.visible = t > TM.koi - 1.2 && t < S[6] + .1;
    D.newb.g.visible = m.newbuyer > 0; D.newb.g.position.set(-2.6 + 2.1 * m.newbuyer, 0, 1.6); D.newb.g.rotation.y = 1.4 * (1 - m.newbuyer); D.pose(D.newb, m.newbuyer < .98 ? 'walk' : 'stand', t, .2);
    D.bellG.visible = m.bell > .01; D.bellG.position.y = 12.4 + 1.5 * (1 - m.bell); D.bellG.rotation.z = m.bellSwing * .35;
    D.xBars.forEach((b, s) => { const q = cl(m.cross * 2 - s); b.visible = q > 0; b.scale.x = Math.max(.01, q); });
    D.field.forEach((F, i) => { const g = cl(m.grow * 1.5 - (i / 40) * .5); let h = F.h * g * g * (3 - 2 * g);
      if (F.red) { const q = cl((t - TM.crash - (i % 6) * .04) / .4); h *= 1 - .7 * q; F.mat.color.copy(C('#2fc489')).lerp(C('#e0414f'), cl(q * 3)); F.mat.emissive.copy(C('#16a06b')).lerp(C('#8a1424'), cl(q * 3)); }
      else h *= 1 + .25 * m.rise;
      F.m.visible = h > .02; F.m.scale.y = Math.max(.02, h); F.m.position.y = F.base + Math.max(.02, h) / 2; });
    const P = D.rainPos; for (let i = 0; i < P.length / 6; i++) {
      const sp = .7 + D.rnd(i + 900) * .6, x0 = (D.rnd(i + 1) - .5) * 30, z0 = (D.rnd(i + 2) - .5) * 14 - 2, y = 20 - ((t * 12 * sp + D.rnd(i + 3) * 20) % 20);
      P.set([x0, y, z0, x0 - .05, y - .45, z0], i * 6); }
    D.rain.geometry.attributes.position.needsUpdate = true;
    D.sky.power(7 * m['light.flash']); D.bolt.visible = m['light.flash'] > .05;
  },
});
