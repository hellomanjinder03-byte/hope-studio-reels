"""DXB EXPLAINED look (new Dubai explainer page, owner 20 Dec 2026): luxurious, corporate, editorial.
Must look nothing like money.animated (navy/gold rooms, Anton), World Decoded (space globe, orange) or XAU (black charts).
Ivory paper, desert sand, deep emerald teal, champagne gold accents, serif headlines (Crimson Text), tracked Inter labels,
architectural line work and a real feeling Dubai skyline. Built on the mk.py runner (EP dict, scenes per voice line)."""
import math, random
from mk import *

IVORY, PAPER2, SAND, DUNE = hexc("#F4EFE6"), hexc("#EAE2D4"), hexc("#DCCDB3"), hexc("#C2A97F")
CHAMP, CHAMP_D = hexc("#B8965A"), hexc("#8E7140")
TEAL, TEAL_D, TEAL_L = hexc("#12403E"), hexc("#0B2A29"), hexc("#3F7C77")
INK, GREY = hexc("#1C1E1E"), hexc("#7D7A72")
SEA, SEA_D = hexc("#5E9C9C"), hexc("#2E6566")
DUSK1, DUSK2, DUSK3 = hexc("#F3C9A2"), hexc("#E7A38D"), hexc("#B9A2C4")
SERIF = "Crimson Text"
DCAP = {"face": "Inter", "size": 50, "key": CHAMP, "upper": False, "band": TEAL_D, "ink": IVORY, "bold": True, "shadow": 0.25}


# ---------- type ----------
def serif(c, s, x, y, size, col=INK, a=1.0, align="c", bold=True):
    c.new_path(); text(c, s, x, y, size, col, a, SERIF, bold, align); c.new_path()


def small(c, s, x, y, size=24, col=GREY, a=1.0, align="c", track=5):
    c.new_path(); text(c, s.upper(), x, y, size, col, a, "Inter", True, align, track=track); c.new_path()


def title(c, kicker, l1, l2, t, y=210, a=1.0, col2=TEAL):
    """editorial title: small tracked kicker, two serif lines, a short champagne rule"""
    k0, k1, k2 = eout(seg(t, 0.0, 0.35)), eout(seg(t, 0.08, 0.5)), eout(seg(t, 0.18, 0.6))
    if kicker: small(c, kicker, W / 2, y - 70, 24, CHAMP_D, k0 * a)
    if l1: serif(c, l1, W / 2, y + 18 * (1 - k1), 74, INK, k1 * a)
    if l2: serif(c, l2, W / 2, y + 86 + 18 * (1 - k2), 74, col2, k2 * a)
    w = 120 * eout(seg(t, 0.3, 0.8))
    c.set_source_rgba(*CHAMP, a); c.rectangle(W / 2 - w / 2, y + 120, w, 3); c.fill()


# ---------- grounds ----------
def paper(c, g, a=1.0):
    gr = cairo.LinearGradient(0, 0, 0, H); gr.add_color_stop_rgb(0, *IVORY); gr.add_color_stop_rgb(1, *PAPER2)
    c.set_source(gr); c.paint()
    # faint architectural grid that drifts
    off = (g * 6) % 60
    c.set_source_rgba(*DUNE, 0.12 * a); c.set_line_width(1)
    for i in range(-1, 20):
        x = i * 60 + off; c.move_to(x, 0); c.line_to(x, H); c.stroke()
    for j in range(33):
        y = j * 60; c.move_to(0, y); c.line_to(W, y); c.stroke()


def dusk(c, g, horizon=1150):
    gr = cairo.LinearGradient(0, 0, 0, horizon)
    gr.add_color_stop_rgb(0, *DUSK3); gr.add_color_stop_rgb(0.55, *DUSK2); gr.add_color_stop_rgb(1, *DUSK1)
    c.set_source(gr); c.rectangle(0, 0, W, horizon); c.fill()
    sx, sy = 760, horizon - 170 + 6 * math.sin(g * 0.4)
    glow(c, sx, sy, 380, hexc("#FFE6C4"), 0.55)
    c.arc(sx, sy, 70, 0, 6.2832); c.set_source_rgba(1, 0.95, 0.85, 0.95); c.fill()


