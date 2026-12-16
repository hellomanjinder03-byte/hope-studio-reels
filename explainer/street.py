"""Aman series in the street journey style (owner, 16 Dec 2026, after studying @tradewith_gopal "Day 1 of 30").

Aman (our own character from story.py, name printed on his tee) rides a scooter down one bright street; the camera
tracks sideways with parallax; every idea of the episode is a STATION along the street (a building, a board, a
stall) and short signboards pop up on the spoken word. Our own design: never their avatar, street or artwork.

Episode file: street_eps/<id>.py defines EP = {"title": ..., "stations": [...], "en": {...}, "hi": {...}}
python3 street.py <episode id> <en|hi> out.mp4   |  still: python3 street.py <id> <lang> still out.png t1 t2 ...
"""
import importlib, math, os, random, subprocess, sys, tempfile, zlib
import numpy as np
import cairocffi as cairo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import story as ST
import newsreel

W, H, FPS = 1080, 1920, 30
SP = 1150                       # distance between stations (world px)
GY = 1300                       # sidewalk line where Aman rides
INK = (0.13, 0.12, 0.17)
CREAM = (0.98, 0.95, 0.88)
GOLD = (0.89, 0.70, 0.20)
GREEN = (0.16, 0.72, 0.42)
RED = (0.90, 0.27, 0.30)
BLUE = (0.26, 0.48, 0.92)
PASTEL = [(0.98, 0.85, 0.72), (0.80, 0.88, 0.98), (0.98, 0.80, 0.84), (0.84, 0.94, 0.82), (0.94, 0.88, 0.98),
          (0.99, 0.93, 0.70)]
AWN = [(0.90, 0.30, 0.32), (0.24, 0.62, 0.44), (0.30, 0.46, 0.88), (0.92, 0.62, 0.20), (0.55, 0.38, 0.80)]


def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


def eob(x):  # ease out back: pop with a little overshoot
    x = max(0.0, min(1.0, x)); c1 = 1.70158
    return 1 + (c1 + 1) * (x - 1) ** 3 + c1 * (x - 1) ** 2


def seg(f, a, b):
    return max(0.0, min(1.0, (f - a) / (b - a)))


def rr(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()


def shape(c, col, lw=4, a=1.0):
    c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(lw); c.stroke()


def font(c, size, bold=True, anton=False):
    c.select_font_face("Anton" if anton else "Inter", cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_NORMAL if anton else (cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL))
    c.set_font_size(size)


def text(c, s, x, y, size, col=INK, a=1.0, anton=False, anchor="c", maxw=None):
    if a <= 0.01 or not s:
        return 0
    font(c, size, anton=anton)
    while maxw and c.text_extents(s)[4] > maxw and size > 14:
        size -= 2; font(c, size, anton=anton)
    w = c.text_extents(s)[4]
    tx = x - w / 2 if anchor == "c" else (x - w if anchor == "r" else x)
    c.move_to(tx, y); c.set_source_rgba(*col, a); c.show_text(s); c.new_path()
    return w


def sign(c, x, y, s, k, col=(1, 1, 1), fg=INK, size=34, post=True):
    """a signboard on a post, popping in with scale k (0..1+)"""
    if k <= 0.01:
        return
    font(c, size); w = c.text_extents(s)[4] + 44; h = size + 30
    c.save(); c.translate(x, y); c.scale(k, k)
    if post:
        c.rectangle(-5, 0, 10, 120); shape(c, (0.55, 0.45, 0.35), 3)
    rr(c, -w / 2, -h, w, h, 10); shape(c, col, 4)
    text(c, s, 0, -h / 2 + size * 0.36, size, fg)
    c.restore()


# ------------------------------------------------------------------ static layers (drawn once, scrolled)
def layer(width, draw):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, width, H)
    draw(cairo.Context(s), width)
    return s


def far_layer(c, width):
    c.translate(1200, 0)
    rnd = random.Random(5)
    x = -1300
    while x < width:
        w = rnd.randint(140, 260); h = rnd.randint(380, 760)
        rr(c, x, GY - 260 - h, w, h + 300, 8)
        c.set_source_rgba(0.72, 0.80, 0.90, 1); c.fill()
        for wy in range(int(GY - 220 - h), GY - 300, 60):
            for wx in range(x + 22, x + w - 30, 46):
                c.rectangle(wx, wy, 22, 30); c.set_source_rgba(0.85, 0.90, 0.97, 1); c.fill()
        x += w + rnd.randint(10, 60)


