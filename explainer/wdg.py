"""World Decoded GLOBE look (owner picked 19 Dec 2026, "B: 3D globe"). Must look nothing like money.animated:
deep space black, a lit 3D Earth (orthographic projection, terminator shade, atmosphere rim), the story country lifts off the
globe in ORANGE with a shadow, ice white text, Archivo Black headlines, orange key words. No gold, no navy rooms, no Anton.
Camera = (lon, lat, R): spin by moving lon/lat, zoom by growing R (R 500 whole Earth, R 1500 one big country, R 4000 a region)."""
import math, random
from mk import *

SPACE = hexc("#03050A"); OC_HI, OC_LO = hexc("#1D4F82"), hexc("#06152A")
LANDG, LANDG_E = hexc("#3D5A4C"), hexc("#6E8C7E")
ORANGE, ICE, SKY, STEEL = hexc("#FF6B3D"), hexc("#E8F1FF"), hexc("#8EC5FF"), hexc("#7F8EA3")
GH = "Archivo Black"

_rnd = random.Random(11)
STARS = [(_rnd.uniform(0, W), _rnd.uniform(0, H), _rnd.uniform(0.6, 1.9), _rnd.uniform(0.2, 0.85)) for _ in range(260)]


def _world():
    from wdx import world
    return world()


class Globe:
    def __init__(self, lon, lat, R, cx=540, cy=860):
        self.l0, self.p0 = math.radians(lon), math.radians(lat); self.R, self.cx, self.cy = R, cx, cy
        self.sp, self.cp = math.sin(self.p0), math.cos(self.p0)

    def p(self, lon, lat):
        lo, la = math.radians(lon), math.radians(lat)
        cl = math.cos(la); d = lo - self.l0
        z = self.sp * math.sin(la) + self.cp * cl * math.cos(d)
        x = self.R * cl * math.sin(d); y = self.R * (self.cp * math.sin(la) - self.sp * cl * math.cos(d))
        return self.cx + x, self.cy - y, z


def cam(a, b, u):
    u = ease(u)
    return Globe(lerp(a[0], b[0], u), lerp(a[1], b[1], u), math.exp(lerp(math.log(a[2]), math.log(b[2]), u)), lerp(a[3] if len(a) > 3 else 540, b[3] if len(b) > 3 else 540, u), lerp(a[4] if len(a) > 4 else 860, b[4] if len(b) > 4 else 860, u))


def space(c, g):
    c.set_source_rgb(*SPACE); c.paint()
    for i, (x, y, r, a) in enumerate(STARS):
        tw = 0.75 + 0.25 * math.sin(g * 1.7 + i)
        c.arc(x, y, r, 0, 6.2832); c.set_source_rgba(1, 1, 1, a * tw); c.fill()


def _ring(c, G, ring, dx=0, dy=0):
    pts = [G.p(lo, la) for lo, la in ring]
    if len(pts) < 3 or max(p[2] for p in pts) < 0.02: return False
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    if max(xs) < -50 or min(xs) > W + 50 or max(ys) < -50 or min(ys) > H + 50: return False
    first = True
    for x, y, z in pts:
        if z < 0:   # clamp points behind the limb onto the edge
            k = G.R / max(1e-6, math.hypot(x - G.cx, y - G.cy)); x, y = G.cx + (x - G.cx) * k, G.cy + (y - G.cy) * k
        (c.move_to if first else c.line_to)(x + dx, y + dy); first = False
    c.close_path(); return True


def earth(c, G, g, hot=None, hot_a=1.0, dim=1.0, lift=12):
    """hot = {code: colour}. Draws atmosphere, ocean sphere, land, lifted hot countries, terminator, rim."""
    hot = hot or {}
    cx, cy, R = G.cx, G.cy, G.R
    glow(c, cx, cy, R * 1.22, hexc("#3E7BD6"), 0.32 * dim)
    gr = cairo.RadialGradient(cx - R * 0.35, cy - R * 0.4, R * 0.1, cx, cy, R)
    gr.add_color_stop_rgba(0, *OC_HI, dim); gr.add_color_stop_rgba(1, *OC_LO, dim)
    c.arc(cx, cy, R, 0, 6.2832); c.set_source(gr); c.fill()
    c.save(); c.arc(cx, cy, R, 0, 6.2832); c.clip()
    # graticule
    c.set_source_rgba(*SKY, 0.07 * dim); c.set_line_width(1.2)
    for lo in range(-180, 180, 15):
        first = True
        for la in range(-80, 81, 5):
            x, y, z = G.p(lo, la)
            if z < 0: first = True; continue
            (c.move_to if first else c.line_to)(x, y); first = False
        c.stroke()
    W_ = _world()
    for code, v in W_.items():
        if code in hot: continue
        drew = False
        for poly in v["polys"]:
            drew |= _ring(c, G, poly[0])
        if drew:
            c.set_source_rgba(*LANDG, dim); c.fill_preserve(); c.set_source_rgba(*LANDG_E, 0.45 * dim); c.set_line_width(1); c.stroke()
    for code, col in hot.items():
        for k in range(int(lift), 0, -3):
            for poly in W_[code]["polys"]: _ring(c, G, poly[0], 0, k * 0.8)
            c.set_source_rgba(*lerp3(col, SPACE, 0.55), hot_a); c.fill()
        drew = False
        for poly in W_[code]["polys"]: drew |= _ring(c, G, poly[0])
        if drew:
            c.set_source_rgba(*col, hot_a); c.fill_preserve(); c.set_source_rgba(*ICE, 0.85 * hot_a); c.set_line_width(2.5); c.stroke()
    # terminator + specular
    sh = cairo.LinearGradient(cx - R, cy - R, cx + R, cy + R)
    sh.add_color_stop_rgba(0, 1, 1, 1, 0.10); sh.add_color_stop_rgba(0.55, 0, 0, 0, 0); sh.add_color_stop_rgba(1, 0, 0, 0, 0.6)
    c.set_source(sh); c.paint()
    c.restore()
    c.arc(cx, cy, R + 3, 0, 6.2832); c.set_source_rgba(*SKY, 0.7 * dim); c.set_line_width(5); c.stroke()