def sea(c, g, y0, y1=H, col=SEA, col2=SEA_D):
    gr = cairo.LinearGradient(0, y0, 0, y1); gr.add_color_stop_rgb(0, *col); gr.add_color_stop_rgb(1, *col2)
    c.set_source(gr); c.rectangle(0, y0, W, y1 - y0); c.fill()
    rnd = random.Random(3)
    for i in range(46):
        x = (rnd.uniform(0, W) + g * rnd.uniform(8, 25)) % W; y = rnd.uniform(y0 + 10, y1 - 10)
        w = rnd.uniform(20, 70) * (0.5 + (y - y0) / (y1 - y0))
        a = 0.25 + 0.2 * math.sin(g * 2 + i)
        c.set_source_rgba(1, 1, 1, a * 0.5); c.rectangle(x, y, w, 2); c.fill()


# ---------- Dubai skyline ----------
def burj(c, x, base, h, col, lit=0.0, g=0):
    """Burj Khalifa silhouette: Y plan setbacks spiralling up, then the spire"""
    w = h * 0.115
    tiers = 9
    c.set_source_rgba(*col, 1)
    for i in range(tiers):
        f0 = i / tiers; f1 = (i + 1) / tiers
        ww = w * (1 - f0 * 0.82) * (0.92 if i % 2 else 1)
        y0 = base - h * 0.78 * f0; y1 = base - h * 0.78 * f1
        off = (ww * 0.18) * (1 if i % 3 == 0 else -1 if i % 3 == 1 else 0)
        c.rectangle(x - ww / 2 + off * 0.3, y1, ww, y0 - y1 + 1); c.fill()
    # spire
    c.move_to(x - w * 0.08, base - h * 0.78); c.line_to(x, base - h); c.line_to(x + w * 0.08, base - h * 0.78); c.close_path(); c.fill()
    if lit > 0:
        rnd = random.Random(7)
        for i in range(70):
            f = rnd.uniform(0.02, 0.74); yy = base - h * f; ww = w * (1 - f / 0.78 * 0.82) * 0.8
            xx = x + rnd.uniform(-ww / 2, ww / 2)
            on = 0.5 + 0.5 * math.sin(g * 1.3 + i)
            c.set_source_rgba(1, 0.9, 0.7, lit * on * 0.9); c.rectangle(xx, yy, 3, 2); c.fill()
        c.arc(x, base - h, 4, 0, 6.2832); c.set_source_rgba(1, 0.3, 0.3, lit * (0.5 + 0.5 * math.sin(g * 4))); c.fill()


def sail(c, x, base, h, col):
    """Burj Al Arab: a sail on a tiny island"""
    c.set_source_rgba(*col, 1)
    c.move_to(x - h * 0.05, base); c.line_to(x - h * 0.05, base - h)
    c.curve_to(x + h * 0.28, base - h * 0.7, x + h * 0.33, base - h * 0.3, x + h * 0.22, base); c.close_path(); c.fill()
    c.rectangle(x - h * 0.07, base - h * 1.08, h * 0.025, h * 0.3); c.fill()
    c.rectangle(x - h * 0.15, base - 6, h * 0.5, 6); c.fill()


def frame(c, x, base, h, col):
    w = h * 0.62; t = h * 0.12
    c.set_source_rgba(*col, 1)
    c.rectangle(x - w / 2, base - h, t, h); c.fill(); c.rectangle(x + w / 2 - t, base - h, t, h); c.fill()
    c.rectangle(x - w / 2, base - h, w, t * 0.8); c.fill()


def museum(c, x, base, h, col):
    """Museum of the Future: a torus with a void, on a green mound"""
    c.set_source_rgba(*col, 1)
    c.save(); c.translate(x, base - h * 0.55); c.scale(0.62, 1)
    c.arc(0, 0, h * 0.5, 0, 6.2832); c.arc_negative(0, -h * 0.02, h * 0.3, 6.2832, 0); c.fill(); c.restore()
    c.rectangle(x - h * 0.45, base - h * 0.1, h * 0.9, h * 0.1); c.fill()