def shop_layer(c, width):
    c.translate(1200, 0)
    rnd = random.Random(9)
    x = -1400
    i = 0
    while x < width:
        w = rnd.randint(330, 430); h = rnd.randint(420, 560)
        top = GY - 40 - h
        col = PASTEL[i % len(PASTEL)]; awn = AWN[(i * 3) % len(AWN)]
        c.rectangle(x, top, w, h); shape(c, col, 4)
        c.rectangle(x - 8, top - 26, w + 16, 30); shape(c, tuple(v * 0.9 for v in col), 4)
        # windows upstairs
        for wx in range(x + 40, x + w - 80, 120):
            rr(c, wx, top + 40, 70, 90, 6); shape(c, (0.62, 0.78, 0.92), 3)
        # awning stripes
        ay = top + h - 250
        n = 7
        for k in range(n):
            c.move_to(x - 10 + k * (w + 20) / n, ay); c.line_to(x - 10 + (k + 1) * (w + 20) / n, ay)
            c.line_to(x - 10 + (k + 1) * (w + 20) / n, ay + 60); c.line_to(x - 10 + k * (w + 20) / n, ay + 60)
            c.close_path(); c.set_source_rgba(*(awn if k % 2 == 0 else (0.97, 0.95, 0.90)), 1); c.fill()
        c.rectangle(x - 10, ay, w + 20, 60); c.set_source_rgba(*INK, 1); c.set_line_width(4); c.stroke()
        # shop window with shelves
        c.rectangle(x + 30, ay + 80, w - 60, 150); shape(c, (0.30, 0.26, 0.30), 4)
        for sy in range(int(ay + 95), int(ay + 220), 34):
            for sx in range(x + 40, x + w - 50, 14):
                c.rectangle(sx, sy, 10, 24)
                c.set_source_rgba(*AWN[(sx + sy) % len(AWN)], 0.9); c.fill()
        # plant pot
        px = x + w - 30
        c.arc(px, GY - 70, 26, 0, 2 * math.pi); shape(c, (0.36, 0.66, 0.40), 3)
        c.rectangle(px - 18, GY - 52, 36, 34); shape(c, (0.82, 0.48, 0.30), 3)
        x += w + 12; i += 1


def ground_layer(c, width):
    c.translate(1200, 0)
    c.rectangle(-1200, GY - 20, width + 1200, 70); c.set_source_rgba(0.90, 0.88, 0.84, 1); c.fill()      # sidewalk
    for x in range(-1200, width, 90):
        c.move_to(x, GY - 20); c.line_to(x - 30, GY + 50); c.set_source_rgba(0, 0, 0, 0.08); c.set_line_width(3); c.stroke()
    for k, x in enumerate(range(-1200, width, 60)):                                           # kerb
        c.rectangle(x, GY + 50, 60, 34); c.set_source_rgba(*((0.15, 0.15, 0.17) if k % 2 else (0.98, 0.80, 0.15)), 1); c.fill()
    c.rectangle(-1200, GY + 84, width + 1200, H - GY); c.set_source_rgba(0.86, 0.82, 0.74, 1); c.fill()   # road
    for x in range(-1200, width, 260):
        c.rectangle(x, GY + 300, 140, 14); c.set_source_rgba(1, 1, 1, 0.9); c.fill()


def sky(c, T):
    g = cairo.LinearGradient(0, 0, 0, GY)
    g.add_color_stop_rgb(0, 0.55, 0.78, 0.98); g.add_color_stop_rgb(1, 0.86, 0.93, 0.99)
    c.set_source(g); c.paint()
    rnd = random.Random(2)
    for i in range(6):
        x = (rnd.random() * 1600 + T * (12 + 6 * i)) % 1600 - 260; y = 120 + rnd.random() * 420
        for dx, dy, r in ((0, 0, 46), (44, -14, 56), (96, 0, 44), (48, 16, 46)):
            c.arc(x + dx, y + dy, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.92); c.fill()


# ------------------------------------------------------------------ Aman on a scooter, name on his tee
def scooter(c, x, y, s, T, moving):
    u = s
    c.save(); c.new_path()
    for wx in (x - 110 * u, x + 120 * u):
        c.arc(wx, y - 34 * u, 34 * u, 0, 2 * math.pi); shape(c, (0.18, 0.18, 0.22), 4 * u)
        c.arc(wx, y - 34 * u, 13 * u, 0, 2 * math.pi); shape(c, (0.85, 0.85, 0.88), 3 * u)
        for k in range(3):
            a = T * (9 if moving else 0) + k * 2.1
            c.move_to(wx, y - 34 * u); c.line_to(wx + math.cos(a) * 30 * u, y - 34 * u + math.sin(a) * 30 * u)
            c.set_source_rgba(0.85, 0.85, 0.88, 1); c.set_line_width(3 * u); c.stroke()
    rr(c, x - 150 * u, y - 78 * u, 290 * u, 30 * u, 12 * u); shape(c, (0.90, 0.24, 0.32), 4 * u)
    c.move_to(x + 120 * u, y - 60 * u); c.line_to(x + 92 * u, y - 330 * u); c.set_source_rgba(*INK, 1)
    c.set_line_width(14 * u); c.stroke()
    c.move_to(x + 92 * u, y - 330 * u); c.line_to(x + 92 * u, y - 330 * u)
    c.set_source_rgba(0.90, 0.24, 0.32, 1); c.set_line_width(10 * u); c.stroke()
    c.move_to(x + 60 * u, y - 332 * u); c.line_to(x + 130 * u, y - 326 * u); c.set_source_rgba(*INK, 1)
    c.set_line_width(12 * u); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()


