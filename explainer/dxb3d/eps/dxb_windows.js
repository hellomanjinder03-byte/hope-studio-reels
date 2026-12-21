// Who cleans the Burj Khalifa's windows: cradles on rails, 12 machines, rope climbers at the top, three months a cycle.
(function () {
const S = TIMING.starts, D = TIMING.durs, k = (t, a, b) => E.ease(E.seg(t, a, b));
const P = E.path([
  [0, [560, 230, 700], [0, 400, 0], 42], [S[1] - 0.3, [420, 300, 560], [0, 450, 0], 42],
  [S[1] + 1.6, [-110, 480, 60], [-34, 464, 0], 46], [S[2] - 0.3, [-122, 472, 80], [-34, 460, 0], 46],
  [S[2] + 1.6, [-520, 470, 470], [0, 420, 0], 42], [S[3] - 0.3, [-480, 480, 520], [0, 430, 0], 42],
  [S[3] + 1.4, [40, 712, 40], [5, 695, 5], 46], [S[4] - 0.3, [46, 706, 48], [5, 690, 5], 46],
  [S[4] + 1.4, [760, 300, 980], [0, 380, 0], 42], [S[5] - 0.3, [720, 300, 940], [0, 390, 0], 42],
  [TIMING.total + 1, [600, 240, 820], [0, 410, 0], 42]], 1.2);
window.SHOT = (t) => {
  const s = P(t);
  const prog = t < S[4] ? 0.05 + 0.1 * k(t, S[1], S[4]) : t < S[5] ? 0.15 + 0.85 * k(t, S[4] + 0.3, S[5] - 0.2) : 0.1 * k(t, S[5] + 0.5, S[5] + 2);
  const sweep = t > S[4] && t < S[5] ? 600 - 560 * k(t, S[4] + 0.3, S[5] - 0.2) : -1;
  return Object.assign(s, { tod: 1.3, sunAz: -2.25, exposure: 1.1, win: { on: k(t, S[1] - 0.5, S[1] + 0.6), prog, climb: (t * 0.05) % 1 }, fountain: 0.6,
    bands: sweep > 0 ? [{ y0: sweep, y1: sweep + 600, col: '#ffffff', a: 0.35 }] : [],
    ys: { cradle: 586, climb: 690, mid: 420 }, pts: { cradle: [-52, 586, 0], climb: [9, 690, 6] } });
};
})();