def twin(c, x, base, h, col):
    """Emirates Towers style pair: triangular tops"""
    for dx, hh in ((-h * 0.12, h), (h * 0.12, h * 0.82)):
        w = h * 0.12
        c.set_source_rgba(*col, 1)
        c.move_to(x + dx - w / 2, base); c.line_to(x + dx - w / 2, base - hh * 0.82); c.line_to(x + dx, base - hh); c.line_to(x + dx + w / 2, base - hh * 0.82)
        c.line_to(x + dx + w / 2, base); c.close_path(); c.fill()


def tower(c, x, base, h, w, col, cap=0):
    c.set_source_rgba(*col, 1); c.rectangle(x - w / 2, base - h, w, h); c.fill()
    if cap == 1: c.move_to(x - w / 2, base - h); c.line_to(x, base - h - w * 0.8); c.line_to(x + w / 2, base - h); c.close_path(); c.fill()
    if cap == 2: c.arc(x, base - h, w / 2, math.pi, 0); c.fill()


def skyline(c, base, g, s=1.0, cx=540, lit=0.0, tone=0.0, burj_h=None):
    """layered skyline; tone 0 = day (sand haze) 1 = dusk silhouettes"""
    far = lerp3(hexc("#CBBBA2"), hexc("#9C8AA6"), tone); mid = lerp3(hexc("#A9967A"), hexc("#6E5C77"), tone); near = lerp3(hexc("#6F6656"), hexc("#3D3346"), tone)
    rnd = random.Random(21)
    for i in range(26):
        x = cx + (i - 13) * 46 * s + rnd.uniform(-10, 10); h = rnd.uniform(90, 260) * s
        tower(c, x, base, h, rnd.uniform(26, 44) * s, far, rnd.choice((0, 0, 1, 2)))
    twin(c, cx - 300 * s, base, 300 * s, mid)
    frame(c, cx + 310 * s, base, 230 * s, mid)
    for i in range(12):
        x = cx + (i - 6) * 82 * s + 30; h = rnd.uniform(140, 320) * s
        if abs(x - cx) < 70 * s: continue
        tower(c, x, base, h, rnd.uniform(34, 52) * s, mid, rnd.choice((0, 1, 2)))
    burj(c, cx, base, (burj_h or 760) * s, near, lit, g)
    museum(c, cx - 170 * s, base, 120 * s, near)
    for i in range(10):
        x = cx + (i - 5) * 110 * s + 55; h = rnd.uniform(60, 170) * s
        if abs(x - cx) < 80 * s: continue
        tower(c, x, base, h, rnd.uniform(40, 70) * s, near)
    if lit > 0:
        for i in range(160):
            x = cx + rnd.uniform(-520, 520) * s; y = base - rnd.uniform(10, 300) * s
            on = 0.5 + 0.5 * math.sin(g * 1.1 + i * 1.7)
            c.set_source_rgba(1, 0.88, 0.62, lit * on * 0.7); c.rectangle(x, y, 3, 3); c.fill()


# ---------- panels and marks ----------
def card(c, x, y, w, h, a=1.0, fill=None, line=CHAMP):
    if a <= 0: return
    rrect(c, x + 6, y + 10, w, h, 18); c.set_source_rgba(0, 0, 0, 0.10 * a); c.fill()
    rrect(c, x, y, w, h, 18); c.set_source_rgba(*(fill or (1, 1, 1)), 0.96 * a); c.fill_preserve()
    c.set_source_rgba(*line, 0.55 * a); c.set_line_width(2); c.stroke()


def stat(c, x, y, big, sub, a=1.0, col=TEAL, w=420, h=170, size=84):
    card(c, x - w / 2, y - h / 2, w, h, a)
    serif(c, big, x, y + 18, size, col, a)
    if sub: small(c, sub, x, y + h / 2 - 22, 20, GREY, a, track=4)


