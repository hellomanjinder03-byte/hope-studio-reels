// The driverless Dubai Metro: an empty cab, the Al Rashidiya control centre, radio train control, the network.
(function () {
const S = TIMING.starts, D = TIMING.durs, k = (t, a, b) => E.ease(E.seg(t, a, b));
const SZR = -700, VZ = SZR + 52, TRX = 3060, OY = -40000;
const tx = (t) => (((t * 28 + TRX + 4000) % 9000) - 4500);
function cam(t) {
  const x = tx(t) + 103.5;   // front of the leading car
  if (t < S[1]) { const u = k(t, 0, S[1]); return { cam: [x + 38 - 10 * u, 19.5 - 1 * u, VZ - 15 + 3 * u], look: [x - 12, 16.5, VZ], fov: 46 }; }
  if (t < S[2]) { const u = k(t, S[1], S[2]); return { cam: [6 - 8 * u, OY + 7 + u, 26 - 4 * u], look: [0, OY + 9, -6], fov: 58 }; }
  if (t < S[3]) { const u = k(t, S[2], S[3]); return { cam: [x - 70 + 30 * u, 34, SZR - 50], look: [x - 40, 16, VZ], fov: 48 }; }
  if (t < S[4]) { const u = k(t, S[3], S[4]); return { cam: [-24 + 12 * u, OY + 16, 30], look: [0, OY + 4, 0], fov: 56 }; }
  if (t < S[5]) { const u = k(t, S[4], S[5]); return { cam: [-1600 + 900 * u, 1700, SZR + 2200], look: [400 * u, 0, SZR], fov: 46 }; }
  const u = k(t, S[5], TIMING.total); return { cam: [x - 150 - 30 * u, 24, SZR - 40], look: [x - 60, 15, VZ], fov: 48 };
}
window.SHOT = (t) => {
  const s = cam(t), occ = (t >= S[1] && t < S[2]) || (t >= S[3] && t < S[4]);
  return Object.assign(s, { tod: 1.3, sunAz: -2.25, exposure: 1.12, trainX: TRX, occ: occ ? 1 : 0, sun: occ ? 0.4 : undefined, sx: occ ? 0 : s.look[0], sy: occ ? OY : 0, sz: occ ? 0 : s.look[2],
    fogNear: occ ? 1e5 : (t >= S[4] && t < S[5] ? 9000 : 4000), fogFar: occ ? 2e5 : 40000,
    pts: { cab: [tx(t) + 103.5, 17, VZ], wall: [0, OY + 12, -20], desk: [-12, OY + 2, 0] } });
};
})();