def orbit(c, G, g, a=0.25):
    c.save(); c.translate(G.cx, G.cy); c.rotate(-0.12); c.scale(1, 0.3); c.new_sub_path(); c.arc(0, 0, G.R * 1.3, 0, 6.2832); c.restore()
    c.set_source_rgba(*ICE, a); c.set_line_width(2); c.stroke()


def pin(c, G, lon, lat, label, g, a=1.0, side=1, col=ORANGE, dy=-160):
    x, y, z = G.p(lon, lat)
    if z < 0 or a <= 0: return
    glow(c, x, y, 60, col, 0.8 * a)
    for k in range(2):
        u = (g * 0.8 + k / 2) % 1; c.new_sub_path(); c.arc(x, y, 10 + 50 * u, 0, 6.2832); c.set_source_rgba(*col, (1 - u) * 0.7 * a); c.set_line_width(3); c.stroke()
    c.arc(x, y, 8, 0, 6.2832); c.set_source_rgba(*ICE, a); c.fill()
    if label:
        font(c, BODY, 26, True); tw = c.text_extents(label)[4]
        x2, y2 = x + side * 140, y + dy; x3 = x2 + side * (tw + 30)
        c.set_source_rgba(*ICE, 0.9 * a); c.set_line_width(2); c.move_to(x, y); c.line_to(x2, y2); c.line_to(x3, y2); c.stroke()
        c.move_to(min(x2, x3) + 15, y2 - 14); c.set_source_rgba(*ICE, a); c.show_text(label)


def great_arc(c, G, a_ll, b_ll, prog, a=1.0, col=ORANGE, n=60):
    lo1, la1 = map(math.radians, a_ll); lo2, la2 = map(math.radians, b_ll)
    p1 = (math.cos(la1) * math.cos(lo1), math.cos(la1) * math.sin(lo1), math.sin(la1)); p2 = (math.cos(la2) * math.cos(lo2), math.cos(la2) * math.sin(lo2), math.sin(la2))
    dot = max(-1, min(1, sum(x * y for x, y in zip(p1, p2)))); om = math.acos(dot) or 1e-6
    m = max(1, int(n * clamp(prog))); pts = []
    for i in range(m + 1):
        t = i / n; s1 = math.sin((1 - t) * om) / math.sin(om); s2 = math.sin(t * om) / math.sin(om)
        v = [s1 * x + s2 * y for x, y in zip(p1, p2)]; h = 1 + 0.12 * math.sin(math.pi * t)
        lo, la = math.degrees(math.atan2(v[1], v[0])), math.degrees(math.asin(max(-1, min(1, v[2]))))
        x, y, z = G.p(lo, la); x = G.cx + (x - G.cx) * h; y = G.cy + (y - G.cy) * h; pts.append((x, y, z))
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for w_, al in ((14, 0.2), (5, 1.0)):
        c.set_source_rgba(*col, al * a); c.set_line_width(w_)
        for i, (x, y, z) in enumerate(pts): (c.move_to if i == 0 else c.line_to)(x, y)
        c.stroke()
    x, y, _ = pts[-1]; glow(c, x, y, 40, col, 0.8 * a)


def gheadline(c, l1, l2, col2, t, y=220, a_out=1.0):
    k1, k2 = eout(seg(t, 0.0, 0.45)), eout(seg(t, 0.12, 0.6))
    if l1: text(c, l1, W / 2, y + 24 * (1 - k1), 74, ICE, k1 * a_out, GH)
    if l2: text(c, l2, W / 2, y + 92 + 24 * (1 - k2), 80, col2, k2 * a_out, GH)


def glass(c, x, y, w, h, a=1.0, col=ORANGE):
    """frosted glass panel with an orange top edge"""
    rrect(c, x, y, w, h, 22); c.set_source_rgba(*hexc("#0E1A2B"), 0.78 * a); c.fill_preserve()
    c.set_source_rgba(*ICE, 0.18 * a); c.set_line_width(2); c.stroke()
    c.set_source_rgba(*col, a); rrect(c, x + 24, y, w - 48, 5, 2); c.fill()


def stat(c, cx, cy, big, sub, a=1.0, col=ORANGE, w=520, h=180, size=92):
    glass(c, cx - w / 2, cy - h / 2, w, h, a, col)
    text(c, big, cx, cy + 20, size, col, a, GH)
    if sub: text(c, sub, cx, cy + h / 2 - 26, 26, ICE, 0.85 * a, BODY, True, track=3)


def pill(c, s, cx, cy, a=1.0, col=ORANGE, fg=SPACE, size=56):
    font(c, GH, size); tw = c.text_extents(s)[4]
    glow(c, cx, cy, tw * 0.8, col, 0.18 * a)
    rrect(c, cx - tw / 2 - 50, cy - 62, tw + 100, 124, 62); c.set_source_rgba(*col, a); c.fill()
    text(c, s, cx, cy + 20, size, fg, a, GH)


def horizon(c, g, dim=1.0, lon=-95, lat=32):
    """huge planet edge across the bottom of the frame, for prop scenes"""
    G = Globe(lon, lat, 2600, 540, 1300 + 2600 - 260)
    earth(c, G, g, dim=dim)


CAP_STYLE = {"face": GH, "size": 52, "key": ORANGE, "upper": True}