def pin(c, x, y, label, a=1.0, col=TEAL, g=0, side=1, sub=None):
    if a <= 0: return
    u = (g * 0.7) % 1
    c.new_sub_path(); c.arc(x, y, 10 + 30 * u, 0, 6.2832); c.set_source_rgba(*col, (1 - u) * 0.5 * a); c.set_line_width(3); c.stroke()
    c.arc(x, y, 9, 0, 6.2832); c.set_source_rgba(*col, a); c.fill(); c.arc(x, y, 4, 0, 6.2832); c.set_source_rgba(1, 1, 1, a); c.fill()
    if label:
        font(c, "Inter", 24, True); tw = c.text_extents(label.upper())[4] + 5 * len(label)
        lx = x + side * 26; bx = lx if side > 0 else lx - tw - 28
        rrect(c, bx, y - 22, tw + 28, 44, 10); c.set_source_rgba(1, 1, 1, 0.95 * a); c.fill()
        small(c, label, bx + 14, y + 9, 22, INK, a, "l", 5)
        if sub: small(c, sub, bx + 14, y + 40, 18, GREY, a, "l", 3)


def rule(c, x0, y, x1, a=1.0, col=CHAMP, wdt=2):
    c.set_source_rgba(*col, a); c.set_line_width(wdt); c.move_to(x0, y); c.line_to(x1, y); c.stroke()


def save_card(c, k, y=900):
    if k <= 0: return
    s = 0.9 + 0.1 * back(k); a = clamp(k * 2)
    c.save(); c.translate(W / 2, y); c.scale(s, s)
    rrect(c, -300, -95, 600, 190, 24); c.set_source_rgba(*TEAL, 0.97 * a); c.fill()
    c.set_source_rgba(*CHAMP, a); c.set_line_width(3); rrect(c, -288, -83, 576, 166, 18); c.stroke()
    serif(c, "Save + Share", 0, 26, 82, IVORY, a)
    c.restore()


def counter(v, fmt="{:,.0f}"):
    return fmt.format(v)


def gcard(c, x, y, w, h, a=1.0, r=22, tint=None):
    """premium frosted glass card (pair with d3.bg glass rect): milky white, top sheen, champagne hairline, soft shadow"""
    if a <= 0: return
    for i in range(8):
        rrect(c, x - i * 2, y + 10 - i * 1.2, w + i * 4, h + i * 3, r + i); c.set_source_rgba(0.05, 0.08, 0.08, 0.018 * a); c.fill()
    rrect(c, x, y, w, h, r); c.set_source_rgba(*(tint or (0.985, 0.975, 0.955)), 0.78 * a); c.fill_preserve()
    gr = cairo.LinearGradient(0, y, 0, y + h); gr.add_color_stop_rgba(0, 1, 1, 1, 0.35 * a); gr.add_color_stop_rgba(0.4, 1, 1, 1, 0); c.set_source(gr); c.fill()
    rrect(c, x + 0.75, y + 0.75, w - 1.5, h - 1.5, r); c.set_source_rgba(*CHAMP, 0.85 * a); c.set_line_width(1.5); c.stroke()


# ---------- v2 design language (owner 21 Dec 2026: premium, not dull): dark smoked glass, gold hairlines, ivory serif
NAVY = hexc("#0A1824"); GOLD2 = hexc("#E2B65C"); GOLD3 = hexc("#F5D78E"); IVORY2 = hexc("#FBF6EC"); MUTE2 = hexc("#AFC0C9")
DCAP2 = {"face": "Inter", "size": 50, "key": GOLD2, "upper": False, "band": NAVY, "ink": IVORY2, "bold": True, "shadow": 0.35}


def dcard(c, x, y, w, h, a=1.0, r=26, gold=True):
    """smoked glass card: pair with d3.bg glass rect so the city blurs behind it"""
    if a <= 0: return
    for i in range(10):
        rrect(c, x - i * 2, y + 12 - i, w + i * 4, h + i * 2.5, r + i); c.set_source_rgba(0, 0, 0, 0.025 * a); c.fill()
    rrect(c, x, y, w, h, r); c.set_source_rgba(*NAVY, 0.62 * a); c.fill_preserve()
    gr = cairo.LinearGradient(0, y, 0, y + h); gr.add_color_stop_rgba(0, 1, 1, 1, 0.16 * a); gr.add_color_stop_rgba(0.35, 1, 1, 1, 0.02 * a); gr.add_color_stop_rgba(1, 1, 1, 1, 0.0)
    c.set_source(gr); c.fill()
    rrect(c, x + 0.75, y + 0.75, w - 1.5, h - 1.5, r)
    gl = cairo.LinearGradient(x, y, x + w, y + h); gl.add_color_stop_rgba(0, *GOLD3, (0.95 if gold else 0.35) * a); gl.add_color_stop_rgba(0.5, *GOLD2, (0.45 if gold else 0.15) * a); gl.add_color_stop_rgba(1, *GOLD3, (0.9 if gold else 0.3) * a)
    c.set_source(gl); c.set_line_width(1.6); c.stroke()


