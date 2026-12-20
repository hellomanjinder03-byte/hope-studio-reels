// DIFC: a district of Dubai with its own English language common law courts. The Gate, the boundary glow, the courts.
(function () {
const S = TIMING.starts, D = TIMING.durs, k = (t, a, b) => E.ease(E.seg(t, a, b));
const GX = 1150, GZ = -360, CX = 900, CZ = -210;
const C = (t, cam, look, fov = 42) => [t, { cam, look, fov }];
const K = [
  C(0, [GX + 60, 26, GZ + 470], [GX, 44, GZ], 46),
  C(S[1] - 0.3, [GX + 20, 34, GZ + 260], [GX, 44, GZ], 46),
  C(S[1] + 2.0, [GX + 1100, 1150, GZ - 1250], [GX, 0, GZ + 80], 45),
  C(S[2] - 0.2, [GX + 1250, 1050, GZ - 900], [GX, 0, GZ + 80], 45),
  C(S[3] - 0.2, [GX - 1100, 900, GZ - 1100], [GX, 0, GZ + 80], 45),
  C(S[3] + 1.4, [CX + 120, 24, CZ + 200], [CX, 14, CZ], 48),
  C(S[4] - 0.2, [CX - 70, 28, CZ + 210], [CX, 16, CZ], 48),
  C(S[4] + 0.9, [CX + 300, 420, CZ + 700], [GX - 100, 40, GZ + 100], 46),
  C(S[4] + 2.4, [GX + 2600, 3200, GZ - 3800], [GX - 300, 0, GZ + 200], 45),
  C(S[5] - 0.2, [GX + 2200, 3000, GZ - 3600], [GX - 300, 0, GZ + 200], 45),
  C(S[5] + 2.0, [GX - 90, 32, GZ + 420], [GX, 46, GZ], 46),
  C(TIMING.total + 1, [GX - 140, 30, GZ + 470], [GX, 46, GZ], 46),
];
function cam(t) { let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++; const [t0, a] = K[i], [t1, b] = K[i + 1], u = E.ease((t - t0) / (t1 - t0)), L = (x, y) => x + (y - x) * u;
  return { cam: [0, 1, 2].map((j) => L(a.cam[j], b.cam[j]) + 2 * Math.sin(t * 0.5 + j)), look: [0, 1, 2].map((j) => L(a.look[j], b.look[j])), fov: L(a.fov, b.fov) }; }
window.SHOT = (t) => {
  const s = cam(t);
  const edge = k(t, S[1] + 0.8, S[1] + 2.0) * (1 - k(t, S[5] + 0.5, S[5] + 1.5));
  return Object.assign(s, { tod: 1.3, sunAz: -2.25, exposure: 1.12, sx: GX, sz: GZ, difc: { edge },
    pts: { gate: [GX, 70, GZ], courts: [CX, 26, CZ], dfsa: [GX + 240, 260, GZ + 60], inside: [GX + 200, 2, GZ + 300], outside: [GX + 1000, 2, GZ + 900], district: [GX, 2, GZ + 90] } });
};
})();
