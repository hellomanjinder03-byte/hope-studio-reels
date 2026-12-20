"""Premium 2D engine for the market news / WHAT IF page (look locked in NEWS_RUNBOOK.md: palette + detail kit from @investinganimations).
Usage: python3 mk.py <episode> <out.mp4>   |   python3 mk.py <episode> still <out.jpg> t1 t2 ...
Episode file mk_eps/<ep>.py defines EP = {"voice": prefix, "tempo", "lead", "gap", "tail", "scenes": [fn per voice line], "lines": [...],
"music", "music_vol", "sfx": fn(times)->[(t,name,gain)]}. Each scene fn(c, lt, d, g) draws one voice line: lt = seconds into the line,
d = line length, g = global time."""
import os, sys, math, subprocess, tempfile, importlib, random
import numpy as np, cairocffi as cairo, cv2

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
W, H, FPS = 1080, 1920, 30


def hexc(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))


BASE, NIGHT, NAVY = hexc("#0D0C14"), hexc("#121421"), hexc("#1A2443")
PAPER, GOLD, BRONZE = hexc("#EDECE2"), hexc("#D2AC61"), hexc("#AA824A")
RED, WINE, LIME, SAGE = hexc("#F04E61"), hexc("#AB3E4D"), hexc("#6FA20F"), hexc("#9BAB91")
SKIN, HAIR, HOOD = hexc("#C99B78"), hexc("#2A2026"), hexc("#2B3A66")
HEAD, BODY = "Anton", "Inter"


# ---------- easing ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def eout(x): x = clamp(x); return 1 - (1 - x) ** 3
def back(x): x = clamp(x); s = 1.4; return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2
def seg(t, a, b): return clamp((t - a) / max(1e-6, b - a))
def lerp(a, b, k): return a + (b - a) * k