def react(c, x, y, kind, k, T):
    """little reaction pops above Aman's head: ? ! sweat spark"""
    if k <= 0.01:
        return
    c.save(); c.translate(x, y - 20 * math.sin(min(1, k) * math.pi / 2)); c.scale(k, k)
    if kind in ("?", "!"):
        c.arc(0, 0, 40, 0, 2 * math.pi); shape(c, (1, 1, 1) if kind == "?" else (0.98, 0.80, 0.15), 4)
        text(c, kind, 0, 20, 56, INK, anton=True)
    elif kind == "sweat":
        for dx, s_ in ((0, 1.0), (34, 0.7)):
            c.move_to(dx, -30 * s_); c.curve_to(dx - 18 * s_, 0, dx - 10 * s_, 20 * s_, dx, 20 * s_)
            c.curve_to(dx + 10 * s_, 20 * s_, dx + 18 * s_, 0, dx, -30 * s_)
            shape(c, (0.55, 0.82, 1.0), 3)
    elif kind == "spark":
        for k2 in range(4):
            a_ = k2 * math.pi / 2 + T * 2
            c.save(); c.rotate(a_); c.translate(46, 0)
            c.move_to(0, -14); c.line_to(5, 0); c.line_to(0, 14); c.line_to(-5, 0); c.close_path()
            shape(c, GOLD, 2.5); c.restore()
    c.restore()


def aman(c, x, y, s, T, pose="idle", expr="happy", moving=False, name="AMAN"):
    deck = 70 * s
    c.new_path()
    if moving or pose == "ride":
        scooter(c, x, y, s, T, moving)
    lean = -0.05 if moving else 0.0
    c.save(); c.translate(x, y - deck); c.rotate(lean)
    ST.aman(c, 0, 0, s * 0.92, pose=("idle" if pose == "ride" else pose), expr=expr, t=T)
    # name on the tee (owner: "print it on his t-shirt")
    u = s * 0.92
    top = -330 * u + math.sin(T * 2.2) * 4 * u
    rr(c, -62 * u, top + 26 * u, 124 * u, 96 * u, 10 * u); c.set_source_rgba(0.96, 0.95, 0.92, 1); c.fill()
    text(c, name, 0, top + 90 * u, 44 * u, (0.78, 0.55, 0.08))
    c.restore()


# ------------------------------------------------------------------ stations
def ball(c, x, y, r=24, a=1.0):
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); shape(c, GOLD, 4, a)
    c.arc(x - r * 0.3, y - r * 0.35, r * 0.28, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.6 * a); c.fill()


def tag(c, s, x, y, k, col=GOLD, fg=INK, size=28):
    if k <= 0.01:
        return
    font(c, size); w = c.text_extents(s)[4] + 26; h = size + 18
    c.save(); c.translate(x, y); c.scale(k, k)
    rr(c, -w / 2, -h / 2, w, h, h / 2); shape(c, col, 3)
    text(c, s, 0, size * 0.36, size, fg)
    c.restore()


def st_milestone(c, cx, f, T, P, L, ws):
    k = eob(seg(f, 0.02, 0.15))
    c.save(); c.translate(cx, GY - 20); c.scale(k, k)
    c.move_to(-110, 0); c.line_to(-110, -230); c.curve_to(-110, -330, 110, -330, 110, -230); c.line_to(110, 0)
    c.close_path(); shape(c, (0.97, 0.96, 0.92), 5)
    c.move_to(-110, -250); c.curve_to(-110, -330, 110, -330, 110, -250); c.line_to(110, -200); c.line_to(-110, -200)
    c.close_path(); shape(c, (0.98, 0.80, 0.15), 5)
    text(c, P.get("top", "DAY"), 0, -228, 40)
    text(c, P["big"], 0, -95, 110, anton=True)
    text(c, P.get("sub", ""), 0, -30, 34)
    c.restore()


