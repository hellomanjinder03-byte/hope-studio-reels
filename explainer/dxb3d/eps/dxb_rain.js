// Cloud seeding: radar finds the clouds, a turboprop fires salt flares, the drops grow and the rain falls.
(function () {
const S = TIMING.starts, k = (t, a, b) => E.ease(E.seg(t, a, b)), C = [22000, 0, 16000], RD = [C[0] - 2400, 0, C[2] + 2600];
const F0 = S[1] + 3.0, F1 = S[4] + 2.0;
const fly = (t) => E.lerp ? Math.min(1, Math.max(0, (t - F0) / (F1 - F0))) : 0;
const PP = (u) => [C[0] - 2400 + u * 4800, 1380, C[2] - 300 + Math.sin(u * 3) * 200];
function cam(t) {
  const u = fly(t), p = PP(u);
  if (t < S[1]) { const v = k(t, 0, S[1]); return { c: [C[0] - 3600 + 500 * v, 700 + 150 * v, C[2] - 4600 + 400 * v], l: [C[0], 1900, C[2]], fov: 50 }; }
  if (t < F0) { const v = k(t, S[1] + 1.6, F0); return { c: [RD[0] + 70 - 20 * v, 30 + 40 * v, RD[2] - 70], l: [RD[0] + 400 * v, 18 + 900 * v, RD[2] - 1200 * v], fov: 48 }; }
  if (t < S[2] + 1.5) return { c: [p[0] - 420, 1150, p[2] - 820], l: [p[0] + 10, p[1] - 40, p[2]], fov: 15 };
  if (t < S[3]) { const v = k(t, S[2] + 1.5, S[3]); return { c: [C[0] - 1500 + 300 * v, 350, C[2] - 2700], l: [C[0], 1200 - 400 * v, C[2]], fov: 50 }; }
  if (t < S[4]) { const v = k(t, S[3], S[4]); return { c: [RD[0] - 600 - 300 * v, 260 + 120 * v, RD[2] - 600], l: [C[0], 1300, C[2]], fov: 52 }; }
  const v = k(t, S[4], TIMING.total); return { c: [-900 - 400 * v, 220 + 60 * v, 4200 - 300 * v], l: [0, 1000, -1500], fov: 50, city: 1 };
}
window.SHOT = (t) => { const c = cam(t), u = fly(t), p = PP(u), rain = c.city ? 1 : k(t, S[2] + 2.5, S[3] + 1.5);
  return { cam: c.c.map((x, j) => x + 3 * Math.sin(t * 0.5 + j * 1.7)), look: c.l, fov: c.fov, tod: c.city ? 1.15 : 0.95, sunAz: -2.2, exposure: 1.12, fogNear: c.city ? 3000 : 1e5, fogFar: c.city ? 30000 : 2e5,
    rain: { dark: c.city ? 1 : 0, off: c.city ? [-22000, -18200] : [0, 0], py: 1380, fly: c.city ? 2 : u, flares: (t > F0 + 0.5 && t < S[3]) ? 1 : 0, rain, radar: (t < F0 + 1 || (t > S[3] && t < S[4])) ? 1 : 0 },
    pts: { plane: p, radar: [RD[0], 20, RD[2]], cloud: [C[0], 1900, C[2]] } }; };
})();
