"""Remake of @grindpraxis DgxkLH6oUUH (29.5 s, 132K shares, 512K likes, 11.7M views) TWO FRIENDS, ONE WAY UP.
Original beats (frame sheet 26 Dec): top down, a dark crowd labelled 9 TO 5 WORK walks on; YOU (blue) and BRO (gold)
in it: 'I WANT MORE.' 'WHAT IF WE FAIL?' and they step out. Side view, night rooftops: a tall wall; BRO jumps up first,
lies flat on the roof and reaches down 'TAKE MY HAND.', pulls YOU up. Next, taller wall, teal night: YOU gets up first
and pulls BRO 'I'VE GOT YOU.' On the roof, sunset: 'BE THE FRIEND WHO REACHES BACK.' One more wall, YOU up first,
pulls BRO. Last roof at sunrise: two supercars, they bump fists: 'WE MADE IT.'
Our version (small changes only): the walls are money steps (FIRST $1,000, SIDE INCOME, OWN BUSINESS) and light up
when reached; the ending is their own lit office on the top roof instead of the cars."""
import math
import numpy as np
import cairocffi as cairo
from ms import glow, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text
from ms_eps.posekit import P, track, standp, walkp, draw_pose, mix
import arena as A

T = 30.0
BLUE = (0.45, 0.78, 1.0); BRO = (1.0, 0.8, 0.45)
CUT = 3.6
WALLS = [(700.0, 0.0, -300.0, "FIRST $1,000"), (1500.0, -300.0, -620.0, "SIDE INCOME"), (2300.0, -620.0, -940.0, "OWN BUSINESS")]
END_X = 3500.0
CL = [(5.0, 1.35, "bro"), (11.6, 1.35, "you"), (20.6, 0.85, "you")]   # climb start, slowness, leader
HOUSE_X = 2780.0


def twotone(c, parts, x, y, size, a=1.0):
    A.font(c, size, "anton"); ws = [c.text_extents(s)[4] for s, _ in parts]
    sp = c.text_extents(" ")[4] if False else size * 0.25
    tot = sum(ws) + sp * (len(parts) - 1); xx = x - tot / 2
    for (s, col), w in zip(parts, ws):
        text(c, s, xx, y, size, col, a, "anton", "l"); xx += w + sp


# ------------------------------------------------------------------ climbing choreography
def climb(u, wx, ly, hy):
    """leader and follower poses at climb time u (0..4.4), wall face at wx, from ground ly up to roof hy"""
    L = [(0.0, standp(wx - 200, ly, 1, 0.05)),
         (0.55, lambda tt: walkp(lerp(wx - 200, wx - 70, ease(seg(u, 0.0, 0.55))), ly, 1, u * 9)),
         (0.8, standp(wx - 62, ly, 1, 0.3, crouch=22, hands=((-20, 50), (-30, 46)))),
         (1.1, P((wx - 30, hy + 130), (wx - 20, hy + 40), (wx - 4, hy - 2), (wx + 8, hy - 2), (wx - 6, hy + 196), (wx - 8, hy + 226))),
         (1.5, P((wx - 8, hy + 46), (wx + 14, hy - 34), (wx + 22, hy - 2), (wx + 42, hy - 2), (wx - 4, hy + 106), (wx - 6, hy + 132))),
         (1.85, P((wx + 70, hy - 48), (wx + 88, hy - 140), (wx + 104, hy - 80), (wx + 96, hy - 60), (wx + 30, hy), (wx + 78, hy))),
         (2.25, P((wx + 132, hy - 14), (wx + 40, hy - 20), (wx + 4, hy + 44), (wx + 74, hy - 4), (wx + 214, hy - 6), (wx + 226, hy - 10))),
         (2.95, P((wx + 132, hy - 14), (wx + 40, hy - 20), (wx + 2, hy + 46), (wx + 74, hy - 4), (wx + 214, hy - 6), (wx + 226, hy - 10))),
         (3.7, P((wx + 150, hy - 44), (wx + 110, hy - 128), (wx + 50, hy - 70), (wx + 58, hy - 64), (wx + 120, hy), (wx + 176, hy))),
         (4.4, standp(wx + 190, hy, 1, 0.04))]
    F = [(0.0, standp(wx - 290, ly, 1, 0.05)),
         (1.0, lambda tt: walkp(lerp(wx - 290, wx - 90, ease(seg(u, 0.0, 1.0))), ly, 1, u * 9)),
         (1.4, standp(wx - 90, ly, 1, -0.12, hands=((-10, 60), (12, 58)))),
         (2.3, standp(wx - 90, ly, 1, -0.2, hands=((20, -40), (14, 56)))),
         (2.65, standp(wx - 80, ly, 1, 0.1, crouch=22, hands=((10, 44), (-10, 50)))),
         (2.95, P((wx - 34, hy + 186), (wx - 22, hy + 96), (wx + 2, hy + 46), (wx - 6, hy + 70), (wx - 8, hy + 250), (wx - 12, hy + 274))),
         (3.7, P((wx + 22, hy - 42), (wx + 44, hy - 128), (wx + 50, hy - 70), (wx + 58, hy - 64), (wx - 2, hy + 10), (wx + 30, hy))),
         (4.4, standp(wx + 90, hy, 1, 0.04))]
    lp = track(L, u); fp = track(F, u)
    if 2.95 <= u < 3.7:                   # hands locked together while he pulls
        fp = {**fp, "hL": lp["hL"]}
    lface = -1 if 1.95 < u < 3.6 else 1
    return lp, lface, fp, 1