def st_flag(c, cx, f, T, P, L, ws):
    k = ease(seg(f, 0.0, 0.25))
    px, py = cx, GY - 20
    c.rectangle(px - 6, py - 520 * k, 12, 520 * k); shape(c, (0.55, 0.45, 0.35), 3)
    if k > 0.9:
        c.move_to(px + 6, py - 510)
        for i in range(21):
            xx = px + 6 + i * 18; yy = py - 510 + math.sin(T * 5 - i * 0.5) * 10
            c.line_to(xx, yy)
        for i in range(20, -1, -1):
            xx = px + 6 + i * 18; yy = py - 380 + math.sin(T * 5 - i * 0.5) * 10
            c.line_to(xx, yy)
        c.close_path(); shape(c, RED, 4)
        text(c, P["l1"], px + 186, py - 450 + math.sin(T * 5 - 5) * 10, 40, (1, 1, 1), maxw=330)
        text(c, P["l2"], px + 186, py - 404 + math.sin(T * 5 - 5) * 10, 26, (1, 1, 1), maxw=330)


def mini_chart(c, x0, y0, w, h, closes, n_show, col_up=GREEN, col_dn=RED, cw=None):
    lo, hi = min(min(cl) for cl in closes), max(max(cl) for cl in closes)
    def Y(v):
        return y0 + h - (v - lo) / (hi - lo + 1e-9) * h
    cw = cw or w / (len(closes) + 1) * 0.6
    pts = []
    for i, (o, hh, ll, cl) in enumerate(closes[:n_show]):
        x = x0 + (i + 0.8) * w / (len(closes) + 1)
        up = cl >= o
        c.move_to(x, Y(hh)); c.line_to(x, Y(ll)); c.set_source_rgba(*INK, 1); c.set_line_width(3); c.stroke()
        c.rectangle(x - cw / 2, Y(max(o, cl)), cw, max(3, abs(Y(o) - Y(cl)))); shape(c, col_up if up else col_dn, 2.5)
        pts.append((x, Y(cl)))
    return Y, pts


def candles_from(path, seed=1):
    rnd = random.Random(seed); out = []; p = path[0]
    for tgt in path[1:]:
        o = p; cl = tgt
        hh = max(o, cl) + rnd.random() * 0.4; ll = min(o, cl) - rnd.random() * 0.4
        out.append((o, hh, ll, cl)); p = cl
    return out


def st_board(c, cx, f, T, P, L, ws):
    """billboard on legs with a chart drawing itself"""
    k = eob(seg(f, 0.0, 0.15))
    bw, bh = 580, 420
    x0, y0 = cx - bw / 2, GY - 120 - bh
    c.save(); c.translate(cx, GY - 20); c.scale(k, k); c.translate(-cx, -(GY - 20))
    for lx in (x0 + 90, x0 + bw - 90):
        c.rectangle(lx - 8, y0 + bh, 16, 120); shape(c, (0.35, 0.35, 0.40), 3)
    rr(c, x0, y0, bw, bh, 14); shape(c, (0.20, 0.20, 0.25), 5)
    rr(c, x0 + 16, y0 + 16, bw - 32, bh - 32, 8); shape(c, (0.99, 0.99, 0.98), 2)
    cs = candles_from(P["path"], P.get("seed", 1))
    n = max(1, int(len(cs) * ease(seg(f, 0.08, P.get("draw_to", 0.7)))))
    Y, pts = mini_chart(c, x0 + 40, y0 + 50, bw - 80, bh - 110, cs, n)
    for tg in P.get("tags", []):
        i = tg["i"]
        if i < n:
            kk = eob(seg(f, ws(tg.get("on"), tg.get("at", 0.5)), ws(tg.get("on"), tg.get("at", 0.5)) + 0.06))
            x, y = pts[i]
            tag(c, tg["t"], x, y + (-46 if tg.get("up", True) else 46), kk, col=tg.get("col", GOLD), size=24)
    if P.get("cross"):
        kx = eob(seg(f, ws(P["cross"], 0.75), ws(P["cross"], 0.75) + 0.08))
        if kx > 0.01:
            c.save(); c.translate(cx + 180, y0 + 120); c.scale(kx, kx)
            c.set_source_rgba(*RED, 1); c.set_line_width(18); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(-50, -50); c.line_to(50, 50); c.move_to(50, -50); c.line_to(-50, 50); c.stroke()
            c.restore()
    text(c, P.get("label", "GOLD  H1"), x0 + 34, y0 + 46, 22, (0.45, 0.45, 0.5), anchor="l")
    c.restore()


