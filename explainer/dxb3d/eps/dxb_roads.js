// Sheikh Zayed Road and the Salik gate: no booths, a tag read from above, 12 lanes under one gate.
(function () {
const S = TIMING.starts, SZR = -700, GX = -600;
const K = [
  [0.0, [-150, 190, SZR + 30], [-900, 0, SZR], 50], [S[1] - 0.3, [-330, 110, SZR + 20], [-900, 0, SZR], 50],
  [S[1] + 1.4, [-540, 13, SZR - 16], [-600, 4, SZR - 16], 54], [S[2] - 0.4, [-556, 13, SZR - 16], [-600, 4, SZR - 16], 54],
  [S[2] + 1.2, [-470, 26, SZR], [-600, 8, SZR], 56], [S[3] - 0.4, [-480, 30, SZR - 6], [-600, 8, SZR], 56],
  [S[3] + 1.0, [-540, 9, SZR + 12], [-610, 6, SZR + 6], 48], [S[4] - 0.4, [-548, 9, SZR + 10], [-612, 6, SZR + 6], 48],
  [S[4] + 0.8, [-560, 260, SZR + 20], [-900, 0, SZR], 48], [S[4] + 2.0, [-700, 520, SZR + 30], [-1500, 0, SZR], 46], [S[5] - 0.4, [-640, 600, SZR + 30], [-1500, 0, SZR], 46],
  [S[5] + 1.6, [-470, 34, SZR + 4], [-700, 6, SZR], 48], [TIMING.total, [-440, 40, SZR + 4], [-700, 6, SZR], 48]];
window.SHOT = (t) => Object.assign(E.path(K, 0.6)(t), { tod: 1.15, sunAz: -2.2, exposure: 1.1, salik: t > S[1] ? 1 : 0, dense: [-600, 1600],
  pts: { gate: [GX, 9.6, SZR - 14], tag: [GX, 4, SZR + 2], wide: [GX, 14, SZR - 30] } });
})();
