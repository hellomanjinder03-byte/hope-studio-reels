// Dubai's deep sewer tunnels: a cut-away under Downtown, TBM, shafts, gravity flow, pump stations switching off.
(function () {
const S = TIMING.starts, D = TIMING.durs, T_ = TIMING.total, k = (t, a, b) => E.ease(E.seg(t, a, b));
const ZC = 250, cy = (x) => -45 - 45 * (x + 1800) / 3600;
const dig = (t) => t < S[1] ? 0.47 + 0.035 * k(t, 0, S[1]) : 1;
const xd = (t) => -1800 + 3600 * dig(t);
const C = (t, cam, look, fov = 46) => [t, cam, look, fov];
window.SHOT = (t) => {
  const x = xd(t), y = cy(x);
  let K;
  if (t < S[1]) K = [C(0, [x - 70, y + 14, ZC + 120], [x, y + 2, ZC - 4], 46), C(1.6, [x - 140, y + 30, ZC + 260], [x, y + 30, ZC - 4], 48),
                      C(S[1] - 0.4, [-260, 20, ZC + 620], [0, -15, 0], 58), C(S[1] + 0.1, [-270, 24, ZC + 640], [0, -10, 0], 58)];
  else if (t < S[2]) K = [C(S[1], [620, 360, 760], [0, 0, -160], 46), C(S[2], [480, 320, 680], [-60, 0, -180], 46)];
  else if (t < S[3]) K = [C(S[2], [-1000, 30, ZC + 300], [-1000, -45, ZC], 46), C(S[3], [380, 20, ZC + 300], [380, -60, ZC], 46)];
  else if (t < S[4]) K = [C(S[3], [-540, cy(-540) + 16, ZC + 44], [-520, cy(-520) - 4, ZC - 4], 46), C(S[4], [-470, cy(-470) + 16, ZC + 44], [-450, cy(-450) - 4, ZC - 4], 46)];
  else if (t < S[5]) K = [C(S[4], [-700, 340, 720], [100, 0, -160], 46), C(S[5], [-600, 320, 660], [150, 0, -160], 46)];
  else K = [C(S[5], [500, 30, ZC + 900], [0, 10, 0], 58), C(T_ + 0.5, [420, 50, ZC + 1300], [0, 40, 0], 58)];
  let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++;
  const a = K[i], b = K[i + 1], u = E.ease((t - a[0]) / Math.max(0.01, b[0] - a[0])), L = (p, q) => p + (q - p) * u;
  const cam = [0, 1, 2].map((j) => L(a[1][j], b[1][j]) + 0.6 * Math.sin(t * 0.5 + j * 1.7)), look = [0, 1, 2].map((j) => L(a[2][j], b[2][j]));
  const under = t < S[1] || (t >= S[2] && t < S[4]) || t >= S[5];
  const sew = { cut: under ? 1 : 0, dig: dig(t), spin: t < S[1] ? 1 : 0, flow: t >= S[2] ? 1 : 0.2,
    shafts: t >= S[2] ? k(t, S[2] + 0.3, S[2] + D[2] * 0.7) : 0, links: t >= S[2] ? k(t, S[2] + D[2] * 0.5, S[3]) : 0,
    pumps: (t >= S[1] && t < S[2]) ? 1 : (t >= S[4] && t < S[5]) ? 1 - k(t, S[4] + 0.6, S[5] - 0.4) : -1, mains: (t >= S[1] && t < S[2]) ? k(t, S[1] + 0.3, S[1] + 1.5) : (t >= S[4] && t < S[5]) ? 1 : 0 };
  return { cam, look, fov: L(a[3], b[3]), tod: 1.4, sunAz: -2.25, exposure: 1.15, sx: under ? 0 : look[0], sz: under ? 0 : look[2], sew,
    pts: { tbm: [x, y, ZC], ground: [x, 0, ZC], deep: [600, cy(600), ZC], top: [0, 828, 0], flow: [-300, cy(-300), ZC] } };
};
})();
