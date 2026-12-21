window.SHOT = (t) => {
  const SZR = -700, i = Math.min(8, Math.floor(t));
  const base = { tod: 1.3, sunAz: -2.25, exposure: 1.1 };
  const shots = [
    { cam: [700, 70, 760], look: [260, 60, 330], fov: 50, fnt: { mode: 1 } },
    { cam: [520, 120, 560], look: [260, 40, 330], fov: 46, fnt: { mode: 2, col: 0xffd38a } },
    { cam: [90, 470, -120], look: [0, 430, 0], fov: 40, win: { on: 1, prog: 0.3, climb: 0.5 } },
    { cam: [12, 2.5, -40000 + 24], look: [0, 9, -40000 - 10], fov: 60, occ: 1, sun: 0.3 },
    { cam: [-640, 22, SZR + 60], look: [-600, 6, SZR], fov: 50, salik: 1 },
    { cam: [156, 1.6, 206], look: [150, 0.7, 200], fov: 42, car: { p: [150, 0.3, 200], ry: 0.6, plate: ['P', '7'] } },
    { cam: [158, 2.2, 192], look: [150, 0.9, 200], fov: 42, police: { p: [150, 0.3, 200], ry: -0.4 } },
    { cam: [7290, 60, 1830], look: [7200, 30, 1700], fov: 48, air: { u: 0.0, y: 40, tilt: 0 } },
    { cam: [22000 - 3000, 1800, 16000 + 2400], look: [22000, 1500, 16000], fov: 50, rain: { fly: 0.4, flares: 1, rain: 1, radar: 1 }, tod: 0.95, fogNear: 1e5, fogFar: 2e5 },
  ];
  return Object.assign({}, base, shots[i]);
};