def st_stairs(c, cx, f, T, P, L, ws):
    """a staircase building; a gold price ball bounces along it, tags pop on the spoken words"""
    up = P.get("dir", "up") == "up"
    n = 4; sw, sh = 140, 110
    k = ease(seg(f, 0.0, 0.18))
    x0 = cx - n * sw / 2
    base = GY - 20
    for i in range(n):
        hgt = (i + 1) * sh if up else (n - i) * sh
        hgt *= k
        c.rectangle(x0 + i * sw, base - hgt, sw, hgt); shape(c, PASTEL[(i + 2) % len(PASTEL)], 4)
    if P.get("broken"):
        # the last step cracks and drops
        q = ease(seg(f, ws(P["broken"], 0.5), ws(P["broken"], 0.5) + 0.12))
        if q > 0:
            i = 1; hgt = (i + 1) * sh
            c.rectangle(x0 + i * sw + 2, base - hgt - 2, sw - 4, 40); c.set_source_rgba(0.98, 0.96, 0.92, 1); c.fill()
            c.save(); c.translate(x0 + i * sw + sw / 2, base - hgt + 20 + 260 * q * q); c.rotate(0.6 * q)
            c.rectangle(-sw / 2, -20, sw, 40); shape(c, RED, 4); c.restore()
    # zigzag path: peaks and dips per step
    pts = []
    for i in range(n):
        top = base - ((i + 1) * sh if up else (n - i) * sh) * k
        pts.append((x0 + i * sw + sw * 0.25, top - 10))        # dip on the step
        pts.append((x0 + i * sw + sw * 0.75, top - 10 - 150))  # peak above it
    prog = ease(seg(f, 0.15, 0.85))
    m = prog * (len(pts) - 1)
    j = int(min(m, len(pts) - 2)); fr = m - j
    if k > 0.95:
        c.move_to(*pts[0])
        for p in pts[1:j + 1]:
            c.line_to(*p)
        bx = pts[j][0] + (pts[j + 1][0] - pts[j][0]) * fr; by = pts[j][1] + (pts[j + 1][1] - pts[j][1]) * fr
        c.line_to(bx, by)
        c.set_source_rgba(*INK, 0.5); c.set_line_width(5); c.set_dash([14, 10]); c.stroke(); c.set_dash([])
        ball(c, bx, by - 24)
        for idx, p in enumerate(pts[:j + 1]):
            peak = idx % 2 == 1
            lab = (P["peak"] if peak else P["dip"])
            if idx == 0:
                continue
            kk = eob(seg(f, 0.15 + 0.7 * idx / (len(pts) - 1), 0.15 + 0.7 * idx / (len(pts) - 1) + 0.05))
            tag(c, lab, p[0], p[1] + (-56 if peak else 44), kk, col=(GREEN if up else RED) if peak else (1, 1, 1),
                fg=(1, 1, 1) if peak else INK, size=30)


def st_range(c, cx, f, T, P, L, ws):
    k = ease(seg(f, 0.0, 0.18))
    x0, x1 = cx - 270, cx + 270
    top, bot = GY - 520, GY - 170
    for y, lab in ((top, P["top"]), (bot, P["bot"])):
        c.rectangle(x0, y - 8, (x1 - x0) * k, 16); shape(c, (0.55, 0.45, 0.35), 3)
        for px in range(int(x0), int(x0 + (x1 - x0) * k), 100):
            c.rectangle(px - 6, y, 12, 40 if y == top else 150); shape(c, (0.55, 0.45, 0.35), 3)
        tag(c, lab, x1 + 10, y, eob(seg(f, 0.15, 0.25)), col=(1, 1, 1), size=24)
    if k > 0.95:
        ph = (T * 0.9) % 2
        bx = x0 + 40 + (x1 - x0 - 80) * ((T * 0.18) % 1)
        tri = abs(ph - 1)
        by = bot - 34 - (bot - top - 68) * (1 - tri)
        ball(c, bx, by)


