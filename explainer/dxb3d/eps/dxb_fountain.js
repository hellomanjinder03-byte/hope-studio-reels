// How the Dubai Fountain works: 150 m shooters, 275 m long, five circles and two arcs, oarsmen, lights, water in the air.
(function () {
const S = TIMING.starts, D = TIMING.durs, k = (t, a, b) => E.ease(E.seg(t, a, b));
const [cx, cz] = E.fw(0, 0), [lx, lz] = E.fw(-137, 0), [rx, rz] = E.fw(137, 0);
const P = E.path([
  [0, [820, 30, 860], [260, 75, 330], 50], [S[1] - 0.3, [700, 60, 760], [260, 80, 330], 50],
  [S[1] + 1.4, [cx + 140, 520, cz + 420], [cx, 0, cz - 20], 46], [S[2] - 0.2, [cx + 60, 540, cz + 460], [cx, 0, cz - 20], 46],
  [S[2] + 1.2, [cx + 210, 22, cz + 210], [cx, 40, cz], 52], [S[3] - 0.2, [cx + 170, 26, cz + 240], [cx - 20, 40, cz], 52],
  [S[3] + 1.2, [cx - 260, 40, cz + 260], [cx, 30, cz], 50], [S[4] - 0.2, [cx - 220, 50, cz + 300], [cx, 40, cz], 50],
  [S[4] + 1.2, [cx + 380, 160, cz + 520], [cx, 70, cz], 48], [S[5] - 0.2, [cx + 300, 180, cz + 560], [cx, 70, cz], 48],
  [S[5] + 2.0, [900, 70, 1000], [150, 180, 150], 48], [TIMING.total + 1, [980, 80, 1080], [150, 200, 150], 48]]);
window.SHOT = (t) => {
  const s = P(t);
  let fnt = { mode: 1, col: 0xeaf7ff, lights: 0.8 };
  if (t > S[1] && t < S[2]) fnt = { mode: 3, hi: t < S[1] + D[1] * 0.55 ? 'c' : 'arc', lights: 0.8 };
  if (t > S[2] && t < S[3]) fnt = { mode: 2, col: 0xf6fbff, lights: 0.7 };
  if (t > S[3] && t < S[4]) { const c = [0xffd38a, 0xff7fb2, 0x7fe8ff, 0xb9a2ff][Math.floor((t - S[3]) / 1.6) % 4]; fnt = { mode: 0, col: c, lights: 1.2 }; }
  if (t > S[4] && t < S[5]) fnt = { mode: 1, col: 0xeaf7ff, lights: 0.9 };
  if (t > S[5]) fnt = { mode: 2, col: 0xffd38a, lights: 1.0 };
  return Object.assign(s, { tod: 1.35, sunAz: -2.25, exposure: 1.12, sx: cx, sz: cz, fnt, pts: { left: [lx, 3, lz], right: [rx, 3, rz], mid: [cx, 3, cz], arc: [...E.fw(-60, 30)].reduce((a, v, i) => (i ? [a[0], 3, v] : [v]), []), ring: [...E.fw(55, 0)].reduce((a, v, i) => (i ? [a[0], 3, v] : [v]), []), top: [cx, 140, cz], oar: [...E.fw(-30, 36)].reduce((a, v, i) => (i ? [a[0], 40, v] : [v]), []) } });
};
})();
