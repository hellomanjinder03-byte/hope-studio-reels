"""DXB Explained: what's inside the Burj Khalifa (remake of @koshliakn DetEif2NRYp, 78K shares / 14.5M views).
Facts: Burj Khalifa fact sheet (Armani Hotel concourse to L8 and 38 to 39, Armani Residences L9 to 16, residences
L19 to 108 about 900 homes, Corporate Suites 112 to 121 and 125 to 154, At.mosphere L122, At the Top L124 to 125,
SKY L148 at 555 m, The Lounge L152 to 154 at 585 m, 163 floors, 828 m)."""
import math, random
from mk import *
from dxb import *

LINES = ["What's inside all 163 floors of the Burj Khalifa?",
         "Up to level 8, the Armani Hotel. Levels 9 to 16, the Armani Residences.",
         "Then around 900 homes, up to level 108.",
         "Above them, offices. Level 122, a restaurant. Levels 124 and 125, At the Top.",
         "Level 148, a deck at 555 metres. Levels 152 to 154, the world's highest lounge, at 585 metres.",
         "Then machines, and the spire, to 828 metres. Save this, and send it to someone visiting Dubai."]

M_PER_FLOOR = 3.8
def fm(f): return f * M_PER_FLOOR          # floor -> metres (top lounge 154 -> 585 m)
TOP_HAB, TIP = 621, 828


def half_w(m):
    """half width of the tower in metres-ish units at height m"""
    if m < TOP_HAB:
        tier = int(m / 62)                       # visible setbacks like the real tower
        base = 58 * (1 - (tier * 62) / 690) ** 1.1
        inner = (m - tier * 62) / 62
        return max(4.5, base * (1 - 0.07 * inner))
    return max(0.6, 4.5 * (1 - (m - TOP_HAB) / (TIP - TOP_HAB)))


class Cam:
    def __init__(s, m, scale, cy=900, cx=540): s.m, s.k, s.cy, s.cx = m, scale, cy, cx
    def y(s, m): return s.cy - (m - s.m) * s.k
    def x(s, dx): return s.cx + dx * s.k


def cam_lerp(a, b, u):
    u = ease(u)
    return Cam(lerp(a[0], b[0], u), math.exp(lerp(math.log(a[1]), math.log(b[1]), u)), lerp(a[2], b[2], u) if len(a) > 2 else 900)


def tower_path(c, K):
    ms = [i * 4 for i in range(0, int(TIP / 4) + 1)]
    for i, m in enumerate(ms): (c.move_to if i == 0 else c.line_to)(K.x(-half_w(m)), K.y(m))
    for m in reversed(ms): c.line_to(K.x(half_w(m)), K.y(m))
    c.close_path()


def sky(c, K, g):
    # day sky that deepens with altitude
    top = clamp(K.m / 700)
    gr = cairo.LinearGradient(0, 0, 0, H)
    gr.add_color_stop_rgb(0, *lerp3(hexc("#CFE1E6"), hexc("#6D8FA8"), top)); gr.add_color_stop_rgb(1, *lerp3(IVORY, hexc("#BCD2DA"), top))
    c.set_source(gr); c.paint()
    # clouds at fixed altitudes, drifting
    rnd = random.Random(4)
    for i in range(14):
        cm = rnd.uniform(250, 780); y = K.y(cm)
        if y < -100 or y > H + 100: continue
        x = (rnd.uniform(-200, 1300) + g * rnd.uniform(10, 25)) % 1500 - 200
        for j in range(4):
            c.save(); c.translate(x + j * 40, y + (j % 2) * 10); c.scale(1.8, 0.6)
            c.arc(0, 0, 40 + 8 * j, 0, 6.2832); c.restore(); c.set_source_rgba(1, 1, 1, 0.42); c.fill()
    # ground and skyline near the base
    gy = K.y(0)
    if gy < H + 400:
        c.save(); c.translate(0, 0); skyline(c, gy, g, min(0.9, 0.35 + 0.3 * K.k / 1.2), 540, 0.0, 0.0, burj_h=1); c.restore()
        c.set_source_rgb(*SAND); c.rectangle(0, gy, W, H); c.fill()


def ruler(c, K, a=1.0):
    """altitude scale on the left edge"""
    c.set_source_rgba(*CHAMP_D, 0.8 * a); c.set_line_width(2)
    for m in range(0, 901, 25):
        y = K.y(m)
        if y < 230 or y > 1220: continue
        L = 26 if m % 100 == 0 else 12
        c.move_to(40, y); c.line_to(40 + L, y); c.stroke()
        if m % 100 == 0: small(c, f"{m} M", 76, y + 8, 18, CHAMP_D, a, "l", 2)