def st_kiosk(c, cx, f, T, P, L, ws):
    k = eob(seg(f, 0.0, 0.12))
    c.save(); c.translate(cx, GY - 20); c.scale(k, k); c.translate(-cx, -(GY - 20))
    x0 = cx - 300
    c.rectangle(x0, GY - 360, 600, 340); shape(c, (0.97, 0.90, 0.78), 5)
    for kk in range(8):
        c.move_to(x0 - 20 + kk * 85, GY - 420); c.line_to(x0 - 20 + (kk + 1) * 85, GY - 420)
        c.line_to(x0 - 20 + (kk + 1) * 85, GY - 360); c.line_to(x0 - 20 + kk * 85, GY - 360); c.close_path()
        c.set_source_rgba(*(GOLD if kk % 2 == 0 else (1, 1, 1)), 1); c.fill()
    c.rectangle(x0 - 20, GY - 420, 680, 60); c.set_source_rgba(*INK, 1); c.set_line_width(5); c.stroke()
    rr(c, cx - 150, GY - 520, 300, 80, 12); shape(c, (1, 1, 1), 4)
    text(c, P["title"], cx, GY - 466, 40, maxw=270)
    c.restore()
    for i, item in enumerate(P["items"]):
        kk = eob(seg(f, ws(item.get("on"), 0.2 + 0.25 * i), ws(item.get("on"), 0.2 + 0.25 * i) + 0.06))
        if kk <= 0.01:
            continue
        y = GY - 320 + i * 96
        c.save(); c.translate(cx, y + 34); c.scale(kk, kk); c.translate(-cx, -(y + 34))
        rr(c, x0 + 26, y, 588, 76, 14); shape(c, (1, 1, 1), 4)
        c.arc(x0 + 70, y + 38, 24, 0, 2 * math.pi); shape(c, GOLD, 3)
        text(c, str(i + 1), x0 + 70, y + 48, 28)
        text(c, item["t"], x0 + 106, y + 50, 34, anchor="l", maxw=490)
        c.restore()


def st_end(c, cx, f, T, P, L, ws):
    st_milestone(c, cx - 160, f, T, {"top": P.get("top", "DAY"), "big": P["big"], "sub": P.get("sub", "")}, L, ws)
    k = eob(seg(f, 0.35, 0.45))
    if k > 0.01:
        press = 1 - 0.08 * max(0.0, math.sin((f - 0.6) * 18)) * (f > 0.6) * (f < 0.75)
        c.save(); c.translate(cx + 140, GY - 300); c.scale(k * press, k * press)
        font(c, 38); bw = c.text_extents(P.get("btn", "FOLLOW"))[4] + 70
        rr(c, -bw / 2, -46, bw, 92, 46); shape(c, BLUE, 4)
        text(c, P.get("btn", "FOLLOW"), 0, 14, 38, (1, 1, 1))
        c.restore()
    kq = eob(seg(f, 0.15, 0.25))
    if kq > 0.01 and P.get("q"):
        c.save(); c.translate(cx + 150, GY - 560); c.scale(kq, kq)
        font(c, 30); w = min(560, c.text_extents(P["q"])[4] + 60)
        rr(c, -w / 2, -50, w, 100, 24); shape(c, (1, 1, 1), 4)
        c.move_to(-30, 50); c.line_to(-60, 90); c.line_to(0, 50); c.close_path(); shape(c, (1, 1, 1), 4)
        rr(c, -w / 2 + 3, -47, w - 6, 94, 22); c.set_source_rgba(1, 1, 1, 1); c.fill()
        text(c, P["q"], 0, 10, 30, maxw=w - 40)
        c.restore()


STATIONS = {"milestone": st_milestone, "flag": st_flag, "board": st_board, "stairs": st_stairs, "range": st_range,
            "kiosk": st_kiosk, "end": st_end}


# ------------------------------------------------------------------ render
def word_times(line, dur):
    ws = line.split(); wt = [len(w) + 2.5 for w in ws]; tot = sum(wt)
    t, out = 0.0, []
    for w, k in zip(ws, wt):
        out.append((t, w)); t += dur * 0.97 * k / tot
    return out


def voice_files(ep, lang):
    fs, ds = [], []
    i = 0
    while True:
        p = os.path.join(HERE, "media", "gold_voice", f"{ep}_{lang}_{i}.mp3")
        if not os.path.exists(p):
            break
        out = subprocess.run([newsreel.ffmpeg(), "-i", p], capture_output=True, text=True).stderr
        hms = out.split("Duration: ")[1].split(",")[0].split(":")
        fs.append(p); ds.append(float(hms[0]) * 3600 + float(hms[1]) * 60 + float(hms[2])); i += 1
    return fs, ds


