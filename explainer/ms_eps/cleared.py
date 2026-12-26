"""Remake of @mimovisuals DgZoj8-ThH7 (14.5 s, 385K shares, 1.57M likes, 66M views) HIS PATH WAS ALWAYS CLEARED.
Original beats (frame sheet 27 Dec): dark blue night road, two stacked lanes. Top: a grey dad bends over a broom and sweeps
every stone off the road ahead of his small grey son, caption I'VE GOT YOU, SON., FALLS 0. Bottom: the other dad just
walks beside, YOU'VE GOT THIS, SON.; his white son trips on stones, lies flat, gets up, FALLS 1, 2 ... 5, 6, 7 ... 12.
AGE 5, 8, 12, 15 on top, both sons grow. AGE 18: a signpost 18; both dads stop at the sign. Top son walks past, trips on
the first stone and lies flat, FALLS 1 in red, HIS PATH WAS ALWAYS CLEARED. / SO HE NEVER LEARNED TO GET UP. / DAD, WHAT
DO I DO NOW?. Bottom son walks past the sign into a sunrise, I'VE GOT IT, DAD., walks out of frame. Fade.
Our version (small changes only): the counter is MISTAKES, the stones the bottom son trips on carry small money mistakes
($5 LOST, LATE FEE, OVERSPENT ...), the stone after the 18 sign is a big FIRST BILL rock in both lanes: the cleared son
falls on it and stays down, the other son hops over it. Closing line: LET THEM FALL WHILE THE STAKES ARE SMALL."""
import math
import numpy as np
import cairocffi as cairo
from ms import stick, glow, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, text
from ms_eps.fivemin import stand, mix, keys, L
import arena as A

T = 15.0
GCOL = (0.6, 0.62, 0.68); SON1 = (0.74, 0.76, 0.82); RED = (1.0, 0.33, 0.33); ORANGE = (1.0, 0.62, 0.3)
SD = 1.35                     # dads' scale
V = 230.0                     # road speed px/s
TSTOP = 9.4                   # both lanes stop at the 18 sign
TOP = dict(y0=350, y1=890, fl=850)
BOT = dict(y0=930, y1=1390, fl=1350)
TOP_DAD, TOP_SON = 440, 290
BOT_DAD, BOT_SON = 330, 600
FALLS = [0.6, 2.0, 3.4, 4.8, 6.2, 7.6]
FDUR = 0.85
JUMPS = [(2.25, 1), (4.45, 2), (6.65, 2), (8.65, 1)]
LABS = ["$5 LOST", "LATE FEE", "OVERSPENT", "BAD BUY", "NO BUDGET", "LOST $50"]
AGES = [(0, 5), (2.25, 8), (4.45, 12), (6.65, 15), (8.65, 18)]


def son_k(t):
    return keys([(0, .45), (2.1, .45), (2.4, .58), (4.3, .58), (4.6, .73), (6.5, .73), (6.8, .86), (8.5, .86), (8.8, .97)], t)


# ---------- road positions ----------
def scroll_top(t):
    return V * min(t, TSTOP)


def scroll_bot(t):
    return V * min(t, TSTOP)


def son_back(t):
    """how far the bottom son has dropped behind: he lies still while the road moves, then jogs back"""
    for f in FALLS:
        if f <= t < f + 0.68:
            return V * (t - f)
        if f + 0.68 <= t < f + 1.35:
            return V * 0.68 * (1 - ease((t - f - 0.68) / 0.67))
    return 0.0


SIGN_T = scroll_top(TSTOP) + 545           # world x of the 18 sign, top lane (stops just past the dad's broom)
SIGN_B = scroll_bot(TSTOP) + 430
BILL_T = scroll_top(TSTOP) + 760
BILL_B = scroll_bot(TSTOP) + 800
BROOM_X = TOP_DAD + 95 * SD               # screen x of the broom head while sweeping
TOP_STONES = [560 + i * 168 + (i * 53) % 60 for i in range(40)]
TOP_STONES = [w for w in TOP_STONES if w < SIGN_T - 120]
BOT_STONES = [scroll_bot(f) + BOT_SON + 34 * SD * son_k(f) for f in FALLS]


