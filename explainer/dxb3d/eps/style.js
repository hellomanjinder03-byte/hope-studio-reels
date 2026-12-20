window.SHOT = (t) => {
  const MY = -20000, mf = Math.cos(24.5 * Math.PI / 180), MX = (lo, la) => [(lo - 54.3) * 600 * mf, -(la - 24.3) * 600];
  const c = MX(54.0, 23.95);
  const shots = [
    { tod: 1.3, sunAz: -2.0, cam: [700, 160, 1500], look: [0, 380, 0], fov: 42 },
    { tod: 1.25, sunAz: -2.0, cam: [420, 60, 900], look: [150, 60, 200], fov: 50 },
    { tod: 1.3, sunAz: -2.0, cam: [-600, 900, 2600], look: [-1500, 100, -1600], fov: 50 },
    { tod: 1.1, sunAz: -2.2, cam: [-4300, 260, -400], look: [-5600, 150, -2200], fov: 45 },
    { tod: 0.4, sunAz: 1.0, map: 1, cam: [c[0], MY + 7900, c[1] + 5200], look: [c[0], MY, c[1]], fov: 36, sx: c[0], sy: MY, sz: c[1], lift: { dubai: 1 }, glow: { dubai: 1 }, dim: 0.3, fogNear: 1e6, fogFar: 2e6 },
  ];
  return shots[Math.min(4, Math.floor(t))];
};
