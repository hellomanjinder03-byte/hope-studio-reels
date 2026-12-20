// UAE vs Dubai vs Abu Dhabi: city hook, then the real emirates as a 3D map table, then back to the city.
(function () {
const S = TIMING.starts, D = TIMING.durs, k = (t, a, b) => E.ease(E.seg(t, a, b));
const MY = -20000, mf = Math.cos(24.5 * Math.PI / 180);
const MX = (lo, la) => [(lo - 54.3) * 600 * mf, -(la - 24.3) * 600];
const C = { abu: [53.9, 23.6], dubai: [55.3, 24.98], sharjah: [55.62, 25.22], ajman: [55.47, 25.41], umm: [55.68, 25.5], ras: [56.0, 25.65], fujairah: [56.27, 25.3], abucity: [54.37, 24.47] };
// camera keys: centre (lon/lat for map, metres for city), orbit angle, horizontal distance, height above the plane
const CITY = (t, ang, dist, h, ly, fov = 42) => [t, { city: 1, c: [0, 0], ang, dist, h, ly, fov }];
const MAPK = (t, lo, la, ang, dist, h, fov = 36) => [t, { city: 0, c: MX(lo, la), ang, dist, h, ly: 0, fov }];
const K1 = [CITY(0, 1.3, 1750, 150, 380), CITY(S[1] - 0.5, 1.5, 1500, 220, 400), CITY(S[1] + 0.01, 1.55, 1300, 3600, 0)];
const K2 = [MAPK(S[1], 54.6, 24.6, 1.5, 2500, 15000), MAPK(S[1] + 1.6, 54.0, 23.95, 1.55, 5200, 7900), MAPK(S[2], 54.0, 23.95, 1.62, 5100, 7750),
  MAPK(S[2] + 1.3, 55.78, 25.3, 1.45, 900, 1450), MAPK(S[3] - 0.1, 55.78, 25.3, 1.62, 860, 1400),
  MAPK(S[3] + 1.3, 54.0, 23.95, 1.5, 5200, 7900), MAPK(S[4] - 0.1, 54.0, 23.95, 1.58, 5100, 7750),
  MAPK(S[4] + 1.0, 55.2, 24.95, 1.6, 1500, 2300), MAPK(S[5] - 0.1, 55.2, 24.95, 1.68, 1450, 2250),
  MAPK(S[5] + 1.0, 54.6, 24.15, 1.55, 3400, 5200), MAPK(S[6] - 0.45, 54.6, 24.15, 1.62, 3300, 5100), MAPK(S[6] + 0.01, 55.27, 25.2, 1.62, 300, 500)];
const K3 = [CITY(S[6], 2.0, 1300, 2400, 300), CITY(S[6] + 1.8, 2.3, 1650, 160, 400), CITY(TIMING.total + 1, 2.55, 1750, 190, 410)];
function path(t, keys) {
  let i = 0; while (i < keys.length - 2 && t > keys[i + 1][0]) i++;
  const [t0, a] = keys[i], [t1, b] = keys[i + 1]; const u = E.ease((t - t0) / (t1 - t0));
  const L = (x, y) => x + (y - x) * u;
  const c = [L(a.c[0], b.c[0]), L(a.c[1], b.c[1])], ang = L(a.ang, b.ang) + 0.003 * Math.sin(t * 0.7), dist = Math.exp(L(Math.log(a.dist), Math.log(b.dist))), h = L(a.h, b.h);
  const y0 = a.city ? 0 : MY;
  return { cam: [c[0] + Math.cos(ang) * dist, y0 + h, c[1] + Math.sin(ang) * dist], look: [c[0], y0 + L(a.ly, b.ly), c[1]], fov: L(a.fov, b.fov), c };
}
const SMALL = [['ajman', 0.27], ['umm', 0.47], ['fujairah', 0.62], ['ras', 0.75], ['sharjah', 0.93]];
const ALL = ['abu', 'dubai', 'sharjah', 'ajman', 'umm', 'ras', 'fujairah'];
window.SHOT = (t) => {
  const city = t < S[1] || t >= S[6];
  const p = path(t, t < S[1] ? K1 : t < S[6] ? K2 : K3);
  if (city) return { tod: 1.32, sunAz: -2.25, cam: p.cam, look: p.look, fov: p.fov, exposure: 1.08 };
  const lift = {}, glow = {}, pins = {};
  // rise in, one after another
  ALL.forEach((e, i) => { lift[e] = -0.7 + 0.7 * k(t, S[1] + 0.9 + i * 0.16, S[1] + 1.5 + i * 0.16); glow[e] = 0; });
  let dim = 0;
  if (t > S[2]) { dim = 0.6 * k(t, S[2] + 0.5, S[2] + 1.2);
    SMALL.forEach(([e, f]) => { const t0 = S[2] + f * D[2] - 0.35; const on = k(t, t0, t0 + 0.4); const nx = SMALL.find((x) => x[1] > f); const settle = nx ? k(t, S[2] + nx[1] * D[2], S[2] + nx[1] * D[2] + 0.5) : 0; lift[e] = on * (1 - 0.55 * settle); glow[e] = on * (1 - 0.5 * settle); }); }
  if (t > S[3]) { const u = k(t, S[3], S[3] + 0.6); SMALL.forEach(([e]) => { lift[e] *= 1 - u; glow[e] *= 1 - u; }); lift.abu = k(t, S[3] + 0.3, S[3] + 1.1); glow.abu = lift.abu; dim = 0.6; pins.abu = k(t, S[3] + D[3] * 0.6, S[3] + D[3] * 0.6 + 0.4); }
  if (t > S[4]) { const u = k(t, S[4], S[4] + 0.6); lift.abu = 1 - 0.75 * u; glow.abu = 1 - u; lift.dubai = k(t, S[4] + 0.2, S[4] + 0.9); glow.dubai = lift.dubai; pins.dubai = lift.dubai; }
  if (t > S[5]) { const u = k(t, S[5], S[5] + 0.7); lift.abu = 0.25 + 0.55 * u; glow.abu = 0.7 * u; lift.dubai = 1 - 0.2 * u; glow.dubai = 1 - 0.3 * u; }
  const pts = {}; for (const e in C) { const [x, z] = MX(...C[e]); const lk = e === 'abucity' ? 'abu' : e; pts['c_' + e] = [x, MY + 34 + (lift[lk] || 0) * 90, z]; }
  return { tod: 0.75, sunAz: 1.1, map: 1, cam: p.cam, look: p.look, fov: p.fov, sx: p.c[0], sy: MY, sz: p.c[1], lift, glow, pins, dim, pts, fogNear: 1e6, fogFar: 2e6, exposure: 1.0 };
};
})();