def stone(c, x, fl, r, seed, a=1.0, col=(0.42, 0.44, 0.52)):
    c.save(); c.translate(x, fl - r * 0.55); c.scale(1.0, 0.62)
    c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
    c.arc(-r * 0.3, -r * 0.35, r * 0.35, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.12 * a); c.fill()
    c.restore()


def bill_rock(c, x, fl, a=1.0):
    stone(c, x, fl, 46, 7, a, (0.5, 0.36, 0.36))
    text(c, "FIRST BILL", x, fl - 60, 22, RED, a, "bold")


def sign18(c, x, fl, s=1.0):
    c.set_source_rgb(0.75, 0.76, 0.8); c.rectangle(x - 3, fl - 150, 6, 150); c.fill()
    A.rr(c, x - 34, fl - 175, 68, 46, 6); c.set_source_rgb(0.95, 0.95, 0.97); c.fill()
    text(c, "18", x, fl - 140, 30, (0.08, 0.1, 0.18), 1, "anton")


def backdrop(c, lane, scr, sunrise=0.0):
    y0, y1, fl = lane["y0"], lane["y1"], lane["fl"]
    g = cairo.LinearGradient(0, y0, 0, fl)
    g.add_color_stop_rgb(0, 0.03, 0.05, 0.11); g.add_color_stop_rgb(1, 0.07, 0.11, 0.22)
    c.set_source(g); c.rectangle(0, y0, 1080, y1 - y0); c.fill()
    if sunrise > 0:
        g = cairo.LinearGradient(0, fl - 330, 0, fl)
        g.add_color_stop_rgba(0, 1, 0.55, 0.2, 0); g.add_color_stop_rgba(1, 1, 0.6, 0.25, 0.75 * sunrise)
        c.set_source(g); c.rectangle(0, fl - 330, 1080, 330); c.fill()
        glow(c, 900, fl - 40, 380, (1, 0.7, 0.35), 0.45 * sunrise)
    for depth, col, amp, base in ((0.25, (0.08, 0.13, 0.26), 60, 170), (0.5, (0.06, 0.1, 0.2), 40, 95)):
        c.move_to(0, fl)
        for x in range(0, 1100, 20):
            wx = x + scr * depth
            c.line_to(x, fl - base - amp * (0.5 + 0.5 * math.sin(wx * 0.006)) - 18 * math.sin(wx * 0.017))
        c.line_to(1080, fl); c.close_path(); c.set_source_rgb(*col); c.fill()
    c.set_source_rgb(0.05, 0.07, 0.13); c.rectangle(0, fl, 1080, y1 - fl); c.fill()
    c.set_source_rgba(0.45, 0.5, 0.65, 0.6); c.set_line_width(3); c.move_to(0, fl + 2); c.line_to(1080, fl + 2); c.stroke()


# ---------- poses ----------
def shift(P, dx, dy):
    m = lambda p: (p[0] + dx, p[1] + dy)
    return [m(P[0]), m(P[1]), [m(P[2][0]), m(P[2][1])], [m(P[3][0]), m(P[3][1])]]


def lying(x, fl, s):
    return [(x, fl - 16 * s), (x + 68 * s, fl - 20 * s), [(x + 128 * s, fl - 10 * s), (x + 122 * s, fl - 6 * s)],
            [(x - 84 * s, fl - 8 * s), (x - 86 * s, fl - 4 * s)]]


def kneel(x, fl, s):
    return [(x, fl - 52 * s), (x + 42 * s, fl - 112 * s), [(x + 70 * s, fl - 4 * s), (x + 62 * s, fl - 4 * s)],
            [(x - 48 * s, fl), (x - 8 * s, fl)]]


