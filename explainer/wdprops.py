"""Illustrated props for World Decoded maps (owner 17 Dec 2026 14:03: "the animations lack details ... show soldier
mock ups on the border ... the viewer can see or read something even when the narrator is not saying it").

A map step may carry "props": [ {...}, ... ]; each prop pops in when the step fires and keeps a small idle animation.
Common keys: "kind", "at": [lon, lat] or "path": [[lon, lat], ...] (movers walk/fly along it, looping),
"n" (how many, in a row), "col" ("blue", "red", "gold", "green", "slate", "ink", or [r, g, b] 0..1),
"s" (scale, 1 = about 64 px tall figures), "label" (small dark chip under the prop), "dx"/"dy" offsets in px,
"face" (1 right, -1 left), "speed" (path loops per second), "delay" (s after the step).
Kinds: soldier, un (blue helmet), prisoner (walks with a bag), crowd, tank, jet, ship, bus, truck, blast, fence (along
"path"), flag ("stripes": [[r,g,b], ...]), building, tent, doc (treaty paper), handshake, money, barrel, plane
(airliner), missile (along path), counter ("text" grows with the step, e.g. "1,702"), clock,
phone (a feed that scrolls up forever with an autoplay icon; "stop": true freezes it with a red bar, "night": true
dims it with a moon), euro (stack of euro notes).
Comp level: "ticker": ["fact one", "fact two", ...] scrolls a news ticker at the bottom of the map box.
"""
import math
import cairocffi as cairo

PAL = {"blue": (0.17, 0.42, 0.95), "red": (0.89, 0.22, 0.27), "gold": (0.95, 0.70, 0.12), "green": (0.18, 0.62, 0.36),
       "slate": (0.42, 0.47, 0.58), "ink": (0.12, 0.12, 0.16), "white": (0.97, 0.97, 0.97), "olive": (0.36, 0.42, 0.22),
       "sand": (0.80, 0.70, 0.48)}
INK = (0.10, 0.10, 0.13)
SKIN = (0.86, 0.66, 0.50)


def col_of(c, default="olive"):
    if isinstance(c, (list, tuple)):
        return tuple(c)
    return PAL.get(c or default, PAL[default])


def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


def eob(x):
    x = max(0.0, min(1.0, x)); c1 = 1.9
    return 1 + (c1 + 1) * (x - 1) ** 3 + c1 * (x - 1) ** 2