def roof_walk(t, t0, t1, x0, x1, fy, gap=100):
    k = ease(seg(t, t0, t1)); x = lerp(x0, x1, k)
    walking = 0 < seg(t, t0, t1) < 1
    if walking:
        return walkp(x + gap, fy, 1, t * 8.5), 1, walkp(x, fy, 1, t * 8.5 + 1.6), 1
    return standp(x + gap, fy, 1, 0.04), 1, standp(x, fy, 1, 0.04), 1


def poses(t):
    """returns (you_pose, you_face, bro_pose, bro_face)"""
    if t < CL[0][0]:
        y, yf, b, bf = roof_walk(t, CUT + 0.3, CL[0][0], 260, 410, 0.0, 90)
        return b, bf, y, yf   # BRO in front (leads first)
    for i, (t0, slow, lead) in enumerate(CL):
        wx, ly, hy, _ = WALLS[i]
        t1 = t0 + 4.4 * slow
        nxt = CL[i + 1][0] if i + 1 < len(CL) else T
        if t < t1:
            lp, lf, fp, ff = climb((t - t0) / slow, wx, ly, hy)
            return (fp, ff, lp, lf) if lead == "bro" else (lp, lf, fp, ff)
        if t < nxt:
            if i + 1 < len(CL):
                nwx = WALLS[i + 1][0]; lead2 = CL[i + 1][2]
                ta, tb = t1 + 0.2, nxt
                k = ease(seg(t, ta, tb)); walking = 0 < seg(t, ta, tb) < 1
                same = lead2 == lead
                xl = lerp(wx + 190, nwx - (200 if same else 290), k)     # this climb's leader
                xf = lerp(wx + 90, nwx - (290 if same else 200), k)
                if walking:
                    pl = walkp(xl, hy, 1, t * 8.5); pf = walkp(xf, hy, 1, t * 8.5 + 1.6)
                else:
                    pl = standp(xl, hy, 1, 0.04); pf = standp(xf, hy, 1, 0.04)
                return (pf, 1, pl, 1) if lead == "bro" else (pl, 1, pf, 1)
            # finale on the top roof
            return finale(t, t1, wx, hy)
    return finale(t, T, WALLS[-1][0], WALLS[-1][2])