def fall_pose(x, fl, s, k, getup=True):
    """k = seconds since the trip"""
    if k < 0.22:
        return mix(stand(x, fl, s), lying(x, fl, s), ease(k / 0.22))
    if k < 0.5 or not getup:
        return lying(x, fl, s)
    if k < 0.68:
        return mix(lying(x, fl, s), kneel(x, fl, s), ease((k - 0.5) / 0.18))
    return mix(kneel(x, fl, s), stand(x, fl, s), ease(clamp((k - 0.68) / 0.17)))


def sweep_pose(x, fl, s, t):
    w = math.sin(t * 10) * 12 * s
    hip = (x, fl - 80 * s); sh = (x + 30 * s, hip[1] - 60 * s)
    ph = t * 9; st = 18 * s
    feet = [(x + math.sin(ph) * st, fl - max(0, math.cos(ph)) * 8 * s), (x - math.sin(ph) * st, fl - max(0, -math.cos(ph)) * 8 * s)]
    top, bot = (x + 10 * s + w * 0.3, fl - 150 * s), (x + 95 * s + w, fl - 4 * s)
    hands = [L(top, bot, 0.22), L(top, bot, 0.5)]
    return [hip, sh, hands, feet], (top, bot)


def broom(c, top, bot, s):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgb(0.55, 0.38, 0.2); c.set_line_width(6 * s); c.move_to(*top); c.line_to(*bot); c.stroke()
    ang = math.atan2(bot[1] - top[1], bot[0] - top[0])
    c.save(); c.translate(*bot); c.rotate(ang - math.pi / 2)
    c.move_to(-6 * s, -4 * s); c.line_to(6 * s, -4 * s); c.line_to(18 * s, 16 * s); c.line_to(-18 * s, 16 * s); c.close_path()
    c.set_source_rgb(0.78, 0.6, 0.3); c.fill(); c.restore()


def draw_p(c, P, s, col):
    return stick(c, P[0], P[1], P[2], P[3], s=s, col=col, lbend=(-1, -1))


def counter(c, y, n, col):
    text(c, "MISTAKES", 850, y, 20, (0.7, 0.72, 0.78), 1, "bold", "r")
    text(c, str(n), 915, y + 6, 44, col, 1, "anton", "r")