def rr(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def fs(c, rgb, a=1.0, lw=2.4):
    """fill with rgb, outline in ink"""
    c.set_source_rgba(*rgb, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(lw); c.stroke()


def chip(c, s, x, y, a=1.0, size=20, bg=INK, fg=(1, 1, 1)):
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    e = c.text_extents(s); w, h = e[4] + 20, size * 1.6
    rr(c, x - w / 2, y - h / 2, w, h, h / 2); c.set_source_rgba(*bg, 0.92 * a); c.fill()
    c.move_to(x - e[4] / 2 - e[0], y + size * 0.36); c.set_source_rgba(*fg, a); c.show_text(s); c.new_path()


# ------------------------------------------------------------------ figures
def figure(c, x, y, s, col, T, walk=0.0, face=1, helmet=True, helm_col=None, rifle=False, bag=False, arms_up=False,
           a=1.0, ph=0.0):
    """a small person, feet at (x, y), about 64 px tall at s = 1"""
    c.save(); c.translate(x, y); c.scale(s * face, s)
    sw = math.sin(T * 9 + ph) * 0.5 * walk
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k, sgn in ((0, 1), (1, -1)):   # legs
        c.move_to(0, -26); c.line_to(10 * math.sin(sgn * sw), 0)
        c.set_source_rgba(*INK, a); c.set_line_width(9); c.stroke()
        c.move_to(0, -26); c.line_to(10 * math.sin(sgn * sw), 0)
        c.set_source_rgba(*[v * 0.7 for v in col], a); c.set_line_width(6); c.stroke()
    rr(c, -10, -50, 20, 28, 7); fs(c, col, a, 2.2)   # torso
    # arms
    if arms_up:
        c.move_to(-7, -44); c.line_to(-13, -64); c.move_to(7, -44); c.line_to(13, -64)
    else:
        c.move_to(0, -44); c.line_to(9 * math.sin(-sw) + 4, -28)
    c.set_source_rgba(*INK, a); c.set_line_width(8); c.stroke()
    if arms_up:
        c.move_to(-7, -44); c.line_to(-13, -64); c.move_to(7, -44); c.line_to(13, -64)
    else:
        c.move_to(0, -44); c.line_to(9 * math.sin(-sw) + 4, -28)
    c.set_source_rgba(*col, a); c.set_line_width(5); c.stroke()
    if rifle:
        c.move_to(-4, -30); c.line_to(18, -52); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    if bag:
        rr(c, 8, -34, 13, 15, 3); fs(c, (0.62, 0.48, 0.30), a, 1.8)
    c.arc(0, -58, 8.5, 0, 2 * math.pi); fs(c, SKIN, a, 2)   # head
    if helmet:
        c.arc(0, -59, 10.5, math.pi, 2 * math.pi); c.close_path(); fs(c, helm_col or [v * 0.85 for v in col], a, 2)
        c.move_to(-12, -59); c.line_to(12, -59); c.set_source_rgba(*INK, a); c.set_line_width(2.5); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    c.restore()


def tank(c, x, y, s, col, T, face=1, a=1.0, fire=False):
    c.save(); c.translate(x, y); c.scale(s * face, s)
    rr(c, -42, -18, 84, 18, 9); fs(c, (0.25, 0.25, 0.25), a)
    for i in range(5):
        c.arc(-32 + i * 16, -9, 5, 0, 2 * math.pi); c.set_source_rgba(0.6, 0.6, 0.6, a); c.fill()
    rr(c, -38, -34, 76, 18, 6); fs(c, col, a)
    rr(c, -16, -48, 34, 16, 7); fs(c, [v * 0.85 for v in col], a)
    c.rectangle(16, -44, 40, 6); fs(c, [v * 0.7 for v in col], a, 1.8)
    if fire and (T * 1.3) % 1 < 0.18:
        c.arc(62, -41, 10, 0, 2 * math.pi); c.set_source_rgba(1, 0.75, 0.2, a); c.fill()
    c.restore()


def jet(c, x, y, s, col, ang, a=1.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.move_to(34, 0); c.line_to(-26, -7); c.line_to(-30, 0); c.line_to(-26, 7); c.close_path(); fs(c, col, a, 2)
    c.move_to(2, -3); c.line_to(-14, -26); c.line_to(-20, -26); c.line_to(-10, -3); c.close_path(); fs(c, col, a, 1.8)
    c.move_to(2, 3); c.line_to(-14, 26); c.line_to(-20, 26); c.line_to(-10, 3); c.close_path(); fs(c, col, a, 1.8)
    c.move_to(-22, -3); c.line_to(-32, -14); c.line_to(-34, -3); c.close_path(); fs(c, col, a, 1.5)
    c.restore()


def airliner(c, x, y, s, ang, a=1.0):
    jet(c, x, y, s * 1.2, (0.95, 0.95, 0.97), ang, a)


def ship(c, x, y, s, col, T, face=1, a=1.0):
    bob = math.sin(T * 2.2) * 3
    c.save(); c.translate(x, y + bob); c.scale(s * face, s)
    c.move_to(-48, -14); c.line_to(48, -14); c.line_to(36, 4); c.line_to(-40, 4); c.close_path(); fs(c, col, a)
    rr(c, -24, -32, 36, 18, 3); fs(c, (0.92, 0.92, 0.92), a, 2)
    rr(c, -6, -46, 12, 14, 2); fs(c, (0.3, 0.3, 0.35), a, 1.8)
    for i in range(4):
        rr(c, -36 + i * 18, -26, 12, 12, 2); fs(c, [(0.9, 0.3, 0.2), (0.2, 0.5, 0.9), (0.95, 0.75, 0.2), (0.3, 0.7, 0.4)][i], a, 1.4)
    c.restore()


def bus(c, x, y, s, col, T, face=1, a=1.0):
    c.save(); c.translate(x, y); c.scale(s * face, s)
    rr(c, -46, -40, 92, 32, 8); fs(c, col, a)
    for i in range(5):
        rr(c, -38 + i * 16, -34, 11, 11, 2); fs(c, (0.75, 0.88, 1.0), a, 1.4)
    for wx in (-28, 28):
        c.arc(wx, -8, 8, 0, 2 * math.pi); fs(c, (0.2, 0.2, 0.22), a, 1.8)
    c.restore()


def truck(c, x, y, s, col, T, face=1, a=1.0):
    c.save(); c.translate(x, y); c.scale(s * face, s)
    rr(c, -46, -42, 62, 34, 5); fs(c, col, a)
    rr(c, 16, -34, 28, 26, 6); fs(c, [v * 0.85 for v in col], a)
    rr(c, 26, -30, 12, 10, 2); fs(c, (0.75, 0.88, 1.0), a, 1.4)
    for wx in (-30, 28):
        c.arc(wx, -8, 8, 0, 2 * math.pi); fs(c, (0.2, 0.2, 0.22), a, 1.8)
    c.restore()


def blast(c, x, y, s, T, a=1.0, seed=0):
    ph = (T * 1.4 + seed * 0.37) % 1.0
    r = (24 + 18 * ph) * s
    c.save(); c.translate(x, y)
    for i in range(3):   # smoke
        c.arc((-14 + i * 14) * s, -r - (10 + 20 * ph) * s, (14 + 6 * ph) * s, 0, 2 * math.pi)
        c.set_source_rgba(0.35, 0.35, 0.38, 0.6 * (1 - ph) * a); c.fill()
    n = 12
    c.move_to(r, 0)
    for i in range(1, n * 2 + 1):
        ang = math.pi * i / n; rad = r if i % 2 == 0 else r * 0.55
        c.line_to(rad * math.cos(ang), rad * math.sin(ang))
    c.close_path(); c.set_source_rgba(1.0, 0.55, 0.12, 0.95 * a); c.fill()
    c.arc(0, 0, r * 0.42, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.9, 0.4, a); c.fill()
    c.restore()


def flag(c, x, y, s, stripes, T, a=1.0, vertical=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, 0); c.line_to(0, -70); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    n = len(stripes)
    for i, col in enumerate(stripes):
        c.new_path()
        for j in range(13):
            u = j / 12
            wave = 3 * math.sin(T * 5 + u * 5) * u
            if vertical:
                yy0 = -70 + wave; xx = u * 48
            xx = u * 48; yy0 = -70 + i * 30 / n + wave
            if j == 0:
                c.move_to(xx, yy0)
            else:
                c.line_to(xx, yy0)
        for j in range(12, -1, -1):
            u = j / 12; wave = 3 * math.sin(T * 5 + u * 5) * u
            c.line_to(u * 48, -70 + (i + 1) * 30 / n + wave)
        c.close_path(); c.set_source_rgba(*col, a); c.fill()
    c.rectangle(0, -70, 48, 30); c.set_source_rgba(*INK, a); c.set_line_width(1.5); c.stroke()
    c.restore()


def building(c, x, y, s, col, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -30, -60, 60, 60, 3); fs(c, col, a)
    for i in range(3):
        for j in range(3):
            c.rectangle(-22 + i * 16, -52 + j * 16, 10, 10); c.set_source_rgba(0.8, 0.9, 1.0, a); c.fill()
    c.restore()


def tent(c, x, y, s, col, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-34, 0); c.line_to(0, -40); c.line_to(34, 0); c.close_path(); fs(c, col, a)
    c.move_to(-6, 0); c.line_to(0, -22); c.line_to(6, 0); c.close_path(); fs(c, INK, a, 1)
    c.restore()


def doc(c, x, y, s, T, a=1.0, seal=(0.85, 0.2, 0.25)):
    c.save(); c.translate(x, y); c.rotate(0.06 * math.sin(T * 1.5)); c.scale(s, s)
    rr(c, -26, -68, 52, 66, 4); fs(c, (0.98, 0.97, 0.92), a)
    for i in range(5):
        c.rectangle(-18, -58 + i * 9, 36 - (i % 2) * 10, 3); c.set_source_rgba(0.6, 0.6, 0.6, a); c.fill()
    c.arc(12, -14, 9, 0, 2 * math.pi); fs(c, seal, a, 1.5)
    c.restore()


def handshake(c, x, y, s, T, a=1.0, cl=(0.17, 0.42, 0.95), cr=(0.89, 0.22, 0.27)):
    q = math.sin(T * 6) * 3
    c.save(); c.translate(x, y + q); c.scale(s, s)
    for sgn, col in ((-1, cl), (1, cr)):
        rr(c, sgn * 46 - 14, -40, 28, 18, 6); fs(c, col, a)
        rr(c, sgn * 14 - 12, -42, 24, 22, 9); fs(c, SKIN, a)
    c.restore()


def money(c, x, y, s, T, a=1.0, sym="$"):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(4):
        rr(c, -28, -14 - i * 7, 56, 26, 3); fs(c, (0.45, 0.72, 0.42), a, 1.6)
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(18)
    c.move_to(-6, -27); c.set_source_rgba(1, 1, 1, a); c.show_text(sym); c.new_path()
    c.restore()


def barrel(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -16, -44, 32, 44, 5); fs(c, (0.15, 0.15, 0.18), a)
    for yy in (-32, -14):
        c.move_to(-16, yy); c.line_to(16, yy); c.set_source_rgba(0.6, 0.6, 0.6, a); c.set_line_width(2); c.stroke()
    c.restore()


def missile(c, x, y, s, ang, T, a=1.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.move_to(-30, 0); c.line_to(-60, -5); c.line_to(-60, 5); c.close_path(); c.set_source_rgba(1, 0.6, 0.15, 0.8 * a); c.fill()
    rr(c, -30, -5, 52, 10, 5); fs(c, (0.85, 0.85, 0.88), a, 1.8)
    c.move_to(22, -5); c.line_to(34, 0); c.line_to(22, 5); c.close_path(); fs(c, (0.89, 0.22, 0.27), a, 1.5)
    c.restore()


def clock(c, x, y, s, T, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.arc(0, -30, 26, 0, 2 * math.pi); fs(c, (1, 1, 1), a)
    for ang, ln in ((T * 2.0, 18), (T * 0.3, 12)):
        c.move_to(0, -30); c.line_to(ln * math.sin(ang), -30 - ln * math.cos(ang)); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    c.restore()


def phone(c, x, y, s, T, a=1.0, age=0.0, stop=False, night=False):
    """phone standing on (x, y): a feed of video tiles scrolling up forever (infinite scroll) with a play icon
    (autoplay). stop: the feed eases to a halt and a red bar crosses it. night: screen dims, moon on top."""
    c.save(); c.translate(x, y); c.scale(s, s)
    w, h = 84, 160
    rr(c, -w / 2, -h, w, h, 14); fs(c, (0.13, 0.13, 0.17), a, 2.4)
    sx, sy, sw, sh = -w / 2 + 6, -h + 12, w - 12, h - 24
    c.save(); rr(c, sx, sy, sw, sh, 6); c.clip()
    c.rectangle(sx, sy, sw, sh); c.set_source_rgba(0.93, 0.93, 0.95, a); c.fill()
    tile = 46.0
    if stop:
        tt = min(age, 1.2); dist = 34.0 * (tt - tt * tt / 2.4)
    else:
        dist = age * 34.0
    off = dist % tile; base = int(dist // tile)
    cols = [(0.95, 0.70, 0.12), (0.17, 0.42, 0.95), (0.89, 0.22, 0.27), (0.18, 0.62, 0.36)]
    for i in range(-1, 5):
        ty = sy + i * tile - off + 2
        rr(c, sx + 4, ty, sw - 8, tile - 6, 5)
        cc = cols[(i + base) % 4]; c.set_source_rgba(*cc, 0.85 * a); c.fill()
        c.move_to(-6, ty + 12); c.line_to(8, ty + 20); c.line_to(-6, ty + 28); c.close_path()
        c.set_source_rgba(1, 1, 1, 0.95 * a); c.fill()
    if night:
        c.rectangle(sx, sy, sw, sh); c.set_source_rgba(0.05, 0.07, 0.16, 0.78 * a * ease(age / 0.8)); c.fill()
    c.restore()
    if night:
        k = ease(age / 0.8)
        c.save(); c.rectangle(-60, -h - 60, 120, 70); c.arc(8, -h - 31, 13, 0, 2 * math.pi)
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip()
        c.arc(0, -h - 26, 16, 0, 2 * math.pi); c.set_source_rgba(0.98, 0.84, 0.35, a * k); c.fill_preserve()
        c.set_source_rgba(*INK, a * k); c.set_line_width(2); c.stroke(); c.restore()
    if stop:
        k = ease((age - 0.9) / 0.5)
        if k > 0:
            c.move_to(-w / 2 - 10, -h * 0.15); c.line_to(-w / 2 - 10 + (w + 20) * k, -h * 0.85)
            c.set_source_rgba(0.89, 0.22, 0.27, a); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()


# ------------------------------------------------------------------ helpers
def path_px(path, P):
    pts = [P(*q) for q in path]
    out = []
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        n = max(2, int(math.dist((ax, ay), (bx, by)) / 6))
        for i in range(n):
            u = i / n; out.append((ax + (bx - ax) * u, ay + (by - ay) * u))
    out.append(pts[-1])
    return out


def at_path(pts, u):
    u = max(0.0, min(0.9999, u)); i = int(u * (len(pts) - 1)); fr = u * (len(pts) - 1) - i
    (ax, ay), (bx, by) = pts[i], pts[min(i + 1, len(pts) - 1)]
    return ax + (bx - ax) * fr, ay + (by - ay) * fr, math.atan2(by - ay, bx - ax)


def draw_prop(c, p, P, age, T):
    """draw one prop; age = seconds since its step fired"""
    age -= p.get("delay", 0.0)
    if age < 0:
        return
    k = max(0.02, eob(age / 0.45)); a = min(1.0, age / 0.25)
    kind = p["kind"]; s = p.get("s", 1.0); col = col_of(p.get("col"))
    n = p.get("n", 1); gap = p.get("gap", 34) * s; face = p.get("face", 1)
    dx, dy = p.get("dx", 0), p.get("dy", 0)
    if kind == "fence":
        pts = path_px(p["path"], P); m = max(2, int(len(pts) * ease(age / 1.0)))
        c.move_to(*pts[0])
        for q in pts[1:m]:
            c.line_to(*q)
        c.set_source_rgba(*INK, a); c.set_line_width(3); c.set_dash([6, 4]); c.stroke(); c.set_dash([])
        for q in pts[:m:6]:
            c.move_to(q[0], q[1]); c.line_to(q[0], q[1] - 16 * s); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
            c.move_to(q[0] - 5, q[1] - 12 * s); c.line_to(q[0] + 5, q[1] - 6 * s); c.set_line_width(1.5); c.stroke()
        return
    if kind == "phone":
        x, y = P(*p["at"]); x += dx; y += dy
        c.save(); c.translate(x, y); c.scale(k, k); c.translate(-x, -y)
        phone(c, x, y, s, T, a, age, p.get("stop", False), p.get("night", False))
        c.restore()
        if p.get("label"):
            chip(c, p["label"], x + p.get("ldx", 0), y + p.get("ldy", 30), a)
        return
    movers = ("prisoner", "soldier", "un", "tank", "jet", "ship", "bus", "truck", "plane", "missile", "crowd")
    if p.get("path") and kind in movers:
        pts = path_px(p["path"], P)
        sp = p.get("speed", 0.18)
        for i in range(n):
            u = (age * sp + i / max(1, n)) % 1.0 if p.get("loop", True) else min(1.0, age * sp - i * 0.08)
            if u < 0:
                continue
            x, y, ang = at_path(pts, u)
            fade = min(1.0, u / 0.08, (1 - u) / 0.08) if p.get("loop", True) else 1.0
            fc = 1 if math.cos(ang) >= 0 else -1
            one(c, kind, x + dx, y + dy, s, col, T, fc, a * fade, ang, i, walk=1.0)
        if p.get("label"):
            x, y, _ = at_path(pts, 0.5)
            chip(c, p["label"], x + dx + p.get("ldx", 0), y + dy + p.get("ldy", 34), a)
        return
    x, y = P(*p["at"]); x += dx; y += dy
    c.save(); c.translate(x, y); c.scale(k, k); c.translate(-x, -y)
    w = (n - 1) * gap
    for i in range(n):
        one(c, kind, x - w / 2 + i * gap, y + (i % 2) * 6 * s, s, col, T, face, a, 0.0, i, walk=0.0)
    c.restore()
    if kind == "counter":
        return
    if p.get("label"):
        chip(c, p["label"], x + p.get("ldx", 0), y + p.get("ldy", 30), a)


def one(c, kind, x, y, s, col, T, face, a, ang, i, walk=0.0):
    if kind in ("soldier", "un"):
        figure(c, x, y, s, col if kind == "soldier" else PAL["olive"], T, walk=walk, face=face, rifle=True,
               helm_col=(0.35, 0.65, 1.0) if kind == "un" else None, a=a, ph=i)
    elif kind == "prisoner":
        figure(c, x, y, s, col, T, walk=walk, face=face, helmet=False, bag=True, a=a, ph=i)
    elif kind == "crowd":
        figure(c, x, y, s * 0.9, col, T, walk=walk, face=face, helmet=False, a=a, ph=i, arms_up=(i % 3 == 0))
    elif kind == "tank":
        tank(c, x, y, s, col, T, face, a, fire=True)
    elif kind == "jet":
        jet(c, x, y, s, col, ang, a)
    elif kind == "plane":
        airliner(c, x, y, s, ang, a)
    elif kind == "ship":
        ship(c, x, y, s, col, T, face, a)
    elif kind == "bus":
        bus(c, x, y, s, col, T, face, a)
    elif kind == "truck":
        truck(c, x, y, s, col, T, face, a)
    elif kind == "missile":
        missile(c, x, y, s, ang, T, a)
    elif kind == "blast":
        blast(c, x, y, s, T, a, i)
    elif kind == "building":
        building(c, x, y, s, col, a)
    elif kind == "tent":
        tent(c, x, y, s, col, a)
    elif kind == "doc":
        doc(c, x, y, s, T, a)
    elif kind == "handshake":
        handshake(c, x, y, s, T, a)
    elif kind == "money":
        money(c, x, y, s, T, a)
    elif kind == "barrel":
        barrel(c, x, y, s, a)
    elif kind == "clock":
        clock(c, x, y, s, T, a)
    elif kind == "euro":
        money(c, x, y, s, T, a, sym="\u20ac")


def draw_flagprop(c, p, P, age, T):
    age -= p.get("delay", 0.0)
    if age < 0:
        return
    x, y = P(*p["at"]); x += p.get("dx", 0); y += p.get("dy", 0)
    k = max(0.02, eob(age / 0.45))
    c.save(); c.translate(x, y); c.scale(k, k); c.translate(-x, -y)
    flag(c, x, y, p.get("s", 1.0), [tuple(v) for v in p.get("stripes", [[1, 1, 1], [0.2, 0.4, 0.9], [0.9, 0.2, 0.2]])], T, min(1, age / 0.25))
    c.restore()
    if p.get("label"):
        chip(c, p["label"], x + 24, y + 24, min(1, age / 0.25))


def draw_counter(c, p, P, age, T):
    """a big number that counts up next to a point, e.g. 1,702 prisoners"""
    age -= p.get("delay", 0.0)
    if age < 0:
        return
    x, y = P(*p["at"]); x += p.get("dx", 0); y += p.get("dy", 0)
    tgt = p["value"]; f0 = p.get("from", 0)   # "from": count down or up from this value (e.g. a tariff 110 -> 10)
    v = int(round(f0 + (tgt - f0) * ease(age / p.get("dur", 1.6))))
    s = p.get("prefix", "") + f"{v:,}" + p.get("suffix", "")
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(p.get("size", 46))
    e = c.text_extents(s); w = e[4] + 30; h = p.get("size", 46) * 1.4
    col = col_of(p.get("col"), "gold")
    rr(c, x - w / 2, y - h / 2, w, h, 14); c.set_source_rgba(*INK, 0.92); c.fill()
    c.move_to(x - e[4] / 2 - e[0], y + p.get("size", 46) * 0.36); c.set_source_rgb(*col); c.show_text(s); c.new_path()
    if p.get("label"):
        chip(c, p["label"], x, y + h / 2 + 18, min(1, age / 0.3), 18, (1, 1, 1), INK)


def draw_props(c, steps, step_times, P, e, T):
    for st, t0 in zip(steps, step_times):
        if e < t0:
            continue
        for p in st.get("props", []):
            if p["kind"] == "flag":
                draw_flagprop(c, p, P, e - t0, T)
            elif p["kind"] == "counter":
                draw_counter(c, p, P, e - t0, T)
            else:
                draw_prop(c, p, P, e - t0, T)


def ticker(c, items, box, e, T, dark, y=None):
    """a news ticker at the bottom of the map box (or at y) with facts the narrator may not say"""
    if not items:
        return
    x0, y0, x1, y1 = box
    h = 54; y = (y1 - h) if y is None else y
    c.rectangle(x0, y, x1 - x0, h); c.set_source_rgba(0.06, 0.06, 0.09, 0.92); c.fill()
    c.rectangle(x0, y, 150, h); c.set_source_rgb(0.89, 0.22, 0.27); c.fill()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(22)
    c.move_to(x0 + 20, y + 35); c.set_source_rgb(1, 1, 1); c.show_text("FACTS"); c.new_path()
    text = "     ●     ".join(items) + "     ●     "
    c.set_font_size(24); tw = c.text_extents(text)[4]
    off = (e * 90) % tw
    c.save(); c.rectangle(x0 + 150, y, x1 - x0 - 150, h); c.clip()
    for rep in range(3):
        c.move_to(x0 + 170 - off + rep * tw, y + 36); c.set_source_rgb(1, 1, 1); c.show_text(text); c.new_path()
    c.restore()