def finale(t, t1, wx, hy):
    xa0, xb0 = wx + 190, wx + 90
    k = ease(seg(t, t1 + 0.3, 26.2))
    ya, yb = lerp(xa0, HOUSE_X - 150, k), lerp(xb0, HOUSE_X - 290, k)
    walking = 0 < seg(t, t1 + 0.3, 26.2) < 1
    if walking:
        return walkp(ya, hy, 1, t * 8.5), 1, walkp(yb, hy, 1, t * 8.5 + 1.6), 1
    # turn to each other and bump fists
    bump = ease(seg(t, 26.6, 27.0)) * (1 - ease(seg(t, 27.4, 27.9)))
    you = standp(ya, hy, -1, 0.06, hands=((lerp(-10, 58, bump), lerp(60, 10, bump)), (-14, 60)))
    bro = standp(yb, hy, 1, 0.06, hands=((lerp(-10, 58, bump), lerp(60, 10, bump)), (-14, 60)))
    if t > 27.9:
        bob = 4 * math.sin(t * 3)
        you = standp(ya, hy, -1, 0.04 + 0.02 * math.sin(t * 2), hands=((-14, 60 + bob), (14, 60)))
        bro = standp(yb, hy, 1, 0.04 + 0.02 * math.sin(t * 2 + 1), hands=((-14, 60), (14, 60 + bob)))
    return you, -1, bro, 1


# ------------------------------------------------------------------ top down opening
def topdown(c, t):
    c.set_source_rgb(0.14, 0.14, 0.16); c.paint()
    z = 1.5 + 0.15 * ease(seg(t, 0, CUT))
    c.save(); c.translate(540, 860); c.scale(z, z); c.translate(-560, -900)
    # roof edge of a tall building at the top right
    c.set_source_rgb(0.2, 0.2, 0.23); c.move_to(620, -200); c.line_to(1300, -200); c.line_to(1300, 760); c.line_to(860, 560); c.close_path(); c.fill()
    c.set_source_rgba(0.6, 0.55, 0.45, 0.6); c.set_line_width(3); c.move_to(620, -200); c.line_to(860, 560); c.line_to(1300, 760); c.stroke()
    rnd = np.random.RandomState(4)
    you_at = (lerp(470, 640, ease(seg(t, 1.6, 3.4))), lerp(1020, 820, ease(seg(t, 1.6, 3.4))))
    bro_at = (lerp(540, 720, ease(seg(t, 1.7, 3.5))), lerp(960, 760, ease(seg(t, 1.7, 3.5))))
    for j in range(230):
        x0, y0 = rnd.uniform(60, 1080), rnd.uniform(0, 1500)
        y = (y0 - 46 * t) % 1500 + 250
        x = x0 + 6 * math.sin(t * 3 + j)
        if x > 0.6 * y + 480 and y < 780: continue     # keep the building clear
        if min(math.hypot(x - you_at[0], y - you_at[1]), math.hypot(x - bro_at[0], y - bro_at[1])) < 55: continue
        fig(c, x, y, (0.07, 0.07, 0.09), t * 6 + j)
    glow(c, *you_at, 70, BLUE, 0.35); glow(c, *bro_at, 70, BRO, 0.35)
    fig(c, *you_at, BLUE, t * 6, True); fig(c, *bro_at, BRO, t * 6 + 1, True)
    A.font(c, 26, "bold")
    text(c, "YOU", you_at[0] - 40, you_at[1] + 40, 26, BLUE, 1, "bold")
    text(c, "BRO", bro_at[0] + 40, bro_at[1] - 34, 26, BRO, 1, "bold")
    c.restore()
    text(c, "9 TO 5 WORK", 330, 1250, 56, WHITE, 0.9, "anton")