# ---------- top lane ----------
def lane_top(c, t):
    fl = TOP["fl"]; scr = scroll_top(t)
    c.save(); c.rectangle(0, TOP["y0"], 1080, TOP["y1"] - TOP["y0"]); c.clip()
    backdrop(c, TOP, scr)
    # stones: whole until the broom reaches them, then they fly off ahead with a dust puff
    for i, wx in enumerate(TOP_STONES):
        sx = wx - scr
        if sx > 1120: continue
        if sx > BROOM_X:
            stone(c, sx, fl, 15 + (i * 7) % 9, i)
        else:
            ts = (wx - BROOM_X) / V; k = (t - ts) / 0.6
            if 0 <= k < 1:
                px = BROOM_X + 30 + 300 * eout(k); py = fl - 10 - 170 * math.sin(math.pi * min(1, k * 1.1))
                stone(c, px, py, (15 + (i * 7) % 9) * (1 - 0.4 * k), i, 1 - k)
                glow(c, BROOM_X + 10 + 40 * k, fl - 12, 40 + 40 * k, (0.75, 0.78, 0.9), 0.35 * (1 - k))
    sign18(c, SIGN_T - scr, fl)
    bill_rock(c, BILL_T - scr, fl)
    for j, off in enumerate((420, 640)):
        stone(c, SIGN_T + off - scr, fl, 18, j)
    # dad: sweeps until the sign, then stands with the broom, later reaches out
    if t < 9.2:
        P, (bt, bb) = sweep_pose(TOP_DAD, fl, SD, t)
    else:
        k = ease(seg(t, 9.2, 9.6))
        P0, (bt0, bb0) = sweep_pose(TOP_DAD, fl, SD, 9.2)
        P1 = stand(TOP_DAD, fl, SD)
        P = mix(P0, P1, k)
        bt, bb = L(bt0, (TOP_DAD + 40 * SD, fl - 170 * SD), k), L(bb0, (TOP_DAD + 48 * SD, fl - 2), k)
        P[2][1] = L(bt, bb, 0.35)
        r = ease(seg(t, 11.8, 12.3)) * (1 - 0.3 * ease(seg(t, 13.6, 14.2)))
        P[2][0] = L(P[2][0], (P[1][0] + 70 * SD, P[1][1] + 10 * SD), r)
        P[1] = (P[1][0] + 8 * SD * r, P[1][1] + 6 * SD * r)
    broom(c, bt, bb, SD)
    draw_p(c, P, SD, GCOL)
    # son: walks behind the dad, then past him to the first bill, and stays down
    s = SD * son_k(t)
    if t < TSTOP:
        PS = stand(TOP_SON, fl, s, 1, 1.0, t * 9)
    else:
        TRIP = 10.7
        x = lerp(TOP_SON, BILL_T - scroll_top(TSTOP) - 34 * s, ease(seg(t, TSTOP, TRIP)) * 0.25 + 0.75 * seg(t, TSTOP, TRIP))
        if t < TRIP:
            PS = stand(x, fl, s, 1, 1.0, t * 9)
        else:
            PS = fall_pose(x, fl, s, t - TRIP, getup=False)
            lift = 10 * s * math.sin(math.pi * seg(t, 12.1, 13.3))
            PS[1] = (PS[1][0], PS[1][1] - lift)
    draw_p(c, PS, s, SON1)
    c.restore()
    # caption + counter
    cap = "I'VE GOT YOU, SON." if t < 11.6 else "DAD, WHAT DO I DO NOW?"
    a = 1 if t < 11.4 else ease(seg(t, 11.6, 11.9)) if t >= 11.6 else 1 - seg(t, 11.4, 11.6)
    text(c, cap, 80, TOP["y0"] + 50, 30, WHITE, a, "bold", "l")
    n = 1 if t > 10.9 else 0
    counter(c, TOP["y0"] + 46, n, RED if n else WHITE)


