// Air taxi: a Joby eVTOL lifts off at the DXB vertiport, tilts its rotors, cruises over Sheikh Zayed Road, lands at Dubai Marina.
(function () {
const S = TIMING.starts, k = (t, a, b) => E.ease(E.seg(t, a, b)), SZR = -700;
const U0 = S[1] + 2.2, U1 = S[4] - 0.6;
function st(t) {
  const u = k(t, U0, U1), lift = k(t, 0.6, U0);
  const tilt = k(t, U0 - 0.4, S[2] + 1.0) * (1 - k(t, U1 - 2.2, U1 - 0.6));
  return { u, lift, tilt };
}
function cam(t, P, s) {
  const p = s.u <= 0 ? [P.dxb[0], 26 + 70 * s.lift, P.dxb[1]] : AIRP(s.u);
  if (t >= S[4] && t < S[5]) { const v = k(t, S[4], S[5]); return { c: [-560 - 120 * v, 380, SZR - 60], l: [-640 - 120 * v, 0, SZR], fov: 42, p }; }
  if (t < U0) { const a = 0.6 + t * 0.12; return { c: [p[0] + 34 * Math.cos(a), p[1] + 6 - 4 * s.lift, p[2] + 34 * Math.sin(a)], l: [p[0], p[1] + 1, p[2]], fov: 40, p }; }
  if (t >= S[5]) { const v = k(t, S[5], TIMING.total); return { c: [P.mar[0] + 45 + 50 * v, 52 + 40 * v, P.mar[1] - 55 - 40 * v], l: [P.mar[0], 28, P.mar[1]], fov: 44, p: [P.mar[0], 26, P.mar[1]] }; }
  if (t > U1 - 4) { const v = k(t, U1 - 4, S[4]); const w = k(t, U1 - 4, U1 - 0.3); return { c: [P.mar[0] - 75 + 20 * v, 62 - 14 * v, P.mar[1] + 85 - 25 * v], l: [P.mar[0] + 160 * (1 - w), 26 + 80 * (1 - w), P.mar[1] - 50 * (1 - w)], fov: 50, p }; }
  const q = AIRP(Math.min(1, s.u + 0.004)), dx = q[0] - p[0], dz = q[2] - p[2], L = Math.hypot(dx, dz) || 1, bx = -dx / L, bz = -dz / L;
  const side = 0.5 + 0.5 * Math.sin(t * 0.3);
  const b = 0, d = 1;
  return { c: [p[0] + (bx * 30 - bz * (14 + 10 * side)) * d, p[1] + 7 + 80 * b, p[2] + (bz * 30 + bx * (14 + 10 * side)) * d], l: [p[0] - bx * 8 * d, p[1] - 4 * b, p[2] - bz * 8 * d], fov: 46, p };
}
window.SHOT = (t) => {
  const P = window.AIRV || { dxb: [7200, 1700], mar: [-9150, -1120] }, s = st(t), c = window.AIRP ? cam(t, P, s) : { c: [0, 100, 0], l: [0, 0, 0], fov: 40, p: [0, 0, 0] };
  const air0 = (t >= S[5]) ? { u: 0.9995, tilt: 0, yaw: 0.6 } : (s.u <= 0 ? { u: 0, y: 26 + 70 * s.lift, tilt: 0 } : { u: s.u, tilt: s.tilt });
  const air = Object.assign(air0, { scale: 1.5 });
  return { cam: c.c, look: c.l, fov: c.fov, tod: 1.1, sunAz: -2.2, exposure: 1.1, air, dense: (t >= S[4] && t < S[5]) ? [-700, 1800] : null,
    fogNear: 4000, fogFar: 50000, pts: { air: c.p, dxb: [P.dxb[0], 24, P.dxb[1]], mar: [P.mar[0], 24, P.mar[1]] } };
};
})();