def fig(c, x, y, col, ph, hero=False):
    c.set_source_rgba(0, 0, 0, 0.35); c.save(); c.translate(x + 8, y + 10); c.scale(1.2, 0.7); c.arc(0, 0, 26, 0, 6.3); c.restore(); c.fill()
    sw = math.sin(ph) * 8
    c.set_source_rgb(*col)
    c.save(); c.translate(x, y); c.scale(1.0, 0.5); c.arc(0, 0, 25, 0, 6.3); c.restore(); c.fill()
    c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x - 22, y); c.line_to(x - 24, y + sw); c.stroke(); c.move_to(x + 22, y); c.line_to(x + 24, y - sw); c.stroke()
    c.set_source_rgb(*(col if hero else (0.13, 0.13, 0.15))); c.arc(x, y - 2, 13, 0, 6.3); c.fill()
    if not hero:
        c.set_source_rgba(0.3, 0.3, 0.34, 1); c.set_line_width(2); c.arc(x, y - 2, 13, 0, 6.3); c.stroke()


# ------------------------------------------------------------------ side view
def sky_cols(t):
    night = ((0.02, 0.03, 0.07), (0.1, 0.07, 0.1))
    teal = ((0.02, 0.06, 0.09), (0.05, 0.2, 0.24))
    dusk = ((0.08, 0.05, 0.16), (0.55, 0.26, 0.2))
    dawn = ((0.14, 0.09, 0.22), (0.95, 0.55, 0.3))
    ks = [(0, night), (10.5, night), (12.5, teal), (16.5, teal), (18.5, dusk), (22.5, dusk), (25.0, dawn)]
    for (t0, a), (t1, b) in zip(ks, ks[1:]):
        if t0 <= t < t1:
            k = ease(seg(t, t0, t1)); return tuple(tuple(lerp(p, q, k) for p, q in zip(u, v)) for u, v in zip(a, b))
    return ks[-1][1]


def sky(c, t, cx):
    top, bot = sky_cols(t)
    gr = cairo.LinearGradient(0, 0, 0, 1500); gr.add_color_stop_rgb(0, *top); gr.add_color_stop_rgb(1, *bot)
    c.set_source(gr); c.paint()
    sun = ease(seg(t, 23.5, 27.0))
    if sun > 0:
        glow(c, 760, 1060 - 120 * sun, 420, (1, 0.7, 0.35), 0.5 * sun)
        c.set_source_rgba(1, 0.85, 0.55, sun); c.arc(760, 1060 - 120 * sun, 60, 0, 6.3); c.fill()
    rnd = np.random.RandomState(9)
    star = 1 - ease(seg(t, 16, 20))
    for j in range(50):
        x, y = rnd.uniform(0, 1080), rnd.uniform(150, 900)
        c.set_source_rgba(1, 1, 1, star * (0.25 + 0.2 * math.sin(t * 2 + j))); c.arc(x, y, rnd.uniform(1, 2), 0, 6.3); c.fill()
    # skyline far, parallax
    for layer, (sp, base, colk) in enumerate(((0.12, 1130, 0.55), (0.25, 1220, 0.35))):
        rnd = np.random.RandomState(30 + layer)
        x = -((cx * sp) % 2400) - 200
        while x < 1300:
            w = rnd.uniform(60, 140); h = rnd.uniform(120, 420)
            c.set_source_rgba(top[0] * colk + 0.02, top[1] * colk + 0.03, top[2] * colk + 0.06, 1)
            c.rectangle(x, base - h, w, 2000); c.fill(); x += w + rnd.uniform(4, 30)
    # light beam from the top left
    c.move_to(180, -100); c.line_to(560, -100); c.line_to(980, 1500); c.line_to(560, 1500); c.close_path()
    c.set_source_rgba(1, 0.9, 0.7, 0.04); c.fill()


