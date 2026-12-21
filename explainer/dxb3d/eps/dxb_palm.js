// Palm Jumeirah: why it doesn't wash away. Real layout (trunk, 16 fanned fronds, crescent with end openings).
// The island is rewound and rebuilt: crescent of rock, crane, rainbowing, compaction, villas.
(function () {
const S = TIMING.starts, D = TIMING.durs, k = (t, a, b) => E.ease(E.seg(t, a, b));
let K = null, P = null;
function keys() {
  P = window.PALM; const PX = P.PX, CZ = P.CZ, [BX, BZ] = P.barge, [cx, cz] = P.pp(0.35, (P.R0 + P.R1) / 2);
  const fphi = 63.5 * Math.PI / 180, [ftx, ftz] = P.pp(fphi, P.RH), frz = CZ - P.RH * 0.55 * Math.cos(fphi), FX = (PX + 150 + ftx) / 2, FZ = (frz + ftz) / 2;
  P.F = [FX, FZ]; P.C = [cx, cz];
  const C = (t, cam, look, fov = 42) => [t, { cam, look, fov }];
  K = [
    C(0, [PX + 900, 9200, CZ + 5000], [PX, 0, CZ - 700]),
    C(S[1] - 0.2, [PX + 300, 8200, CZ + 4400], [PX, 0, CZ - 800]),
    C(S[1] + 2.2, [PX + 2900, 800, CZ - 1300], [PX + 1000, 0, CZ - 2300], 45),
    C(S[2] - 0.2, [PX + 2300, 620, CZ - 2200], [PX - 200, 0, CZ - 2400], 45),
    C(S[2] + 1.2, [BX + 170, 70, BZ + 160], [BX, 26, BZ - 10], 45),
    C(S[3] - 0.2, [BX + 130, 60, BZ + 130], [BX, 24, BZ - 20], 45),
    C(S[3] + 1.6, [PX - 1000, 950, CZ + 1150], [PX - 1950, 0, CZ + 50], 45),
    C(S[4] - 0.2, [PX - 800, 1050, CZ + 1050], [PX - 1750, 0, CZ - 50], 45),
    C(S[4] + 1.2, [FX + 160, 60, FZ + 260], [FX, 6, FZ], 48),
    C(S[5] - 0.2, [FX + 90, 70, FZ + 240], [FX - 60, 6, FZ], 48),
    C(S[5] + 2.6, [PX - 1500, 9000, CZ + 4900], [PX, 0, CZ - 700], 42),
    C(TIMING.total + 1, [PX - 1900, 9400, CZ + 5100], [PX, 0, CZ - 700], 42),
  ];
}
function cam(t) { if (!K) keys(); let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++;
  const [t0, a] = K[i], [t1, b] = K[i + 1], u = E.ease((t - t0) / (t1 - t0)), L = (x, y) => x + (y - x) * u;
  return { cam: [0, 1, 2].map((j) => L(a.cam[j], b.cam[j]) + (j === 1 ? 3 * Math.sin(t * 0.6) : 6 * Math.sin(t * 0.4 + j))), look: [0, 1, 2].map((j) => L(a.look[j], b.look[j])), fov: L(a.fov, b.fov) }; }
window.SHOT = (t) => {
  const s = cam(t), PX = P.PX, CZ = P.CZ;
  let cres = 1, fronds = 1, villas = 1, rain = 0, crane = 0, waves = 1;
  if (t > S[1] - 0.3 && t < S[5]) { cres = k(t, S[1] + 0.6, S[1] + D[1] * 0.9); fronds = k(t, S[3] + 0.5, S[3] + D[3] * 0.9); villas = 0; rain = k(t, S[3] + 0.2, S[3] + 1.0) * (1 - k(t, S[4] - 0.3, S[4] + 0.3)); crane = k(t, S[2] - 0.6, S[2]) * (1 - k(t, S[3] + 0.8, S[3] + 1.2)); waves = 0.5; }
  if (t >= S[5]) { villas = k(t, S[5] + 0.3, S[5] + 2.4); waves = 1; }
  if (t > S[4] && t < S[5]) s.cam[1] += 0.6 * Math.sin(t * 40) * (1 - k(t, S[5] - 0.5, S[5]));
  return Object.assign(s, { tod: 1.12, sunAz: -2.25, exposure: 1.3, sx: PX, sz: CZ - 600, palm: { cres, fronds, villas, rain, crane, waves },
    pts: { crest: [P.C[0], 12, P.C[1]], rock: [P.barge[0], 18, P.barge[1]], frond: [P.F[0], 6, P.F[1]], ship: [P.ships[0][0], 30, P.ships[0][1]] } });
};
})();
