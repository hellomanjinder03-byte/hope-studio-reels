const MX = (lo, la) => [(lo - 54.3) * 600 * Math.cos(24.5 * Math.PI / 180), -20000, -(la - 24.3) * 600];
window.SHOT = (t) => {
  const c = MX(54.4, 24.4);
  const shots = [
    { tod: 0.55, cam: [-900, 140, -1700], look: [0, 380, 0], fov: 42 },
    { tod: 0.3, cam: [420, 560, -800], look: [0, 470, 0], fov: 40 },
    { tod: 1.7, cam: [-1800, 1100, -3000], look: [0, 250, 300], fov: 45 },
    { tod: 0.4, map: 1, cam: [c[0], c[1] + 5200, c[2] + 2600], look: [c[0], c[1], c[2] - 150], fov: 36, sx: c[0], sz: c[2], pins: { abu: 1, dubai: 1 }, lift: { dubai: 1 }, glow: { dubai: 1 }, dim: 0.6, fogNear: 1e5, fogFar: 2e5 },
  ];
  return shots[Math.min(3, Math.floor(t))];
};