def tower(c, K, g, bands=(), glow_band=None):
    tower_path(c, K)
    gr = cairo.LinearGradient(K.x(-58), 0, K.x(58), 0)
    gr.add_color_stop_rgb(0, *hexc("#AFC7CC")); gr.add_color_stop_rgb(0.45, *hexc("#F2F6F5")); gr.add_color_stop_rgb(1, *hexc("#8FAAB0"))
    c.set_source(gr); c.fill_preserve(); c.set_source_rgba(*CHAMP_D, 0.9); c.set_line_width(2); c.stroke()
    c.save(); tower_path(c, K); c.clip()
    # floor lines
    for f in range(0, 164, 2):
        y = K.y(fm(f)); c.set_source_rgba(1, 1, 1, 0.35); c.rectangle(0, y, W, 1); c.fill()
    for (f0, f1, col, a) in bands:
        if a <= 0: continue
        y0, y1 = K.y(fm(f1)), K.y(fm(f0))
        pulse = 0.75 + 0.25 * math.sin(g * 4) if glow_band == (f0, f1) else 1.0
        c.set_source_rgba(*col, 0.78 * a * pulse); c.rectangle(0, y0, W, y1 - y0); c.fill()
    # glints drifting up the glass
    for i in range(6):
        u = ((g * 0.12 + i / 6) % 1); y = K.y(u * TOP_HAB)
        c.set_source_rgba(1, 1, 1, 0.5); c.rectangle(K.x(-14), y, K.k * 6, 2); c.fill()
    c.restore()


def tag(c, K, f0, f1, label, sub, a, side=1, x_off=210, col=TEAL):
    if a <= 0: return
    ym = K.y(fm((f0 + f1) / 2)); xe = K.x(side * half_w(fm((f0 + f1) / 2)))
    w = 370
    xc = max(70 + w / 2, min(880 - w / 2, 540 + side * x_off * (1.0 if K.k > 1 else 1.2))); h = 104; bx = xc - w / 2
    ym2 = max(280, min(1150, ym))
    c.set_source_rgba(*CHAMP_D, a); c.set_line_width(2); c.move_to(xe, ym); c.line_to(xc - side * w / 2, ym2); c.stroke()
    c.arc(xe, ym, 6, 0, 6.2832); c.fill()
    s = 0.92 + 0.08 * back(a)
    c.save(); c.translate(xc, ym2); c.scale(s, s); c.translate(-xc, -ym2)
    card(c, bx, ym2 - h / 2, w, h, a)
    c.set_source_rgba(*col, a); c.rectangle(bx, ym2 - h / 2 + 18, 6, h - 36); c.fill()
    serif(c, label, bx + 26, ym2 - 2, 36, INK, a, "l")
    small(c, sub, bx + 26, ym2 + 34, 18, GREY, a, "l", 3)
    c.restore()


def lift(c, K, m, a=1.0, label=True):
    y = K.y(m); x = K.x(0)
    glow(c, x, y, 40, CHAMP, 0.6 * a)
    c.arc(x, y, 8, 0, 6.2832); c.set_source_rgba(*CHAMP, a); c.fill()
    if label:
        lvl = min(163, max(0, int(m / M_PER_FLOOR)))
        rrect(c, x + 22, y - 22, 150, 44, 22); c.set_source_rgba(*TEAL, 0.92 * a); c.fill()
        small(c, f"LEVEL {lvl}", x + 97, y + 8, 20, IVORY, a, "c", 3)


HOTEL = (0, 8, CHAMP, 1); RES9 = (9, 16, hexc("#C9A77C"), 1); HOMES = (19, 108, TEAL_L, 1)
OFF = (112, 121, hexc("#6C8A9E"), 1); REST = (122, 122.9, hexc("#D2694F"), 1); ATT = (124, 125.9, hexc("#E0A040"), 1)
OFF2 = (126, 154, hexc("#6C8A9E"), 1); SKY = (148, 148.9, hexc("#E0A040"), 1); LNG = (152, 154.9, hexc("#C2506A"), 1)


def s0(c, lt, d, g):
    K = cam_lerp((430, 1.2, 760), (410, 1.25, 760), seg(lt, 0, d))
    sky(c, K, g); tower(c, K, g); ruler(c, K, eout(seg(lt, 0.3, 0.8)))
    lift(c, K, (lt * 120) % 600, 1, False)
    title(c, "Inside the Burj Khalifa", "What's inside", "all 163 floors?", lt, 300)
    stat(c, 800, 760, "828 m", "To the tip", eout(seg(lt, 0.6, 1.0)), TEAL, 300, 150, 66)
    stat(c, 800, 940, "163", "Floors", eout(seg(lt, 1.0, 1.4)), TEAL, 300, 150, 66)