def render(ep_id, lang, out, still=None):
    EP = importlib.import_module(f"street_eps.{ep_id}").EP
    L = EP[lang]
    beats = EP["beats"]
    fs, ds = voice_files(ep_id, lang)
    assert len(ds) == len(beats), (len(ds), len(beats))
    gap = 0.55   # breathing room between lines (owner: narration felt rushed)
    starts, tt = [], 0.15
    for d in ds:
        starts.append(tt); tt += d + gap
    total = tt + 0.7
    caps = L["cap"]
    words = [word_times(l, d) for l, d in zip(caps, ds)]
    # station x for each beat (beats can share a station with "same": True)
    sx, cur = [], 0
    for i, b in enumerate(beats):
        if i > 0 and not b.get("same"):
            cur += SP
        sx.append(cur)
    width = sx[-1] + 2400
    FAR = layer(int(width * 0.3) + 2400, far_layer)
    SHOP = layer(int(width * 0.6) + 2400, shop_layer)
    GROUND = layer(width + 2400, ground_layer)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)

    def draw_at(T):
        b = max(0, sum(1 for s in starts if s <= T) - 1)
        tl = T - starts[b]; D = ds[b] + gap
        f = max(0.0, min(1.0, tl / D))
        bt = beats[b]
        # Aman rides from the last station to this one at the start of each beat
        prev = sx[b - 1] if b > 0 else sx[0] - 500
        ride = ease(seg(tl, 0.0, 1.1)) if sx[b] != prev else 1.0
        ax = prev + (sx[b] - prev) * ride
        moving = 0.02 < ride < 0.98
        camx = ax + 320 + 40 * math.sin(T * 0.35)   # the camera never stops: a slow sway on top of the ride
        # CLOSE-UP CAMERA (owner, 16 Dec: "Aman can be better", bigger and more acting): at the big moments the
        # shot opens tight on Aman's face, holds, then pulls back to the station.
        zc = 1.0
        if "close" in bt:
            t0 = bt["close"] * D
            q = ease(seg(tl, t0 + 0.65, t0 + 1.35)) if tl >= t0 else 1.0
            zc = 1.0 + 1.1 * (1 - q) if tl >= t0 else 1.0
        hx, hy = (ax - 20) - camx + 540 + 25, GY + 20 - 0.95 * 470
        c.save()
        if zc > 1.001:
            k_ = (zc - 1) / 1.1
            c.translate(540, 900); c.scale(zc, zc); c.translate(-(540 + (hx - 540) * k_), -(900 + (hy - 900) * k_))
        sky(c, T)
        for surf_l, par in ((FAR, 0.3), (SHOP, 0.6), (GROUND, 1.0)):
            c.save(); c.set_source_surface(surf_l, -1200 - camx * par + 540, 0)
            c.paint(); c.restore()

        def wsec(word, default):
            """fraction of the beat when `word` is spoken (falls back to default)"""
            if word:
                for t0, w in words[b]:
                    if w.lower().strip(".,?!").startswith(word.lower()):
                        return t0 / D
            return default
        # CLEAN EXPLAIN BACKDROP (owner, 16 Dec: the busy street made the stairs and their tags hard to read).
        # While a stairs/range/kiosk station explains, the street fades back and the station sits on a plain panel.
        focus = bt["st"] in ("stairs", "range", "kiosk")
        fk = ease(seg(tl, 0.9, 1.4)) * (1 - ease(seg(f, 0.97, 1.0))) if focus else 0.0
        if fk > 0:
            c.set_source_rgba(0.97, 0.96, 0.93, 0.55 * fk); c.paint()
        c.save(); c.translate(540 - camx, 0)
        if fk > 0:
            px = sx[b] + 400 + bt.get("dx", 0)
            rr(c, px - 330, GY - 705, 660, 690, 28)
            c.set_source_rgba(0.995, 0.99, 0.975, 0.97 * fk); c.fill_preserve()
            c.set_source_rgba(*INK, 0.85 * fk); c.set_line_width(5); c.stroke()
            # faint grid like the chart board, so it reads as a teaching board
            c.save(); rr(c, px - 326, GY - 701, 652, 682, 26); c.clip()
            for gx in range(int(px - 320), int(px + 330), 60):
                c.move_to(gx, GY - 760); c.line_to(gx, GY - 15)
            for gy in range(int(GY - 760), int(GY - 15), 60):
                c.move_to(px - 330, gy); c.line_to(px + 330, gy)
            c.set_source_rgba(0.2, 0.3, 0.5, 0.07 * fk); c.set_line_width(2); c.stroke(); c.restore()
        st = STATIONS[bt["st"]]
        st(c, sx[b] + 400 + bt.get("dx", 0), f, T, bt.get("p", {}) | L.get("p", {}).get(str(b), {}), L, wsec)
        for sg in bt.get("signs", []):
            on = sg.get("on"); on = on.get(lang) if isinstance(on, dict) else on
            kk = eob(seg(f, wsec(on, sg.get("at", 0.3)), wsec(on, sg.get("at", 0.3)) + 0.06))
            txt_ = L.get("signs", {}).get(sg["id"], sg["id"])
            sign(c, sx[b] + 400 + sg["x"], GY - 20 - sg.get("h", 120) - 120 + 120, txt_, kk, col=sg.get("col", (1, 1, 1)),
                 fg=sg.get("fg", INK), size=sg.get("size", 32))
        pose, expr = bt.get("pose", "idle"), bt.get("expr", "happy")
        for fr0, p_, e_ in bt.get("acts", []):      # acting: pose and face change through the beat
            if f >= fr0:
                pose, expr = p_, e_
        if moving:
            pose = "idle"
        AS = 0.95
        aman(c, ax - 20, GY + 20, AS, T, pose=pose, expr=expr, moving=moving or True)
        for fr0, kind in bt.get("sym", []):
            kk = eob(seg(f, fr0, fr0 + 0.06)) * (1 - seg(f, fr0 + 0.35, fr0 + 0.42))
            react(c, ax - 20 + 150 * AS, GY + 20 - 70 * AS - 430 * AS, kind, kk, T)
        c.restore()
        c.restore()   # end of close-up camera
        # payoff hook headline on frame 1 (owner rule), held through the save beat
        if b <= 1 and L.get("hook"):
            ha = 1.0 if b == 0 else 1 - ease(seg(f, 0.8, 1.0))
            for k2, (ln, col) in enumerate(zip(L["hook"], ((1, 1, 1), (1.0, 0.85, 0.25)))):
                font(c, 92, anton=True); sz = 92
                while c.text_extents(ln)[4] > 940:
                    sz -= 4; font(c, sz, anton=True)
                w = c.text_extents(ln)[4]
                rr(c, 540 - w / 2 - 22, 214 + k2 * 112, w + 44, 104, 16); c.set_source_rgba(*INK, 0.88 * ha); c.fill()
                text(c, ln, 540, 300 + k2 * 112, sz, col, ha, anton=True)
        # caption: phrase of up to 5 words, current word highlighted
        cur = 0
        for i, (t0, w) in enumerate(words[b]):
            if tl >= t0:
                cur = i
        if tl < ds[b] + 0.1:
            s0 = (cur // 5) * 5
            chunk = words[b][s0:s0 + 5]
            font(c, 46)
            full = " ".join(w for _, w in chunk); tw = c.text_extents(full)[4]
            y = 560
            rr(c, 540 - tw / 2 - 26, y - 50, tw + 52, 70, 16); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
            x = 540 - tw / 2
            for i, (t0, w) in enumerate(chunk):
                ww = c.text_extents(w + " ")[4]
                c.move_to(x, y); c.set_source_rgba(*((0.85, 0.52, 0.05) if s0 + i == cur else INK), 1); c.show_text(w); c.new_path()
                x += ww
        # handle + series badge
        text(c, L.get("handle", ""), 540, 1385, 24, (0.35, 0.33, 0.38), 0.8)
        surf.flush()
        return np.ndarray((H, W, 4), np.uint8, buffer=surf.get_data())

    if still is not None:
        return [draw_at(T).copy() for T in still]
    tmp = tempfile.mkdtemp(); vid = f"{tmp}/v.mp4"; FF = newsreel.ffmpeg()
    pr = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                           "-pix_fmt", "yuv420p", vid], stdin=subprocess.PIPE)
    for fi in range(int(total * FPS)):
        pr.stdin.write(draw_at(fi / FPS).tobytes())
    pr.stdin.close(); pr.wait()
    import soundfile as sf
    sr = 44100; mix = np.zeros(int(total * sr) + sr)
    for s0, fp in zip(starts, fs):
        w = f"{tmp}/a.wav"
        subprocess.run([FF, "-y", "-loglevel", "error", "-i", fp, "-ar", str(sr), "-ac", "1", w])
        a, _ = sf.read(w, dtype="float32"); i0 = int(s0 * sr); mix[i0:i0 + len(a)] += a[: len(mix) - i0]
    vp = f"{tmp}/voice.wav"; sf.write(vp, mix[: int(total * sr)] / max(1e-6, np.abs(mix).max()) * 0.95, sr)
    mdir = os.path.join(HERE, "media", "music"); tracks = sorted(x for x in os.listdir(mdir) if x.endswith(".mp3"))
    trk = os.path.join(mdir, tracks[zlib.crc32((ep_id + lang).encode()) % len(tracks)])
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", vid, "-i", vp, "-stream_loop", "-1", "-i", trk, "-filter_complex",
                    f"[1:a]aresample=44100,asplit=2[v][sc];[2:a]aresample=44100,volume=0.14,afade=t=out:st={total - 1:.2f}:d=1[m0];"
                    f"[m0][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[m];"
                    f"[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}",
                    "-movflags", "+faststart", out], check=True)
    print("REEL", out, round(total, 1), "s, music", os.path.basename(trk))


if __name__ == "__main__":
    ep, lang = sys.argv[1], sys.argv[2]
    if sys.argv[3] == "still":
        import cv2
        Ts = [float(x) for x in sys.argv[5:]]
        ims = render(ep, lang, None, still=Ts)
        cv2.imwrite(sys.argv[4], np.hstack([cv2.resize(i[..., :3], (360, 640)) for i in ims]))
    else:
        render(ep, lang, sys.argv[3])