def blocks(c, t, reached):
    for i, (wx, ly, hy, nm) in enumerate(WALLS):
        x1 = WALLS[i + 1][0] if i + 1 < len(WALLS) else END_X + 800
        c.set_source_rgb(0.12, 0.13, 0.17); c.rectangle(wx, hy, x1 - wx, 4000); c.fill()
        c.set_source_rgba(0, 0, 0, 0.3)
        for r in range(1, 12):
            c.rectangle(wx, hy + r * 150, x1 - wx, 3); c.fill()
        lit = reached[i]
        col = GOLD if lit else (0.55, 0.5, 0.44)
        c.set_source_rgba(*col, 0.9); c.set_line_width(5); c.move_to(wx, hy); c.line_to(x1, hy); c.stroke()
        if lit: glow(c, wx + 230, hy + 120, 220, GOLD, 0.18)
        text(c, nm, wx + 230, hy + 140, 52, col, 1, "anton")
    # starting ground
    c.set_source_rgb(0.1, 0.1, 0.13); c.rectangle(-800, 0, 800 + WALLS[0][0], 4000); c.fill()
    c.set_source_rgba(0.55, 0.5, 0.44, 0.8); c.set_line_width(4); c.move_to(-800, 0); c.line_to(WALLS[0][0], 0); c.stroke()


def office(c, t):
    hy = WALLS[-1][2]; x = HOUSE_X
    on = ease(seg(t, 25.4, 26.4))
    glow(c, x + 160, hy - 180, 360, (1, 0.8, 0.45), 0.35 * on)
    c.set_source_rgb(0.18, 0.17, 0.22); c.rectangle(x, hy - 330, 340, 330); c.fill()
    c.set_source_rgb(0.26, 0.24, 0.3); c.rectangle(x - 16, hy - 350, 372, 26); c.fill()
    for r in range(2):
        for j in range(3):
            if r == 1 and j == 1: continue
            wx_, wy_ = x + 30 + j * 104, hy - 300 + r * 150
            c.set_source_rgba(lerp(0.1, 1.0, on), lerp(0.1, 0.82, on), lerp(0.14, 0.45, on), 1); c.rectangle(wx_, wy_, 76, 96); c.fill()
    c.set_source_rgba(lerp(0.15, 1.0, on), lerp(0.13, 0.75, on), lerp(0.1, 0.35, on), 1); c.rectangle(x + 140, hy - 140, 60, 140); c.fill()
    text(c, "OUR OFFICE", x + 170, hy - 372, 46, GOLD, on, "anton")


def cam(t, you, bro):
    mx = (you["hip"][0] + bro["hip"][0]) / 2; my = min(you["hip"][1], bro["hip"][1])
    if t > 24.0:
        k = ease(seg(t, 24.0, 26.6))
        return (lerp(mx + 60, HOUSE_X - 60, k), lerp(my - 120, WALLS[-1][2] - 200, k), lerp(1.2, 1.0, k) - 0.06 * seg(t, 27.5, 30))
    return (mx + 60, my - 110, 1.2)


_SM = {}


def smooth_cam(t, you, bro):
    """camera follows with lag: sample the target over the last 0.5 s"""
    acc = [0.0, 0.0, 0.0]; n = 0
    for d in np.linspace(0, 0.5, 6):
        tt = max(CUT, t - d)
        if tt not in _SM:
            y, _, b, _ = poses(tt); _SM[tt] = cam(tt, y, b)
        v = _SM[tt]
        for i in range(3): acc[i] += v[i]
        n += 1
    return tuple(a / n for a in acc)