def s1(c, lt, d, g):
    K = cam_lerp((410, 1.25, 760), (40, 7.0, 820), seg(lt, 0, 1.3))
    sky(c, K, g)
    kb1 = eout(seg(lt, 0.9, 1.4)); kb2 = eout(seg(lt, d * 0.45, d * 0.45 + 0.5))
    tower(c, K, g, [(0, 8, CHAMP, kb1), (9, 16, hexc("#C9A77C"), kb2)])
    lift(c, K, lerp(0, fm(16), clamp(lt / d)), 1)
    tag(c, K, 0, 8, "Armani Hotel", "Up to level 8", kb1, -1)
    tag(c, K, 9, 16, "Armani Residences", "Levels 9 to 16", kb2, 1)


def s2(c, lt, d, g):
    K = cam_lerp((40, 7.0, 820), (230, 1.9, 760), seg(lt, 0, d))
    sky(c, K, g)
    kb = eout(seg(lt, 0.2, 0.9))
    tower(c, K, g, [HOTEL, RES9, (19, 108, TEAL_L, kb)], (19, 108))
    lift(c, K, lerp(fm(19), fm(108), clamp(lt / d)), 1)
    n = int(900 * eout(seg(lt, 0.3, d - 0.3)))
    tag(c, K, 19, 108, f"{n} homes", "Levels 19 to 108", kb, 1, 230)
    ruler(c, K, 0.8)


def s3(c, lt, d, g):
    K = cam_lerp((230, 1.9, 760), (455, 5.0, 820), seg(lt, 0, 1.2))
    sky(c, K, g)
    ko = eout(seg(lt, 0.6, 1.1)); kr = eout(seg(lt, d * 0.35, d * 0.35 + 0.4)); ka = eout(seg(lt, d * 0.65, d * 0.65 + 0.4))
    tower(c, K, g, [HOMES, (112, 121, hexc("#6C8A9E"), ko), (126, 140, hexc("#6C8A9E"), ko), (122, 122.9, hexc("#D2694F"), kr), (124, 125.9, hexc("#E0A040"), ka)])
    lift(c, K, lerp(fm(110), fm(125), clamp(lt / d)), 1)
    tag(c, K, 112, 121, "Offices", "Corporate Suites", ko, -1, 230)
    tag(c, K, 122, 122.9, "Restaurant", "Level 122", kr, 1, 230)
    if ka > 0: tag(c, K, 124, 125.9, "At the Top", "Levels 124 and 125", ka, -1, 230, hexc("#E0A040"))


def s4(c, lt, d, g):
    K = cam_lerp((455, 5.0, 820), (570, 4.6, 820), seg(lt, 0, d))
    sky(c, K, g)
    k1 = eout(seg(lt, 0.2, 0.7)); k2 = eout(seg(lt, d * 0.5, d * 0.5 + 0.5))
    tower(c, K, g, [OFF2, (148, 148.9, hexc("#E0A040"), k1), (152, 154.9, hexc("#C2506A"), k2)], (152, 154.9))
    lift(c, K, lerp(fm(140), fm(154), clamp(lt / d)), 1)
    tag(c, K, 148, 148.9, "555 m deck", "Level 148", k1, -1, 240, hexc("#E0A040"))
    tag(c, K, 152, 154.9, "Highest lounge", "585 m, levels 152 to 154", k2, 1, 240, hexc("#C2506A"))
    ruler(c, K, 1)


def s5(c, lt, d, g):
    K = cam_lerp((570, 4.6, 820), (700, 2.6, 900), seg(lt, 0, 1.6))
    if lt > 1.8: K = cam_lerp((700, 2.6, 900), (430, 1.15, 760), seg(lt, 1.8, d))
    sky(c, K, g); tower(c, K, g, [(156, 163, GREY, eout(seg(lt, 0.2, 0.6)))]); ruler(c, K, 1)
    m = lerp(fm(155), TIP, eout(seg(lt, 0.4, 1.7)))
    y = K.y(m); glow(c, K.x(0), y, 50, CHAMP, 0.7)
    kt = eout(seg(lt, 1.2, 1.7))
    if kt > 0: stat(c, 760, 460, "828 m", "The spire tip", kt, TEAL, 300, 150, 66)
    save_card(c, seg(lt, d - 2.2, d - 1.6), 1000)


def sfx(starts, durs):
    return [(s - 0.15, "whoosh", -28) for s in starts[1:]]


EP = {"voice": "dxb_burj", "lines": LINES, "tempo": 1.06, "lead": 0.2, "gap": 0.3, "tail": 1.0, "cap": DCAP, "motes": False,
      "scenes": [s0, s1, s2, s3, s4, s5], "music": "m05_ambient_piano.mp3", "music_vol": 0.14, "sfx": sfx,
      "keys": ("burj", "khalifa", "armani", "hotel", "residences", "homes", "offices", "restaurant", "lounge", "spire")}
