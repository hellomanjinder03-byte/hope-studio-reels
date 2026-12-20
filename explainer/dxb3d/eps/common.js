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
