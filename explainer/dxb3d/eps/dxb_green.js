// How Dubai stays green: desalination is costly, so wastewater is cleaned and piped back to parks and verges.
(function () {
const S = TIMING.starts, D = TIMING.durs, k = (t, a, b) => E.ease(E.seg(t, a, b));
const SZR = -700, DX = 5200, DZ = -1360, TX = 4300, TZ = 2400;
const C = (t, cam, look, fov = 42) => [t, { cam, look, fov }];
const K = [
  C(0, [-700, 42, SZR + 26], [300, 4, SZR + 40], 50),
  C(S[1] - 0.25, [-420, 60, SZR + 26], [500, 4, SZR + 40], 50),
  C(S[1] + 1.6, [DX + 520, 260, DZ + 620], [DX, 30, DZ - 120], 45),
  C(S[2] - 0.2, [DX + 420, 220, DZ + 520], [DX - 40, 30, DZ - 160], 45),
  C(S[2] + 1.2, [TX + 420, 330, TZ + 520], [TX + 20, 0, TZ - 20], 45),
  C(S[3] - 0.2, [TX + 340, 300, TZ + 440], [TX, 0, TZ - 40], 45),
  C(S[3] + 2.2, [5600, 3300, 5600], [2000, 0, 900], 45),
  C(S[4] - 0.2, [5300, 3100, 5300], [1800, 0, 800], 45),
  C(S[4] + 1.0, [160, 12, SZR - 20], [-60, 1, SZR - 42], 50),
  C(S[5] - 0.2, [120, 12, SZR - 20], [-100, 1, SZR - 42], 50),
  C(S[5] + 2.0, [-600, 46, SZR + 26], [400, 6, SZR + 40], 50),
  C(TIMING.total + 1, [-760, 52, SZR + 26], [300, 6, SZR + 40], 50),
];
function cam(t) { let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++; const [t0, a] = K[i], [t1, b] = K[i + 1], u = E.ease((t - t0) / (t1 - t0)), L = (x, y) => x + (y - x) * u;
  return { cam: [0, 1, 2].map((j) => L(a.cam[j], b.cam[j]) + 2 * Math.sin(t * 0.5 + j)), look: [0, 1, 2].map((j) => L(a.look[j], b.look[j])), fov: L(a.fov, b.fov) }; }
window.SHOT = (t) => {
  const s = cam(t);
  const pipes = k(t, S[3] + 0.4, S[3] + D[3] * 0.6), pumps = k(t, S[3] + D[3] * 0.4, S[3] + D[3] * 0.95);
  const spray = (t < S[1] + 0.5 || t > S[4] - 0.3) ? 1 : 0.3;
  const far = t > S[3] && t < S[4] + 0.6;
  return Object.assign(s, { tod: 1.15, sunAz: -2.25, exposure: 1.2, sx: far ? 2000 : s.look[0], sz: far ? 900 : s.look[2], green: { pipes: t > S[3] ? pipes : 0, pumps: t > S[3] ? pumps : 0, spray },
    fogNear: far ? 9000 : 4000, fogFar: far ? 40000 : 30000,
    pts: { desal: [DX, 60, DZ], plant: [TX - 40, 10, TZ - 60], verge: [60, 2, SZR - 40], park: [0, 3, 120], city: [0, 300, 0] } });
};
})();
