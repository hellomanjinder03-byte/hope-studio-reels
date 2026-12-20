// Palm Jumeirah: why it doesn't wash away. The island is rewound and rebuilt: crescent of rock, crane, rainbowing, compaction, villas.
(function () {
const S = TIMING.starts, D = TIMING.durs, k = (t, a, b) => E.ease(E.seg(t, a, b));
const PX = -7300, PZ = -4700, CRZ = PZ - 250, BX = PX + Math.cos(Math.PI * 1.3) * 1950, BZ = CRZ + Math.sin(Math.PI * 1.3) * 1950;
const C = (t, cam, look, fov = 42) => [t, { cam, look, fov }];
const K = [
  C(0, [PX + 1300, 4300, PZ + 3400], [PX, 0, PZ - 700]),
  C(S[1] - 0.2, [PX + 300, 3600, PZ + 2600], [PX, 0, PZ - 900]),
  C(S[1] + 2.2, [PX + 2300, 700, CRZ - 900], [PX + 300, 0, CRZ - 1700], 45),
  C(S[2] - 0.2, [PX + 1500, 520, CRZ - 1500], [PX - 300, 0, CRZ - 1750], 45),
  C(S[2] + 1.2, [BX + 150, 70, BZ + 190], [BX, 26, BZ - 10], 45),
  C(S[3] - 0.2, [BX + 120, 60, BZ + 140], [BX, 24, BZ - 20], 45),
  C(S[3] + 1.6, [PX + 1700, 1100, PZ + 900], [PX, 0, PZ - 500], 45),
  C(S[4] - 0.2, [PX + 1200, 900, PZ + 700], [PX - 200, 0, PZ - 600], 45),
  C(S[4] + 1.2, [PX + 620, 70, PZ - 120], [PX + 300, 10, PZ - 600], 48),
  C(S[5] - 0.2, [PX + 560, 80, PZ - 200], [PX + 200, 10, PZ - 700], 48),
  C(S[5] + 2.6, [PX - 1400, 3900, PZ + 3300], [PX, 0, PZ - 700], 42),
  C(TIMING.total + 1, [PX - 1700, 4200, PZ + 3500], [PX, 0, PZ - 700], 42),
];
function cam(t) {
  let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++;
  const [t0, a] = K[i], [t1, b] = K[i + 1], u = E.ease((t - t0) / (t1 - t0)), L = (x, y) => x + (y - x) * u;
  return { cam: [0, 1, 2].map((j) => L(a.cam[j], b.cam[j]) + (j === 1 ? 3 * Math.sin(t * 0.6) : 6 * Math.sin(t * 0.4 + j))), look: [0, 1, 2].map((j) => L(a.look[j], b.look[j])), fov: L(a.fov, b.fov) };
}
window.SHOT = (t) => {
  const s = cam(t);
  // build state: finished at the hook, rewound at line 1, rebuilt through the story
  let cres = 1, fronds = 1, villas = 1, rain = 0, crane = 0, waves = 1;
  if (t > S[1] - 0.3 && t < S[5]) { cres = k(t, S[1] + 0.6, S[1] + D[1] * 0.9); fronds = k(t, S[3] + 0.5, S[3] + D[3] * 0.9); villas = 0; rain = k(t, S[3] + 0.2, S[3] + 1.0) * (1 - k(t, S[4] - 0.3, S[4] + 0.3)); crane = k(t, S[2] - 0.6, S[2]) * (1 - k(t, S[3] + 0.8, S[3] + 1.2)); waves = 0.5; }
  if (t >= S[5]) { villas = k(t, S[5] + 0.3, S[5] + 2.4); waves = 1 + k(t, S[5], S[5] + 1); }
  const shake = (t > S[4] && t < S[5]) ? 0.6 * Math.sin(t * 40) * (1 - k(t, S[5] - 0.5, S[5])) : 0;
  s.cam[1] += shake;
  return Object.assign(s, { tod: 1.12, sunAz: -2.25, exposure: 1.3, sx: PX, sz: PZ - 600, palm: { cres, fronds, villas, rain, crane, waves: Math.min(1, waves) },
    pts: { crest: [PX + 400, 12, CRZ - 1785], rock: [BX, 18, BZ], frond: [PX + 420, 6, PZ - 460], trunk: [PX, 6, PZ - 300], ship: [PX - 900, 30, PZ - 700] } });
};
})();