def draw(c, t):
    if t < CUT:
        topdown(c, t)
        a1 = 1 - ease(seg(t, 1.8, 2.0))
        if a1 > 0: twotone(c, [("I WANT", WHITE), ("MORE.", GOLD)], 540, 300, 64, a1)
        a2 = ease(seg(t, 2.0, 2.3)) * (1 - ease(seg(t, 3.3, 3.55)))
        if a2 > 0: twotone(c, [("WHAT IF WE", WHITE), ("FAIL?", BLUE)], 540, 300, 64, a2)
        fl = seg(t, CUT - 0.15, CUT)
        if fl > 0: c.set_source_rgba(0, 0, 0, fl); c.paint()
        return
    you, yf, bro, bf = poses(t)
    cx, cy, z = smooth_cam(t, you, bro)
    sky(c, t, cx)
    c.save(); c.translate(540, 960); c.scale(z, z); c.translate(-cx, -cy)
    reached = [t > CL[i][0] + 1.6 * CL[i][1] for i in range(3)]
    blocks(c, t, reached)
    office(c, t)
    draw_pose(c, bro, bf, 1.0, BRO)
    draw_pose(c, you, yf, 1.0, BLUE)
    # fist bump spark
    sk = seg(t, 26.95, 27.5)
    if 0 < sk < 1:
        px = (you["hL"][0] + bro["hL"][0]) / 2; py = (you["hL"][1] + bro["hL"][1]) / 2
        for j in range(10):
            an = j / 10 * 6.28; r = 10 + 70 * eout(sk)
            c.set_source_rgba(1, 0.85, 0.45, 1 - sk); c.arc(px + math.cos(an) * r, py + math.sin(an) * r, 4, 0, 6.3); c.fill()
    c.restore()

    def S(p): return (540 + (p[0] - cx) * z, 960 + (p[1] - cy) * z)
    ta = ease(seg(t, CUT, CUT + 0.4)) * (1 - ease(seg(t, 9.6, 10.2)))
    if ta > 0:
        for p, nm, col in ((you, "YOU", BLUE), (bro, "BRO", BRO)):
            hx, hy = S(p["sh"])
            text(c, nm, hx, hy - 70, 28, col, ta, "bold")
    # rain-like dust
    rnd = np.random.RandomState(21)
    for j in range(30):
        x0 = rnd.uniform(40, 1040); y0 = rnd.uniform(200, 1400); sp = rnd.uniform(14, 34); ph0 = rnd.uniform(0, 6.3)
        yy = 200 + (y0 - 200 - sp * t) % 1200; xx = x0 + 16 * math.sin(t * 0.7 + ph0)
        c.set_source_rgba(1, 0.9, 0.75, 0.14 + 0.1 * math.sin(t * 2 + ph0)); c.arc(xx, yy, rnd.uniform(1.5, 3.0), 0, 6.3); c.fill()
    # lines at the top
    def line(parts, t0, t1, size=62):
        a = ease(seg(t, t0, t0 + 0.3)) * (1 - ease(seg(t, t1 - 0.3, t1)))
        if a > 0: twotone(c, parts, 540, 300, size, a)
    line([("TAKE MY", WHITE), ("HAND.", BRO)], CL[0][0] + 2.25 * CL[0][1], CL[0][0] + 3.8 * CL[0][1])
    line([("I'VE GOT", WHITE), ("YOU.", BLUE)], CL[1][0] + 2.25 * CL[1][1], CL[1][0] + 3.8 * CL[1][1])
    a = ease(seg(t, 17.6, 18.0)) * (1 - ease(seg(t, 20.6, 21.0)))
    if a > 0:
        twotone(c, [("BE THE", WHITE), ("FRIEND", BRO)], 540, 280, 60, a)
        twotone(c, [("WHO REACHES", WHITE), ("BACK.", BLUE)], 540, 352, 60, a)
    a = ease(seg(t, 27.4, 27.9))
    if a > 0:
        c.save(); c.translate(540, 320); sc = 1 + 0.04 * seg(t, 27.4, 30); c.scale(sc, sc)
        twotone(c, [("WE", BRO), ("MADE IT.", WHITE)], 0, 0, 76, a); c.restore()


EP = {"seconds": T, "draw": draw, "music": "m05_ambient_piano.mp3", "music_vol": 0.55, "mark": "",
      "sfx": [(CUT, "whoosh", 0.08), (CL[0][0] + 1.1 * 1.35, "stomp", 0.06), (CL[0][0] + 2.95 * 1.35, "stomp", 0.05),
              (CL[1][0] + 1.1 * 1.35, "stomp", 0.06), (CL[1][0] + 2.95 * 1.35, "stomp", 0.05),
              (CL[2][0] + 1.1 * 0.85, "stomp", 0.06), (CL[2][0] + 2.95 * 0.85, "stomp", 0.05), (25.6, "chest", 0.07),
              (26.95, "coin", 0.08), (27.4, "whoosh", 0.06)]}
