"""Shared parts for the 2 Jan 2027 safe conflict explainers (owner approved scripts). RULES: UAE facts from WAM, UAE ministries and
authorities only; never draw strikes, missiles, interceptions, debris or damage; no casualty numbers, predictions or sides."""
import math
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop, xmark
from mk_eps.wd_aichips import badge, gc, no_sign, factory
from mk_eps.wd_newyear import tag_at
from mk_eps.wd_irannavy import stamp, listdoc
from mk_eps.wd_gpsspoof import airliner, plane_top
from mk_eps.wd_cartariff import shield, car, deal_doc, calpage
from mk_eps.wd_sulina import cship, sea
from mk_eps.wd_hormuzmines import barrel, lane_ships, lane_line, LANE

SKYB = hexc("#5AA9FF"); SLATE = hexc("#2C3646"); DARKP = hexc("#0B1626"); METAL = hexc("#C9D6E6"); GREEN = hexc("#4FD08A")
DXB = (55.27, 25.20); AUH = (54.37, 24.45)
FAR = (40, 22, 480, 540, 900); UAEC = (54.3, 24.2, 6200, 540, 900); GULFC = (53.5, 26.0, 2600, 540, 920); REG = (49, 28, 1900, 540, 940)


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=340)


def wtf(LINES):
    def wt(i, word, d):
        ws = LINES[i].replace("...", "").split(); lens = [len(w) + 2 for w in ws]; tot = sum(lens); acc = 0
        key = word.strip(".,?!':").lower()
        for w, L in zip(ws, lens):
            if w.strip(".,?!':").lower() == key: return acc / tot * d * 0.94
            acc += L
        raise KeyError(word)
    return wt


def tick(c, x, y, s, k, col=GREEN, a=1.0):
    if k <= 0: return
    c.new_sub_path(); c.arc(x, y, 34 * s, 0, 6.2832); c.set_source_rgba(*col, a * clamp(k * 2)); c.fill()
    c.set_source_rgba(*SPACE, a); c.set_line_width(9 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    p = [(-15, 1), (-4, 13), (17, -12)]; k2 = clamp(k * 1.4 - 0.4)
    c.move_to(x + p[0][0] * s, y + p[0][1] * s)
    u = clamp(k2 * 2); c.line_to(x + lerp(p[0][0], p[1][0], u) * s, y + lerp(p[0][1], p[1][1], u) * s)
    if k2 > 0.5: u = (k2 - 0.5) * 2; c.line_to(x + lerp(p[1][0], p[2][0], u) * s, y + lerp(p[1][1], p[2][1], u) * s)
    c.stroke()


def tile(c, x, y, w, h, a, big, sub, col=ORANGE, size=56, k=0.0):
    """wide glass row: big name, small meaning, green tick when k > 0"""
    if a <= 0: return
    glass(c, x - w / 2, y - h / 2, w, h, a, col)
    text(c, big, x - w / 2 + 44, y + 4, size, col, a, GH, align="l")
    text(c, sub, x - w / 2 + 44, y + 48, 26, ICE, 0.9 * a, BODY, True, align="l", track=1)
    tick(c, x + w / 2 - 74, y, 1.1, k, a=a)


def rings_on(c, x, y, g, a, r=170, col=ORANGE, n=3):
    for j in range(n):
        u = (g * 0.5 + j / n) % 1
        c.new_sub_path(); c.arc(x, y, 30 + r * u, 0, 6.2832); c.set_source_rgba(*col, (1 - u) * 0.7 * a); c.set_line_width(4); c.stroke()


def planes(c, G, routes, lt, a=1.0, rate=0.16, s=0.9, lines=True):
    for i, (p, q) in enumerate(routes):
        if lines: great_arc_plain(c, G, p, q, 0.35 * a)
        u = (lt * rate + i * 0.37) % 1
        x, y, z = G.p(*gc(p, q, u)); x2, y2, _ = G.p(*gc(p, q, min(1, u + 0.02)))
        if z > 0.05: plane_top(c, x, y, math.atan2(y2 - y, x2 - x), s, a * min(1, u * 8, (1 - u) * 8))


def great_arc_plain(c, G, p, q, a, col=ICE):
    c.set_source_rgba(*col, a); c.set_line_width(2.5); c.set_dash([8, 10]); first = True
    for j in range(41):
        x, y, z = G.p(*gc(p, q, j / 40))
        if z < 0.02: first = True; continue
        (c.move_to if first else c.line_to)(x, y); first = False
    c.stroke(); c.set_dash([])


def phone_ui(c, x, y, s, a, g, draw):
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(0.02 * math.sin(g * 1.6)); c.scale(s, s)
    glow(c, 0, 0, 380, SKYB, 0.16 * a)
    rrect(c, -165, -300, 330, 600, 46); c.set_source_rgba(*hexc("#151B26"), a); c.fill_preserve(); c.set_source_rgba(*METAL, 0.8 * a); c.set_line_width(6); c.stroke()
    rrect(c, -147, -280, 294, 560, 32); c.set_source_rgba(*DARKP, a); c.fill()
    draw(c, a); c.restore()


def end_scene(c, lt, d, g, hot, l1, l2, ts, start=GULFC, extra=None, far=(50, 22, 500, 540, 860)):
    space(c, g); G = cam(start, far, seg(lt, 0, d + 0.8))
    if G.R < 900: orbit(c, G, g, 0.25)
    earth(c, G, g, hot, 1, lift=6)
    if extra: extra(c, G, lt, g)
    topfade(c, 600); hl(c, l1, l2, ORANGE, lt)
    pop(c, 540, 1130, lt, ts, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))


def sfx(starts, durs):
    return [(s - 0.2, "whoosh", -29) for s in starts[1:]] + [(starts[-1] + 0.4, "chest", -30)]


BASE_EP = {"tempo": 1.05, "lead": 0.2, "gap": 0.2, "tail": 1.5, "cap": CAP_STYLE, "music": "m01_tense_cinematic.mp3", "music_vol": 0.09, "sfx": sfx}
