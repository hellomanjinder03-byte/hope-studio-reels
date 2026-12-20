// Burj Khalifa floors, 3D camera climbing the tower. Floor to metres about 3.78.
(function () {
const S = TIMING.starts, D = TIMING.durs, F = (f) => f * 3.78;
const K = [
  [0, { ang: 1.05, dist: 1650, h: 90, ly: 410, fov: 42 }],
  [S[1] - 0.25, { ang: 1.25, dist: 1450, h: 140, ly: 400, fov: 42 }],
  [S[1] + 1.3, { ang: 1.45, dist: 250, h: 30, ly: 42, fov: 38 }],
  [S[2] - 0.2, { ang: 1.62, dist: 230, h: 46, ly: 52, fov: 38 }],
  [S[2] + D[2], { ang: 1.75, dist: 980, h: 230, ly: 250, fov: 40 }],
  [S[3] + 1.3, { ang: 1.9, dist: 240, h: 450, ly: 452, fov: 38 }],
  [S[4] - 0.2, { ang: 2.1, dist: 215, h: 468, ly: 462, fov: 38 }],
  [S[4] + 1.4, { ang: 2.25, dist: 210, h: 565, ly: 568, fov: 38 }],
  [S[5] - 0.2, { ang: 2.4, dist: 205, h: 578, ly: 572, fov: 38 }],
  [S[5] + 2.0, { ang: 2.55, dist: 300, h: 790, ly: 760, fov: 40 }],
  [S[5] + 4.2, { ang: 2.7, dist: 1600, h: 150, ly: 420, fov: 42 }],
  [TIMING.total + 1, { ang: 2.8, dist: 1700, h: 170, ly: 420, fov: 42 }],
];
const k = (t, a, b) => E.ease(E.seg(t, a, b));
window.SHOT = (t) => {
  const s = E.orbit(t, K);
  const off = (t0) => 1 - k(t, t0, t0 + 0.6);
  const bands = [
    { y0: 0, y1: F(8), col: '#d9a441', a: k(t, S[1] + 1.0, S[1] + 1.6) * off(S[2] + 2.5) },
    { y0: F(9), y1: F(16), col: '#c99a6a', a: k(t, S[1] + D[1] * 0.5, S[1] + D[1] * 0.5 + 0.5) * off(S[2] + 2.5) },
    { y0: F(19), y1: F(108), col: '#2f8f86', a: k(t, S[2] + 0.2, S[2] + 0.9) * off(S[3] + 1.5), pulse: 1 },
    { y0: F(112), y1: F(121), col: '#5f86a6', a: k(t, S[3] + 0.6, S[3] + 1.1) * off(S[4] + 1) },
    { y0: F(122), y1: F(123), col: '#e0603e', a: k(t, S[3] + D[3] * 0.35, S[3] + D[3] * 0.35 + 0.4) * off(S[4] + 1) },
    { y0: F(124), y1: F(126), col: '#f0b040', a: k(t, S[3] + D[3] * 0.65, S[3] + D[3] * 0.65 + 0.4) * off(S[4] + 1) },
  ];
  if (t > S[4] - 0.5) {   // reuse the band slots for the upper floors
    bands[0] = { y0: 553, y1: 559, col: '#f0b040', a: k(t, S[4] + 0.2, S[4] + 0.7) * off(S[5] + 1.2) };
    bands[1] = { y0: F(152), y1: F(154.9), col: '#c7506e', a: k(t, S[4] + D[4] * 0.5, S[4] + D[4] * 0.5 + 0.5) * off(S[5] + 1.2), pulse: 1 };
    bands[2] = { y0: F(156), y1: 700, col: '#8d969c', a: k(t, S[5] + 0.3, S[5] + 0.8) * off(S[5] + 3.4) };
  }
  return Object.assign(s, { tod: 1.32, sunAz: -2.25, exposure: 1.08, fountain: 1, bands, ys: { hotel: F(4), res: F(12.5), homes: F(60), off: F(116), rest: F(122.5), top: F(125), deck: 556, lounge: F(153.5), mech: 660, tip: 828 } });
};
})();
