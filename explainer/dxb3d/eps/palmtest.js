window.SHOT = (t) => {
  const P = window.PALM, PX = P.PX, CZ = P.CZ;
  const shots = [
    { tod: 1.12, sunAz: -2.25, exposure: 1.3, cam: [PX + 700, 7600, CZ + 4400], look: [PX, 0, CZ - 300], fov: 42, sx: PX, sz: CZ },
    { tod: 1.12, sunAz: -2.25, exposure: 1.3, cam: [PX + 2600, 700, CZ - 1500], look: [PX + 900, 0, CZ - 2300], fov: 45, sx: PX + 900, sz: CZ - 2000 },
    { tod: 1.12, sunAz: -2.25, exposure: 1.3, cam: [PX + 900, 140, CZ - 300], look: [PX + 400, 5, CZ - 900], fov: 48, sx: PX, sz: CZ - 600 },
  ];
  return shots[Math.min(2, Math.floor(t))];
};