# ---------- bottom lane ----------
def lane_bot(c, t):
    fl = BOT["fl"]; scr = scroll_bot(t)
    sun = ease(seg(t, 10.6, 12.0))
    c.save(); c.rectangle(0, BOT["y0"], 1080, BOT["y1"] - BOT["y0"]); c.clip()
    backdrop(c, BOT, scr, sun)
    for i, wx in enumerate(BOT_STONES):
        sx = wx - scr
        if -60 < sx < 1120:
            stone(c, sx, fl, 18, i)
            la = seg(t, FALLS[i] - 1.0, FALLS[i] - 0.7) * (1 - seg(t, FALLS[i] + 0.05, FALLS[i] + 0.25))
            if la > 0:
                text(c, LABS[i], sx, fl - 34, 20, (0.82, 0.84, 0.9), la, "bold")
    sign18(c, SIGN_B - scr, fl)
    bill_rock(c, BILL_B - scr, fl)
    stone(c, SIGN_B + 520 - scr, fl, 17, 3)
    # dad: walks beside, stops at the sign
    walk = 0.0 if t >= TSTOP else 1.0
    PD = stand(BOT_DAD, fl, SD, 1, walk, t * 9)
    if t > 9.3:   # small wave to his son
        r = math.sin(math.pi * seg(t, 11.4, 13.0))
        PD[2][1] = L(PD[2][1], (PD[1][0] + 40 * SD, PD[1][1] - 40 * SD + 10 * math.sin(t * 12)), r)
    draw_p(c, PD, SD, GCOL)
    s = SD * son_k(t)
    PS = None
    xs = BOT_SON - son_back(t)
    for f in FALLS:
        if f <= t < f + FDUR:
            PS = fall_pose(xs, fl, s, t - f)
    if PS is None:
        if t < TSTOP:
            fast = any(f + FDUR <= t < f + 1.35 for f in FALLS)
            PS = stand(xs, fl, s, 1, 1.3 if fast else 1.0, t * (14 if fast else 9), lean=10 if fast else 0)
        else:
            x = BOT_SON + (t - TSTOP) * 155
            PS = stand(x, fl, s, 1, 1.0, t * 9)
            bx = BILL_B - scroll_bot(TSTOP)
            hk = seg(x, bx - 90, bx + 70)
            if 0 < hk < 1:
                PS = shift(PS, 0, -75 * s * math.sin(math.pi * hk))
    J = draw_p(c, PS, s, WHITE)
    c.restore()
    cap = "YOU'VE GOT THIS, SON." if t < 11.0 else "I'VE GOT IT, DAD."
    a = 1 if t < 10.8 else ease(seg(t, 11.0, 11.3)) if t >= 11.0 else 1 - seg(t, 10.8, 11.0)
    text(c, cap, 80, BOT["y0"] + 50, 30, WHITE if t < 11.0 else ORANGE, a, "bold", "l")
    n = sum(1 for f in FALLS if t > f + 0.2) + sum(j for tj, j in JUMPS if t > tj)
    counter(c, BOT["y0"] + 46, n, WHITE)
    # closing line, once the son has walked out
    ka = ease(seg(t, 13.0, 13.4)); kb = ease(seg(t, 13.3, 13.7))
    if ka > 0:
        text(c, "LET THEM FALL", 700, 1080 - 10 * (1 - ka), 50, WHITE, ka, "anton")
        text(c, "WHILE THE STAKES", 700, 1142 - 10 * (1 - kb), 50, GOLD, kb, "anton")
        text(c, "ARE SMALL.", 700, 1204 - 10 * (1 - kb), 50, GOLD, kb, "anton")


def header(c, t):
    age = [a for t0, a in AGES if t >= t0][-1]
    t0 = [t0 for t0, a in AGES if t >= t0][-1]
    pop = 1 + 0.25 * (1 - eout(seg(t, t0, t0 + 0.3))) if t0 > 0 else 1
    a = 1 - seg(t, 10.0, 10.3)
    if a > 0:
        text(c, "AGE", 540, 232, 22, (0.7, 0.72, 0.78), a, "bold")
        text(c, str(age), 540, 318, int(74 * pop), WHITE if age < 18 else GOLD, a, "anton")
    k1 = ease(seg(t, 10.3, 10.7)); k2 = ease(seg(t, 11.0, 11.4))
    if k1 > 0:
        text(c, "HIS PATH WAS ALWAYS CLEARED.", 540, 262, 42, WHITE, k1, "anton")
    if k2 > 0:
        text(c, "SO HE NEVER LEARNED TO GET UP.", 540, 318, 42, ORANGE, k2, "anton")


def draw(c, t):
    c.set_source_rgb(0.02, 0.03, 0.06); c.paint()
    lane_top(c, t); lane_bot(c, t); header(c, t)
    c.set_source_rgba(0.3, 0.34, 0.45, 0.5); c.rectangle(60, 908, 960, 2); c.fill()
    if t > T - 0.5:
        c.set_source_rgba(0.02, 0.03, 0.06, seg(t, T - 0.5, T) * 0.85); c.paint()


SFX = [(f + 0.18, "stomp", 0.07) for f in FALLS]
SFX += [(round((w - BROOM_X) / V, 2), "whoosh", 0.035) for w in TOP_STONES[::2] if 0 < (w - BROOM_X) / V < 9.2]
SFX += [(10.85, "crack", 0.16), (10.9, "stomp", 0.12), (11.8, "sigh", 0.12), (13.05, "coin", 0.12)]
EP = {"seconds": T, "draw": draw, "music": "m05_ambient_piano.mp3", "music_vol": 0.5, "mark": "", "sfx": SFX}