def kicker(c, s, x, y, a, align="l", size=19):
    small(c, s, x, y, size, GOLD2, a, align, 5)


def title2(c, s, x, y, size, a, col=None, align="l"):
    serif(c, s, x, y, size, col or IVORY2, a, align)


def hero(c, kick, l1, l2, lt, y=250, a=1.0):
    """hook title over the 3D scene: gold kicker, two ivory serif lines, a short gold rule; soft shadow behind"""
    k0, k1, k2 = eout(seg(lt, 0.0, 0.4)), eout(seg(lt, 0.1, 0.55)), eout(seg(lt, 0.22, 0.7))
    g = cairo.RadialGradient(540, y + 80, 0, 540, y + 80, 520); g.add_color_stop_rgba(0, 0.02, 0.05, 0.08, 0.45 * k1 * a); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.rectangle(0, y - 200, W, 600); c.fill()
    kicker(c, kick, 540, y, k0 * a, "c", 22)
    serif(c, l1, 540, y + 92 + 18 * (1 - k1), 86, IVORY2, k1 * a)
    serif(c, l2, 540, y + 182 + 18 * (1 - k2), 86, GOLD3, k2 * a)
    c.set_source_rgba(*GOLD2, k2 * a); c.rectangle(540 - 50 * k2, y + 222, 100 * k2, 2.5); c.fill()


def chip(c, x, y, big, lab, a, w=290, h=150):
    if a <= 0: return
    s = 0.92 + 0.08 * back(a); c.save(); c.translate(x, y); c.scale(s, s); c.translate(-x, -y)
    dcard(c, x - w / 2, y - h / 2, w, h, a)
    serif(c, big, x, y + 16, 64, GOLD3, a); small(c, lab, x, y + 52, 17, MUTE2, a, "c", 4); c.restore()


def label(c, x, y, ax, ay, name, sub, a, col=None):
    """leader line from a 3D anchor to a smoked glass label card at (x, y) top left"""
    if a <= 0: return
    w = max(300, 24 * len(name) + 70); h = 112 if sub else 80
    ex = x if ax > x + w / 2 else x + w
    c.set_source_rgba(*GOLD3, 0.9 * a); c.set_line_width(2); c.move_to(ax, ay); c.line_to(ex, y + h / 2); c.stroke()
    glow(c, ax, ay, 30, GOLD3, 0.9 * a); c.arc(ax, ay, 7, 0, 6.2832); c.set_source_rgba(*IVORY2, a); c.fill()
    s = 0.94 + 0.06 * back(a); c.save(); c.translate(x + w / 2, y + h / 2); c.scale(s, s); c.translate(-x - w / 2, -y - h / 2)
    dcard(c, x, y, w, h, a, 20)
    if col: c.set_source_rgba(*col, a); rrect(c, x + 20, y + 22, 5, h - 44, 2.5); c.fill()
    serif(c, name, x + 40, y + (54 if sub else 52), 40, IVORY2, a, "l")
    if sub: small(c, sub, x + 40, y + 88, 17, GOLD2, a, "l", 3)
    c.restore()
    return (x, y, w, h)


def save2(c, k, y=980):
    """the one SAVE + SHARE box, in the v2 language"""
    if k <= 0: return
    a = clamp(k * 2); s = 0.9 + 0.1 * back(clamp(k))
    w, h = 520, 150
    c.save(); c.translate(W / 2, y); c.scale(s, s); c.translate(-W / 2, -y)
    dcard(c, W / 2 - w / 2, y - h / 2, w, h, a, 30)
    serif(c, "Save + Share", W / 2, y + 22, 72, GOLD3, a)
    c.restore()
