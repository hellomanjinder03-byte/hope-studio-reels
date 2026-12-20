// No income tax: who pays for Dubai? Sheikh Zayed Road, the sea, the Salik gate, Downtown, the metro.
(function () {
const S = TIMING.starts, D = TIMING.durs;
const SZR = -700, SH = -1500;
const C = (t, cam, look, fov = 44) => [t, { cam, look, fov }];
const K = [
  C(0, [-1100, 560, SZR - 260], [0, 360, 0], 44),
  C(S[1] - 0.3, [-850, 600, SZR - 200], [0, 380, 0], 44),
  C(S[1] + 1.6, [200, 260, SH + 380], [-2600, 40, SH - 2600], 46),
  C(S[2] - 0.2, [0, 240, SH + 340], [-2800, 40, SH - 2500], 46),
  C(S[2] + 0.6, [-700, 520, SZR - 240], [-600, 10, SZR], 46),
  C(S[2] + 1.5, [-790, 26, SZR + 22], [-600, 10, SZR], 48),
  C(S[3] - 0.2, [-720, 22, SZR + 24], [-560, 10, SZR - 4], 48),
  C(S[3] + 1.6, [1200, 540, 1750], [260, 40, 650], 46),
  C(S[4] - 0.2, [1000, 520, 1650], [160, 40, 600], 46),
  C(S[4] + 1.4, [2300, 650, 2900], [700, 120, 1100], 46),
  C(S[5] - 0.2, [2000, 600, 2700], [500, 120, 1000], 46),
  C(S[5] + 0.7, [400, 560, 200], [-500, 20, SZR], 46),
  C(S[5] + 1.8, [-380, 30, SZR + 16], [-700, 16, SZR + 52], 50),
  C(TIMING.total + 1, [-470, 32, SZR + 14], [-760, 18, SZR + 52], 50),
];
function cam(t) { let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++; const [t0, a] = K[i], [t1, b] = K[i + 1], u = E.ease((t - t0) / (t1 - t0)), L = (x, y) => x + (y - x) * u;
  return { cam: [0, 1, 2].map((j) => L(a.cam[j], b.cam[j]) + 2 * Math.sin(t * 0.5 + j)), look: [0, 1, 2].map((j) => L(a.look[j], b.look[j])), fov: L(a.fov, b.fov) }; }
window.SHOT = (t) => { const s = cam(t); return Object.assign(s, { tod: 1.3, sunAz: -2.25, exposure: 1.1, sx: s.look[0], sz: s.look[2], trainX: -1300, pts: { salik: [-600, 13, SZR], mall: [260, 40, 700], villa: [0, 10, 300] } }); };
})();
