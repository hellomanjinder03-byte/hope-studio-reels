"""World Decoded 2.0 look (owner 18 Dec 2026: old reels look cheap, boring, all similar).
"Situation room" style, different from money.animated: near black blue, lit country slabs with an edge glow and a drop shadow
(pseudo 3D), graticule grid, city lights, glowing beacons with pulse rings, animated arcs, HUD corner brackets, mono tags.
Episodes live in mk_eps/ and render with mk.py (vignette, grain, captions, voice, sidechained music)."""
import math, json, os
from mk import *

OCEAN, OCEAN2 = hexc("#060A13"), hexc("#0B1424")
LAND, LAND_E = hexc("#182235"), hexc("#3E5A86")
TEAL, ALERT = hexc("#36C5B8"), RED
_W = None


def world():
    global _W
    if _W is None:
        _W = json.load(open(os.path.join(HERE, "data", "world.json")))
        for k, v in _W.items():
            xs = [p[0] for poly in v["polys"] for p in poly[0]]; ys = [p[1] for poly in v["polys"] for p in poly[0]]
            v["bbox"] = (min(xs), min(ys), max(xs), max(ys))
    return _W


def merc(lat): return math.degrees(math.log(math.tan(math.pi / 4 + math.radians(max(-80, min(80, lat))) / 2)))


class View:
    """camera: centre lon/lat + width in degrees of longitude across the screen"""
    def __init__(self, lon, lat, span, cx=540, cy=820, w=W):
        self.lon, self.my, self.k, self.cx, self.cy = lon, merc(lat), w / span, cx, cy
        self.span = span

    def p(self, lon, lat): return self.cx + (lon - self.lon) * self.k, self.cy - (merc(lat) - self.my) * self.k

    def visible(self, bb):
        x0, y0 = self.p(bb[0], bb[3]); x1, y1 = self.p(bb[2], bb[1])
        return not (x1 < -50 or x0 > W + 50 or y1 < -50 or y0 > H + 50)


def lerp_view(a, b, u):
    u = ease(u)
    return View(lerp(a[0], b[0], u), lerp(a[1], b[1], u), math.exp(lerp(math.log(a[2]), math.log(b[2]), u)))


def _path(c, V, code, dx=0, dy=0):
    for poly in world()[code]["polys"]:
        ring = poly[0]
        if len(ring) < 3: continue
        for i, (lo, la) in enumerate(ring):
            x, y = V.p(lo, la); (c.move_to if i == 0 else c.line_to)(x + dx, y + dy)
        c.close_path()


def basemap(c, V, g, dim=1.0):
    vgrad(c, 0, 0, W, H, OCEAN2, OCEAN)
    # graticule
    c.set_source_rgba(*LAND_E, 0.10 * dim); c.set_line_width(1.2)
    step = 10 if V.span > 60 else 5 if V.span > 25 else 2
    lo = math.floor((V.lon - V.span) / step) * step
    while lo < V.lon + V.span:
        x, _ = V.p(lo, 0); c.move_to(x, 0); c.line_to(x, H); c.stroke(); lo += step
    for la in range(-80, 81, step):
        _, y = V.p(0, la)
        if -10 < y < H + 10: c.move_to(0, y); c.line_to(W, y); c.stroke()
    codes = [k for k, v in world().items() if V.visible(v["bbox"])]
    for code in codes:     # drop shadow (gives the slabs thickness)
        _path(c, V, code, 0, 6); c.set_source_rgba(0, 0, 0, 0.55 * dim); c.fill()
    for code in codes:
        _path(c, V, code); c.set_source_rgba(*LAND, dim); c.fill_preserve()
        c.set_source_rgba(*LAND_E, 0.55 * dim); c.set_line_width(1.4); c.stroke()


def highlight(c, V, code, col, a=1.0, lift=10, pulse=0.0):
    """raise one country: glow, extruded side, lit top, bright edge"""
    if a <= 0: return
    bb = world()[code]["bbox"]; x0, y0 = V.p(bb[0], bb[3]); x1, y1 = V.p(bb[2], bb[1])
    glow(c, (x0 + x1) / 2, (y0 + y1) / 2, max(x1 - x0, y1 - y0) * 0.55, col, (0.09 + 0.04 * pulse) * a)
    for k in range(int(lift), 0, -2):
        _path(c, V, code, 0, k - lift + 6); c.set_source_rgba(*lerp3(col, BASE, 0.6), a); c.fill()
    _path(c, V, code, 0, -lift + 6)
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgba(0, *lerp3(col, PAPER, 0.08), a); g.add_color_stop_rgba(1, *lerp3(col, BASE, 0.45), a)
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(*lerp3(col, PAPER, 0.5), a); c.set_line_width(2.5); c.stroke()


def city_lights(c, V, pts, g, a=1.0):
    for i, (lo, la) in enumerate(pts):
        x, y = V.p(lo, la); f = 0.7 + 0.3 * math.sin(g * 2 + i)
        glow(c, x, y, 26, GOLD, 0.5 * a * f); c.arc(x, y, 3.5, 0, 2 * math.pi); c.set_source_rgba(*PAPER, a); c.fill()


def beacon(c, x, y, col, g, a=1.0, r=16):
    for k in range(3):
        u = (g * 0.8 + k / 3) % 1
        c.arc(x, y, r + u * 70, 0, 2 * math.pi); c.set_source_rgba(*col, (1 - u) * 0.6 * a); c.set_line_width(3); c.stroke()
    glow(c, x, y, r * 3, col, 0.6 * a); c.arc(x, y, r * 0.6, 0, 2 * math.pi); c.set_source_rgba(*PAPER, a); c.fill()


def arc_line(c, p0, p1, col, prog, g, a=1.0, h=0.35):
    (x0, y0), (x1, y1) = p0, p1
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 - math.hypot(x1 - x0, y1 - y0) * h
    n = 50; m = max(1, int(n * clamp(prog)))
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for w_, al in ((14, 0.18), (5, 1.0)):
        c.set_source_rgba(*col, al * a); c.set_line_width(w_)
        for i in range(m + 1):
            t = i / n; x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * mx + t * t * x1; y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * my + t * t * y1
            (c.move_to if i == 0 else c.line_to)(x, y)
        c.stroke()
    t = m / n; x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * mx + t * t * x1; y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * my + t * t * y1
    glow(c, x, y, 40, col, 0.7 * a)


def hud(c, a=1.0, col=TEAL):
    """corner brackets + thin scan line: the situation room frame"""
    c.set_source_rgba(*col, 0.55 * a); c.set_line_width(4)
    for x, y, sx, sy in ((60, 200, 1, 1), (1020, 200, -1, 1), (60, 1240, 1, -1), (1020, 1240, -1, -1)):
        c.move_to(x, y + sy * 60); c.line_to(x, y); c.line_to(x + sx * 60, y); c.stroke()


def mtag(c, s, x, y, col=TEAL, a=1.0, size=24):
    font(c, BODY, size, True); tw = sum(c.text_extents(ch)[4] + 3 for ch in s)
    rrect(c, x - tw / 2 - 18, y - size - 12, tw + 36, size + 26, 6); c.set_source_rgba(*OCEAN, 0.9 * a); c.fill_preserve()
    c.set_source_rgba(*col, 0.85 * a); c.set_line_width(2); c.stroke()
    c.arc(x - tw / 2 - 6, y - size / 2 + 1, 4, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
    text(c, s, x + 4, y, size, col, a, BODY, True, track=3)
