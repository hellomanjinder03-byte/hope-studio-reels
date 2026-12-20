window.SHOT = (t) => {
  const PX = -7300, PZ = -4700;
  const shots = [
    { tod: 1.25, sunAz: -2.25, cam: [PX + 600, 4200, PZ + 3600], look: [PX, 0, PZ - 300], fov: 42, sx: PX, sz: PZ },
    { tod: 1.25, sunAz: -2.25, cam: [PX + 300, 90, PZ - 1700], look: [PX - 200, 0, PZ - 2200], fov: 45, sx: PX, sz: PZ - 2000, palm: { crane: 1 } },
    { tod: 1.25, sunAz: -2.25, cam: [PX + 900, 600, PZ + 200], look: [PX, 50, PZ - 700], fov: 45, sx: PX, sz: PZ, palm: { rain: 1, villas: 0 } },
  ];
  return shots[Math.min(2, Math.floor(t))];
};
