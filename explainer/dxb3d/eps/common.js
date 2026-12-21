// shared helpers for episode shot files
window.E = {
  ease: (u) => u < 0 ? 0 : u > 1 ? 1 : u * u * (3 - 2 * u),
  seg: (t, a, b) => Math.max(0, Math.min(1, (t - a) / (b - a))),
  lerp: (a, b, u) => a + (b - a) * u,
  // keys: [[t, {ang, dist, h, ly, fov}], ...] orbit camera around a centre, smoothly eased between keys
  orbit(t, keys, cx = 0, cz = 0) {
    let i = 0; while (i < keys.length - 2 && t > keys[i + 1][0]) i++;
    const [t0, a] = keys[i], [t1, b] = keys[i + 1]; const u = E.ease((t - t0) / (t1 - t0));
    const L = (k) => E.lerp(a[k], b[k] ?? a[k], u);
    const ang = L('ang'), dist = Math.exp(E.lerp(Math.log(a.dist), Math.log(b.dist), u)), h = L('h'), ly = L('ly'), fov = L('fov');
    const drift = 0.004 * Math.sin(t * 0.7);
    return { cam: [cx + Math.cos(ang + drift) * dist, h, cz + Math.sin(ang + drift) * dist], look: [cx, ly, cz], fov };
  },
};
// keys: [[t, [cam xyz], [look xyz], fov], ...] eased between keys, with a gentle drift
E.path = (K, drift = 2) => (t) => { let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++;
  const a = K[i], b = K[i + 1], u = E.ease((t - a[0]) / (b[0] - a[0])), L = (x, y) => x + (y - x) * u;
  return { cam: [0, 1, 2].map((j) => L(a[1][j], b[1][j]) + drift * Math.sin(t * 0.5 + j * 1.7)), look: [0, 1, 2].map((j) => L(a[2][j], b[2][j])), fov: L(a[3] ?? 44, b[3] ?? 44) }; };
E.fw = (x, z) => [260 + x * Math.cos(-0.35) - z * Math.sin(-0.35), 330 + x * Math.sin(-0.35) + z * Math.cos(-0.35)];