# ---------- primitives ----------
def rrect(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def font(c, name, size, bold=False):
    c.select_font_face(name, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)


def text(c, s, x, y, size, col, a=1.0, face=HEAD, bold=False, align="c", track=0):
    font(c, face, size, bold)
    if track:
        ws = [c.text_extents(ch)[4] + track for ch in s]; tw = sum(ws) - track
    else:
        tw = c.text_extents(s)[4]
    x0 = x - tw / 2 if align == "c" else (x - tw if align == "r" else x)
    c.set_source_rgba(*col, a)
    if track:
        cx = x0
        for ch, w_ in zip(s, ws): c.move_to(cx, y); c.show_text(ch); cx += w_
    else:
        c.move_to(x0, y); c.show_text(s)
    return tw


def glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()


def vgrad(c, x, y, w, h, top, bot, a0=1, a1=1):
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgba(0, *top, a0); g.add_color_stop_rgba(1, *bot, a1)
    c.set_source(g); c.rectangle(x, y, w, h); c.fill()


# ---------- detail kit ----------
_rng = random.Random(7)
CITY = []
for i in range(46):
    bw = _rng.uniform(40, 120); bh = _rng.uniform(220, 760); CITY.append((bw, bh, _rng.random(), [(_rng.random(), _rng.random()) for _ in range(60)]))


def city(c, x, y, w, h, t, dim=1.0):
    """night skyline seen through a window: sky gradient, building blocks with a grid of lit windows"""
    c.save(); c.rectangle(x, y, w, h); c.clip()
    vgrad(c, x, y, w, h, hexc("#0B1226"), NAVY)
    glow(c, x + w * 0.7, y + h * 0.9, w * 0.6, hexc("#2C3A6E"), 0.5 * dim)
    bx = x - 30
    for bw, bh, sd, wins in CITY:
        if bx > x + w: break
        top = y + h - bh * (h / 900)
        c.set_source_rgb(*lerp3(NIGHT, BASE, 0.4)); c.rectangle(bx, top, bw, y + h - top); c.fill()
        cols = max(2, int(bw // 18)); rows = int((y + h - top - 20) // 26)
        k = 0
        for r_ in range(rows):
            for q in range(cols):
                on, warm = wins[k % 60]; k += 1
                if on < 0.42: continue
                if math.sin(t * 0.9 + k * 2.7) > 0.93: continue      # windows switch off and on, so the city is alive
                flick = 0.7 + 0.3 * math.sin(t * 1.6 + k)
                col = GOLD if warm > 0.35 else hexc("#8FA6D8")
                c.set_source_rgba(*col, (0.55 if warm > 0.35 else 0.35) * flick * dim)
                c.rectangle(bx + 6 + q * (bw - 8) / cols, top + 14 + r_ * 26, (bw - 8) / cols - 6, 12); c.fill()
        bx += bw + _rng.uniform(4, 14) * 0 + 8
    # moving traffic lights along the street, a blinking plane crossing the sky, a passing searchlight
    for j in range(7):
        u = ((t * (0.05 + 0.015 * j) + j * 0.37) % 1.2) - 0.1; d_ = 1 if j % 2 else -1
        xx = x + (u if d_ > 0 else 1 - u) * w; yy = y + h - 10 - (j % 3) * 7
        c.set_source_rgba(*((1, 0.95, 0.8) if d_ > 0 else (1, 0.35, 0.3)), 0.8 * dim); c.arc(xx, yy, 3, 0, 6.2832); c.fill()
    pu = (t * 0.035) % 1.3 - 0.15; px, py = x + pu * w, y + h * 0.16 + 20 * pu
    if math.sin(t * 7) > 0.3: c.set_source_rgba(1, 0.3, 0.3, 0.9 * dim); c.arc(px, py, 3.5, 0, 6.2832); c.fill()
    c.set_source_rgba(1, 1, 1, 0.6 * dim); c.arc(px - 8, py, 2, 0, 6.2832); c.fill()
    sa = -0.5 + 0.35 * math.sin(t * 0.45); sx0 = x + w * 0.25
    c.save(); c.translate(sx0, y + h); c.rotate(sa)
    gr = cairo.LinearGradient(0, 0, 0, -h); gr.add_color_stop_rgba(0, 1, 1, 1, 0.07 * dim); gr.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.move_to(-8, 0); c.line_to(8, 0); c.line_to(60, -h * 1.2); c.line_to(-60, -h * 1.2); c.close_path(); c.set_source(gr); c.fill(); c.restore()
    c.restore()


def lerp3(a, b, k): return tuple(lerp(a[i], b[i], k) for i in range(3))


def window(c, x, y, w, h, t, dim=1.0):
    city(c, x, y, w, h, t, dim)
    c.set_source_rgba(*BASE, 1); c.set_line_width(18); c.rectangle(x, y, w, h); c.stroke()
    c.set_line_width(10)
    for k in (1, 2): c.move_to(x + w * k / 3, y); c.line_to(x + w * k / 3, y + h); c.stroke()
    c.move_to(x, y + h * 0.55); c.line_to(x + w, y + h * 0.55); c.stroke()
    g = cairo.LinearGradient(x, y, x + w, y + h); g.add_color_stop_rgba(0, 1, 1, 1, 0.06); g.add_color_stop_rgba(0.5, 1, 1, 1, 0); g.add_color_stop_rgba(1, 1, 1, 1, 0.03)
    c.set_source(g); c.rectangle(x, y, w, h); c.fill()


DUST = [(random.Random(i).random(), random.Random(i + 99).random(), random.Random(i + 7).uniform(1.2, 3.2)) for i in range(90)]


def spotlight(c, x, top, bot, w0, w1, t, a=0.22, col=GOLD):
    """warm light cone from above with dust floating inside and a pool of light on the floor"""
    sw = 10 * math.sin(t * 0.9); x = x + sw * 0.3; a = a * (0.9 + 0.1 * math.sin(t * 3.1))
    g = cairo.LinearGradient(0, top, 0, bot); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, a * 0.25)
    c.set_source(g); c.move_to(x - w0 / 2, top); c.line_to(x + w0 / 2, top); c.line_to(x + w1 / 2 + sw, bot); c.line_to(x - w1 / 2 + sw, bot); c.close_path(); c.fill()
    c.save(); c.translate(x + sw, bot); c.scale(1, 0.18); glow(c, 0, 0, w1 * 0.7, col, a * 1.6); c.restore()
    for u, v, r in DUST:
        yy = top + ((v + t * 0.018 * r) % 1) * (bot - top)
        k = (yy - top) / (bot - top); half = lerp(w0, w1, k) / 2
        xx = x + (u - 0.5) * 2 * half * 0.9 + math.sin(t * 0.6 + u * 9) * 6
        c.set_source_rgba(*PAPER, 0.25 + 0.25 * math.sin(t * 2 + u * 20)); c.arc(xx, yy, r * 0.8, 0, 2 * math.pi); c.fill()


def floor(c, y, col=NIGHT):
    vgrad(c, 0, y, W, H - y, col, BASE)
    c.set_source_rgba(*PAPER, 0.05); c.set_line_width(2); c.move_to(0, y); c.line_to(W, y); c.stroke()


def tag(c, s, x, y, col=SAGE, a=1.0):
    font(c, BODY, 22, True); tw = sum(c.text_extents(ch)[4] + 2.5 for ch in s)
    rrect(c, x - tw / 2 - 18, y - 30, tw + 36, 44, 10); c.set_source_rgba(*BASE, 0.85 * a); c.fill_preserve()
    c.set_source_rgba(*col, 0.7 * a); c.set_line_width(2); c.stroke()
    text(c, s, x, y, 22, col, a, BODY, True, track=2.5)


def card(c, x, y, w, h, big, sub, col, a=1.0, bigsize=110, subcol=SAGE):
    """data card: dark panel, thin glowing border, big number, small line under it"""
    glow(c, x + w / 2, y + h / 2, w * 0.75, col, 0.10 * a)
    rrect(c, x, y, w, h, 26); c.set_source_rgba(*NIGHT, 0.94 * a); c.fill_preserve()
    c.set_source_rgba(*col, 0.9 * a); c.set_line_width(3); c.stroke()
    rrect(c, x + 8, y + 8, w - 16, h - 16, 20); c.set_source_rgba(*col, 0.18 * a); c.set_line_width(1.5); c.stroke()
    text(c, big, x + w / 2, y + h * 0.56, bigsize, col, a)
    if sub: text(c, sub, x + w / 2, y + h * 0.84, 28, subcol, a, BODY, True, track=1.5)


def headline(c, l1, l2, col2, t, a_out=1.0, y=300):
    k1, k2 = eout(seg(t, 0.0, 0.45)), eout(seg(t, 0.12, 0.6))
    if l1: text(c, l1, W / 2, y + 30 * (1 - k1), 92, PAPER, k1 * a_out)
    if l2: text(c, l2, W / 2, y + 108 + 30 * (1 - k2), 108, col2, k2 * a_out)


def clock(c, x, y, r, secs, a=1.0):
    """wall clock with a bronze rim; secs = seconds since midnight"""
    glow(c, x, y, r * 1.6, GOLD, 0.10 * a)
    c.arc(x, y, r + 14, 0, 2 * math.pi); c.set_source_rgba(*BRONZE, a); c.fill()
    c.arc(x, y, r + 6, 0, 2 * math.pi); c.set_source_rgba(*hexc("#6E5530"), a); c.fill()
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*PAPER, a); c.fill()
    for i in range(60):
        ang = i / 60 * 2 * math.pi; l = 18 if i % 5 == 0 else 7
        c.set_source_rgba(*BASE, a); c.set_line_width(4 if i % 5 == 0 else 2)
        c.move_to(x + math.sin(ang) * (r - 6), y - math.cos(ang) * (r - 6)); c.line_to(x + math.sin(ang) * (r - 6 - l), y - math.cos(ang) * (r - 6 - l)); c.stroke()
    h_, m_, s_ = (secs / 3600) % 12, (secs / 60) % 60, secs % 60
    for ang, L, wd, col in ((h_ / 12, r * 0.5, 10, BASE), (m_ / 60, r * 0.75, 7, BASE), (s_ / 60, r * 0.85, 3, RED)):
        an = ang * 2 * math.pi; c.set_source_rgba(*col, a); c.set_line_width(wd); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(x, y); c.line_to(x + math.sin(an) * L, y - math.cos(an) * L); c.stroke()
    c.arc(x, y, 9, 0, 2 * math.pi); c.set_source_rgba(*RED, a); c.fill()


def money(v):
    if v >= 1e12 - 1: return "$1,000,000,000,000"
    return "${:,.0f}".format(v)


def short(v):
    if v >= 1e9: return f"${v / 1e9:,.1f}B".replace(".0B", "B")
    return f"${v / 1e6:,.0f}M"


# ---------- character: our own young guy (never a real person) ----------
def person(c, x, y, s, P=None, a=1.0, rim=GOLD):
    """flat vector man standing, feet at (x, y). P: arm_l/arm_r (angle from down, rad), fore_l/fore_r, look (-1..1), phone (bool),
    blink (0..1), smile (0..1), lean"""
    P = P or {}
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(P.get("lean", 0))
    # shadow
    c.save(); c.scale(1, 0.18); glow(c, 0, 0, 120, (0, 0, 0), 0.55 * a); c.restore()
    def limb(x0, y0, a1, l1, a2, l2, w, col):
        x1, y1 = x0 + math.sin(a1) * l1, y0 + math.cos(a1) * l1
        x2, y2 = x1 + math.sin(a1 + a2) * l2, y1 + math.cos(a1 + a2) * l2
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_source_rgba(*col, a); c.set_line_width(w); c.move_to(x0, y0); c.line_to(x1, y1); c.line_to(x2, y2); c.stroke()
        return x2, y2
    # legs (dark jeans) + shoes
    for sx in (-1, 1):
        lx, ly = limb(sx * 22, -200, sx * 0.05, 100, -sx * 0.03, 98, 40, hexc("#1C2238"))
        rrect(c, lx - 26 + sx * 8, ly - 10, 56, 22, 10); c.set_source_rgba(*PAPER, a); c.fill()
        c.set_source_rgba(*SAGE, a * 0.6); c.rectangle(lx - 24 + sx * 8, ly + 6, 52, 5); c.fill()
    # back arm
    TOP = P.get("top", HOOD); hood = P.get("hoodie", True)
    al, fl = P.get("arm_l", 0.15), P.get("fore_l", -0.2)
    limb(-58, -390, al, 92, fl, 86, 34, lerp3(TOP, BASE, 0.35))
    # hoodie torso
    c.move_to(-66, -400); c.curve_to(-78, -330, -74, -250, -62, -190); c.line_to(62, -190); c.curve_to(74, -250, 78, -330, 66, -400)
    c.curve_to(40, -428, -40, -428, -66, -400); c.close_path()
    g = cairo.LinearGradient(-70, 0, 70, 0); g.add_color_stop_rgba(0, *lerp3(TOP, BASE, 0.35), a); g.add_color_stop_rgba(0.65, *TOP, a); g.add_color_stop_rgba(1, *lerp3(TOP, rim, 0.35), a)
    c.set_source(g); c.fill()
    if hood:   # hoodie pocket + strings + hood
        rrect(c, -44, -262, 88, 46, 14); c.set_source_rgba(*lerp3(TOP, BASE, 0.25), a); c.fill()
        c.set_source_rgba(*PAPER, 0.8 * a); c.set_line_width(4)
        for sx in (-12, 12): c.move_to(sx, -404); c.line_to(sx * 1.2, -350); c.stroke()
        c.move_to(-46, -410); c.curve_to(-30, -385, 30, -385, 46, -410); c.set_source_rgba(*lerp3(TOP, BASE, 0.45), a); c.set_line_width(14); c.stroke()
    else:      # jacket / shirt: collar V + shirt + buttons or lapels
        shirt = P.get("shirt", PAPER)
        c.move_to(-30, -414); c.line_to(0, -340); c.line_to(30, -414); c.close_path(); c.set_source_rgba(*shirt, a); c.fill()
        if P.get("lapels"):
            for sx in (-1, 1):
                c.move_to(sx * 30, -414); c.line_to(sx * 4, -330); c.line_to(sx * 22, -300); c.line_to(sx * 50, -400); c.close_path()
                c.set_source_rgba(*lerp3(TOP, BASE, 0.4), a); c.fill()
        else:
            for k in range(3): c.arc(0, -320 + k * 40, 4, 0, 2 * math.pi); c.set_source_rgba(*lerp3(TOP, BASE, 0.5), a); c.fill()
        if P.get("chain"):
            c.move_to(-16, -402); c.curve_to(-8, -372, 8, -372, 16, -402); c.set_source_rgba(*GOLD, a); c.set_line_width(3); c.stroke()
    # neck + head
    c.set_source_rgba(*lerp3(SKIN, BASE, 0.25), a); c.rectangle(-14, -440, 28, 34); c.fill()
    lk = P.get("look", 0)
    hx, hy = lk * 6, -492
    c.save(); c.translate(hx, hy)
    c.arc(0, 0, 50, 0, 2 * math.pi); c.set_source_rgba(*SKIN, a); c.fill()
    c.arc(0, 0, 50, -0.9, 0.9); c.set_source_rgba(*rim, 0.35 * a); c.set_line_width(5); c.stroke()
    # ear
    c.arc(-48 + lk * 6, 4, 10, 0, 2 * math.pi); c.set_source_rgba(*lerp3(SKIN, BASE, 0.15), a); c.fill()
    # hair: messy top
    hs = P.get("hair", "messy"); hc = P.get("hair_col", HAIR)
    if hs == "messy":
        c.move_to(-54, -4); c.curve_to(-62, -56, -20, -78, 14, -70); c.curve_to(48, -66, 64, -34, 52, -2)
        c.curve_to(40, -26, 20, -34, -6, -30); c.curve_to(-24, -28, -40, -18, -54, -4); c.close_path()
    elif hs == "slick":
        c.move_to(-52, 2); c.curve_to(-58, -50, -30, -66, 10, -64); c.curve_to(50, -62, 60, -30, 54, 0)
        c.curve_to(46, -24, 30, -36, 0, -38); c.curve_to(-26, -38, -44, -22, -52, 2); c.close_path()
    else:   # receding / short
        c.move_to(-52, 6); c.curve_to(-56, -26, -48, -40, -36, -44); c.line_to(-30, -22); c.curve_to(-40, -14, -46, -4, -52, 6); c.close_path()
        c.move_to(52, 6); c.curve_to(56, -26, 48, -40, 36, -44); c.line_to(30, -22); c.curve_to(40, -14, 46, -4, 52, 6); c.close_path()
    c.set_source_rgba(*hc, a); c.fill()
    if hs == "slick":
        c.set_source_rgba(*PAPER, 0.18 * a); c.set_line_width(3)
        for k in range(3): c.move_to(-30 + k * 14, -54); c.curve_to(-10 + k * 14, -60, 20 + k * 10, -52, 40, -30 + k * 4); c.stroke()
    # face
    bl = P.get("blink", 0); ex = lk * 12
    for sx in (-17, 19):
        c.save(); c.translate(sx + ex, 4); c.scale(1, max(0.12, 1 - bl))
        c.arc(0, 0, 6.5, 0, 2 * math.pi); c.set_source_rgba(*BASE, a); c.fill(); c.restore()
        c.set_source_rgba(*HAIR, a); c.set_line_width(4.5); c.move_to(sx + ex - 9, -13); c.line_to(sx + ex + 9, -15); c.stroke()
    if P.get("shades"):
        for sx in (-17, 19):
            rrect(c, sx + ex - 17, -8, 34, 22, 8); c.set_source_rgba(*BASE, a); c.fill()
            c.set_source_rgba(*PAPER, 0.25 * a); c.set_line_width(2); c.move_to(sx + ex - 10, -2); c.line_to(sx + ex - 2, -2); c.stroke()
        c.set_source_rgba(*BASE, a); c.set_line_width(4); c.move_to(-1 + ex, 0); c.line_to(3 + ex, 0); c.stroke()
    if P.get("glasses"):
        for sx in (-17, 19):
            c.arc(sx + ex, 4, 15, 0, 2 * math.pi); c.set_source_rgba(*BRONZE, a); c.set_line_width(3.5); c.stroke()
        c.move_to(-2 + ex, 4); c.line_to(4 + ex, 4); c.stroke()
    sm = P.get("smile", 0.3)
    c.set_source_rgba(*hexc("#7A4A3A"), a); c.set_line_width(4.5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-12 + ex, 26); c.curve_to(-4 + ex, 26 + 10 * sm, 6 + ex, 26 + 10 * sm, 14 + ex, 25 - 4 * sm); c.stroke()
    c.restore()
    # front arm (+ phone)
    ar, fr = P.get("arm_r", -0.15), P.get("fore_r", 0.2)
    hx2, hy2 = limb(58, -390, ar, 92, fr, 86, 36, TOP)
    c.arc(hx2, hy2, 17, 0, 2 * math.pi); c.set_source_rgba(*SKIN, a); c.fill()
    if P.get("phone"):
        c.save(); c.translate(hx2 - 4, hy2 - 30); c.rotate(-0.15)
        rrect(c, -20, -34, 40, 70, 8); c.set_source_rgba(*BASE, a); c.fill()
        rrect(c, -16, -30, 32, 62, 6); c.set_source_rgba(*GOLD, 0.85 * a); c.fill()
        c.restore(); glow(c, hx2, hy2 - 40, 90, GOLD, 0.25 * a)
    c.restore()


def phone(c, cx, cy, w, a, draw_screen, tilt=0.0):
    """big glass phone mockup; draw_screen(c, x, y, w, h) fills the screen"""
    h = w * 2.05
    c.save(); c.translate(cx, cy); c.rotate(tilt)
    glow(c, 0, 0, w * 1.3, GOLD, 0.12 * a)
    rrect(c, -w / 2 - 14, -h / 2 - 14, w + 28, h + 28, 60); c.set_source_rgba(*hexc("#2A2C34"), a); c.fill()
    rrect(c, -w / 2 - 14, -h / 2 - 14, w + 28, h + 28, 60); c.set_source_rgba(*PAPER, 0.25 * a); c.set_line_width(2); c.stroke()
    rrect(c, -w / 2, -h / 2, w, h, 48); c.set_source_rgba(*hexc("#07070B"), a); c.fill()
    c.save(); rrect(c, -w / 2, -h / 2, w, h, 48); c.clip(); draw_screen(c, -w / 2, -h / 2, w, h, a)
    g = cairo.LinearGradient(-w / 2, -h / 2, w / 2, h / 2); g.add_color_stop_rgba(0, 1, 1, 1, 0.10 * a); g.add_color_stop_rgba(0.45, 1, 1, 1, 0); g.add_color_stop_rgba(1, 1, 1, 1, 0.02 * a)
    c.set_source(g); c.paint(); c.restore()
    rrect(c, -55, -h / 2 + 16, 110, 30, 15); c.set_source_rgba(0, 0, 0, a); c.fill()
    c.restore()


# ---------- frame finishing: vignette + grain ----------
def _vig():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
    v = np.clip(1.0 - 0.55 * np.clip(d - 0.35, 0, None) ** 1.4, 0.35, 1.0)
    return (v * 255).astype(np.uint8)


VIG = None
GRAIN = None


def finish(bgr, fi):
    global VIG, GRAIN
    if VIG is None:
        VIG = cv2.merge([_vig()] * 3)
        rs = np.random.RandomState(3)
        GRAIN = [cv2.resize(rs.randint(0, 255, (H // 3, W // 3), np.uint8), (W, H), interpolation=cv2.INTER_LINEAR) for _ in range(6)]
    out = cv2.multiply(bgr, VIG, scale=1 / 255)
    gn = cv2.merge([GRAIN[fi % 6]] * 3)
    return cv2.addWeighted(out, 0.955, gn, 0.045, -0.045 * 128 + 2)


# ---------- captions ----------
CAP = {"face": HEAD, "size": 64, "key": None, "upper": True, "band": None, "ink": None, "bold": False, "shadow": 0.55}


def caption(c, words, lt, d, keys=()):
    """karaoke caption at the bottom: chunks of up to 4 words, spoken word in GOLD, key words GOLD always"""
    if not words: return
    g = cairo.LinearGradient(0, 1230, 0, 1420); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(0.45, *(CAP["band"] or BASE), 0.78); g.add_color_stop_rgba(1, *(CAP["band"] or BASE), 0.9)
    c.set_source(g); c.rectangle(0, 1230, W, 190); c.fill()
    lens = [len(w) + 2 for w in words]; tot = sum(lens); acc = 0; times = []
    for L in lens: times.append(acc / tot * d * 0.94); acc += L
    cur = max(i for i, tt in enumerate(times) if tt <= lt) if lt >= 0 else 0
    ch0 = (cur // 4) * 4; chunk = words[ch0:ch0 + 4]
    font(c, CAP["face"], CAP["size"], CAP["bold"]); sp = 18
    up = (lambda w: w.upper()) if CAP["upper"] else (lambda w: w)
    ws = [c.text_extents(up(w))[4] for w in chunk]; tw = sum(ws) + sp * (len(chunk) - 1)
    if tw > 900:   # long chunks shrink to fit inside the frame instead of clipping at the edges
        font(c, CAP["face"], CAP["size"] * 900 / tw, CAP["bold"]); ws = [c.text_extents(up(w))[4] for w in chunk]; tw = sum(ws) + sp * (len(chunk) - 1)
    x = W / 2 - tw / 2; y = 1360
    for i, w in enumerate(chunk):
        k = ch0 + i; spoken = k <= cur
        col = (CAP["key"] or GOLD) if (k == cur or any(ch.isdigit() for ch in w) or w.strip(".,?!").lower() in keys) else (CAP["ink"] or PAPER)
        a = 1.0 if spoken else 0.35
        c.set_source_rgba(0, 0, 0, CAP["shadow"] * a); c.move_to(x + 3, y + 4); c.show_text(up(w))
        c.set_source_rgba(*col, a); c.move_to(x, y); c.show_text(up(w)); x += ws[i] + sp


# ---------- render ----------
_MR = __import__("random").Random(5)
MOTES = [(_MR.uniform(0, 1), _MR.uniform(0, 1), _MR.uniform(1.5, 4.5), _MR.uniform(0.15, 0.5), _MR.uniform(-1, 1)) for _ in range(46)]


def motes(c, g):
    """foreground dust that never stops drifting, so no frame is ever still"""
    for x0, y0, r, a, w in MOTES:
        x = (x0 * W + g * 22 * (0.5 + abs(w)) + 30 * math.sin(g * 0.7 + w * 6)) % W
        y = (y0 * H - g * 30 * (0.4 + r / 5)) % H
        c.arc(x, y, r, 0, 6.2832); c.set_source_rgba(1, 0.92, 0.75, a * (0.6 + 0.4 * math.sin(g * 2 + w * 9))); c.fill()


def run(ep, out, stills=None):
    EP = importlib.import_module(f"mk_eps.{ep}").EP
    CAP.update(EP.get("cap", {}))
    tempo, lead, gap, tail = EP.get("tempo", 1.0), EP.get("lead", 0.25), EP.get("gap", 0.2), EP.get("tail", 1.2)
    vdir = os.path.join(HERE, "media", "gold_voice")
    durs = []
    for i in range(len(EP["lines"])):
        p = os.path.join(vdir, f"{EP['voice']}_{i}.mp3")
        durs.append(float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p])) / tempo)
    starts = []; t = lead
    for d in durs: starts.append(t); t += d + gap
    total = t - gap + tail
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    surf2 = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c2 = cairo.Context(surf2)
    XF = 0.28

    def scene_at(cc, i, g):
        cc.save(); cc.set_source_rgb(*BASE); cc.paint()
        lt = g - starts[i]; d = durs[i]
        if EP.get("alive", True):   # owner 19 Dec: "more movement every single second" -> living camera on every scene
            u = clamp(lt / max(0.5, d + gap)); z = 1.0 + 0.07 * ease(u) + 0.012 * math.sin(g * 2.3)
            cc.translate(W / 2 + 14 * math.sin(g * 0.8 + i), H / 2 + 10 * math.cos(g * 1.1 + i)); cc.rotate(0.006 * math.sin(g * 0.6 + i)); cc.scale(z, z); cc.translate(-W / 2, -H / 2)
        EP["scenes"][i](cc, lt, d, g)
        if EP.get("alive", True) and EP.get("motes", True): motes(cc, g)
        cc.restore()
        if 0 <= lt <= d + gap: caption(cc, EP["lines"][i].replace("...", "").split(), lt, d, EP.get("keys", ()))

    def frame(fi):
        g = fi / FPS
        i = max([k for k, s in enumerate(starts) if s - XF <= g] or [0])
        scene_at(c, i, g)
        img = np.ndarray((H, W, 4), np.uint8, buffer=surf.get_data())[..., :3].copy()
        if i > 0 and g < starts[i]:          # crossfade from the previous scene
            k = (starts[i] - g) / XF
            scene_at(c2, i - 1, g); img2 = np.ndarray((H, W, 4), np.uint8, buffer=surf2.get_data())[..., :3]
            img = cv2.addWeighted(img, 1 - k, img2, k, 0)
        return finish(img, fi)

    if stills is not None:
        return [frame(int(s * FPS)) for s in stills], starts, durs, total
    tmp = tempfile.mkdtemp()
    # voice track
    import soundfile as sf
    sr = 44100; n = int(total * sr) + sr; voice = np.zeros(n, np.float32)
    for i, s in enumerate(starts):
        w = f"{tmp}/v{i}.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(vdir, f"{EP['voice']}_{i}.mp3"), "-af", f"atempo={tempo}", "-ar", str(sr), "-ac", "1", w], check=True)
        a = sf.read(w, dtype="float32")[0]; i0 = int(s * sr); voice[i0:i0 + len(a)] += a[: n - i0]
    sf.write(f"{tmp}/voice.wav", voice[: int(total * sr)], sr)
    fx = np.zeros(n, np.float32)
    for at, name, gdb in EP["sfx"](starts, durs):
        w = f"{tmp}/s.wav"; subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(HERE, "media", "sfx", f"{name}.mp3"), "-ar", str(sr), "-ac", "1", w], check=True)
        a = sf.read(w, dtype="float32")[0]; a = a / max(1e-6, np.abs(a).max()) * (10 ** (gdb / 20))
        i0 = int(at * sr); fx[i0:i0 + len(a)] += a[: max(0, n - i0)]
    sf.write(f"{tmp}/fx.wav", np.clip(fx[: int(total * sr)], -1, 1), sr)
    trk = os.path.join(HERE, "media", "music", EP["music"])
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", f"{tmp}/voice.wav", "-i", f"{tmp}/fx.wav", "-stream_loop", "-1", "-i", trk, "-filter_complex",
                           "[1:a]aresample=44100,asplit=2[v][vk];"
                           f"[3:a]aresample=44100,volume={EP.get('music_vol', 0.22)},afade=t=in:d=0.5,afade=t=out:st={total - 1.2:.2f}:d=1.2[m0];"
                           "[m0][vk]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[m];"
                           "[2:a]aresample=44100[f];[v][m][f]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.95[a]",
                           "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-maxrate", "8M", "-bufsize", "16M", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for fi in range(int(total * FPS)):
        pr.stdin.write(frame(fi).tobytes())
    pr.stdin.close(); pr.wait(); print("REEL", out, round(total, 2), "s")


if __name__ == "__main__":
    ep = sys.argv[1]
    if sys.argv[2] == "still":
        ims, st, du, tot = run(ep, None, [float(v) for v in sys.argv[4:]])
        cv2.imwrite(sys.argv[3], np.hstack([cv2.resize(i, (405, 720)) for i in ims])); print("starts", [round(s, 2) for s in st], "total", round(tot, 2))
    else:
        run(ep, sys.argv[2])


# ---------- HOOK KIT (owner 19 Dec: the hook must be full of movement) ----------
def bill(c, x, y, rot, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -70, -32, 140, 64, 6); c.set_source_rgba(*hexc("#7FA86A"), a); c.fill_preserve()
    c.set_source_rgba(*hexc("#3E5E34"), a); c.set_line_width(3); c.stroke()
    rrect(c, -58, -22, 116, 44, 4); c.set_source_rgba(*hexc("#3E5E34"), 0.6 * a); c.set_line_width(2); c.stroke()
    c.arc(0, 0, 15, 0, 6.2832); c.set_source_rgba(*hexc("#5C8450"), a); c.fill()
    text(c, "$", 0, 9, 24, hexc("#E9F2DC"), a)
    c.restore()


def coin(c, x, y, rot, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s * max(0.15, abs(math.cos(rot))), s)
    c.arc(0, 0, 26, 0, 6.2832); c.set_source_rgba(*BRONZE, a); c.fill()
    c.arc(0, -2, 24, 0, 6.2832); c.set_source_rgba(*GOLD, a); c.fill()
    c.arc(0, -2, 17, 0, 6.2832); c.set_source_rgba(*BRONZE, 0.5 * a); c.set_line_width(2); c.stroke()
    c.restore()


def rain(c, lt, t0, n=26, seed=1, kind="bill", dur=99, x0=0, x1=W, y_end=1350, speed=520):
    """money falling and fluttering from the top from t0 on"""
    if lt < t0: return
    r = random.Random(seed)
    for i in range(n):
        st = t0 + r.uniform(0, 1.6); sp = speed * r.uniform(0.75, 1.3)
        u = lt - st
        if u < 0: continue
        y = -80 + u * sp
        if y > y_end + 60 and lt - t0 > dur: continue
        y = -80 + (u * sp) % (y_end + 140)
        x = r.uniform(x0, x1) + 40 * math.sin(u * 3 + i)
        rot = r.uniform(-1, 1) + 1.6 * math.sin(u * 2.4 + i)
        a = clamp((t0 + dur + 0.4 - lt) / 0.4) if lt > t0 + dur else 1.0
        (bill if kind == "bill" else coin)(c, x, y, rot, r.uniform(0.7, 1.15), a)


def punch(lt, hits, amt=0.06, dur=0.35):
    """zoom kick at each hit time; returns a scale factor"""
    z = 1.0
    for h in hits:
        u = (lt - h) / dur
        if 0 <= u <= 1: z += amt * math.sin(math.pi * u) * (1 - u * 0.3)
    return z


def shake(lt, t0, t1, amp=10):
    if not (t0 <= lt <= t1): return 0, 0
    k = 1 - (lt - t0) / (t1 - t0)
    return amp * k * math.sin(lt * 90), amp * k * math.cos(lt * 77)


def apply_punch(c, z, cx=540, cy=900, dx=0, dy=0):
    c.translate(cx + dx, cy + dy); c.scale(z, z); c.translate(-cx, -cy)


def rings(c, x, y, lt, t0, t1, col=GOLD):
    """radiating 'buzz' rings"""
    if not (t0 <= lt <= t1): return
    for k in range(3):
        u = ((lt - t0) * 1.6 + k / 3) % 1
        c.new_sub_path(); c.arc(x, y, 30 + 120 * u, 0, 6.2832); c.set_source_rgba(*col, (1 - u) * 0.7); c.set_line_width(4); c.stroke()


def flash(c, lt, t, col=(1, 1, 1), a=0.35, dur=0.18):
    u = (lt - t) / dur
    if 0 <= u <= 1: c.set_source_rgba(*col, a * (1 - u)); c.paint()


def burst(c, lt, t0, x, y, n=16, seed=4, kind="bill", spread=900, dur=1.6, up=900):
    """money exploding out of a point in arcs"""
    if lt < t0: return
    r = random.Random(seed); u = lt - t0
    for i in range(n):
        ang = r.uniform(-math.pi * 0.95, -math.pi * 0.05); sp = r.uniform(0.5, 1.0) * spread
        xx = x + math.cos(ang) * sp * u; yy = y + math.sin(ang) * up * r.uniform(0.6, 1.1) * u + 900 * u * u
        a = clamp((dur - u) / 0.4)
        if a > 0: (bill if kind == "bill" else coin)(c, xx, yy, r.uniform(-1, 1) + u * r.uniform(-6, 6), r.uniform(0.7, 1.1), a)
