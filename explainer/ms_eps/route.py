"""Remake of @rob.motion.studio DgLcx2RIRFp (21 s, 135K likes) "The default route": a winding track with gates
SCHOOL, UNIVERSITY, JOB, RETIREMENT, DEATH; pale grey figures walk it in a line, they get graduation caps, then ties,
and near RETIREMENT they crawl, chained together, and drop off at DEATH. One yellow figure walks with them, the camera
follows him, he stops past JOB, looks around and steps off the track ("HE CHOSE HIS OWN PATH"). Flash cut: dark room,
the yellow figure at a desk, monitor $0, a red thought bubble of the chained crowd fades, the monitor climbs $489 ...
$1,000,000, money stacks on the desk, the window turns from night to sunrise: "HE DECIDED TO FOLLOW HIS OWN PATH".
Our differences: flat 2D track seen from the side on our dark stage, white figures, a gold hero, the money is gold coin
stacks, our own room, final words HE BUILT HIS OWN PATH, a small example numbers note."""
import math
import numpy as np
import cairocffi as cairo
from ms import stick, coin, glow, label, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text
import arena as A

T = 21.0
HERO = (1.0, 0.8, 0.25); PALE = (0.78, 0.8, 0.86); RED = (0.92, 0.28, 0.3); GREEN = (0.35, 0.92, 0.55)
STOP, OFF, CUT = 12.0, 12.8, 14.0


# ---------------------------------------------------------------- track
def _build():
    pts = []
    for x in np.linspace(120, 860, 75): pts.append((x, 600))
    for a in np.linspace(-math.pi / 2, math.pi / 2, 40)[1:]: pts.append((860 + 120 * math.cos(a), 720 + 120 * math.sin(a)))
    for x in np.linspace(860, 200, 67)[1:]: pts.append((x, 840))
    for a in np.linspace(-math.pi / 2, -3 * math.pi / 2, 40)[1:]: pts.append((200 + 120 * math.cos(a), 960 + 120 * math.sin(a)))
    for x in np.linspace(200, 840, 65)[1:]: pts.append((x, 1080))
    P = np.array(pts); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    return P, d


P, D = _build(); L = float(D[-1])


def at(s):
    s = clamp(s, 0, L); i = int(np.searchsorted(D, s)); i = max(1, min(len(D) - 1, i))
    k = (s - D[i - 1]) / max(1e-6, D[i] - D[i - 1])
    x = lerp(P[i - 1][0], P[i][0], k); y = lerp(P[i - 1][1], P[i][1], k)
    dx = P[i][0] - P[i - 1][0]
    return x, y, (1 if dx >= 0 else -1)


def s_at_x(row_y, x):
    for i in range(1, len(P)):
        if abs(P[i][1] - row_y) < 0.5 and abs(P[i][0] - x) < 6: return float(D[i])
    return 0.0


GATES = [("SCHOOL", s_at_x(600, 200)), ("UNIVERSITY", s_at_x(600, 700)), ("JOB", s_at_x(840, 560)),
         ("RETIREMENT", s_at_x(1080, 300)), ("DEATH", L - 20)]
S_UNI, S_JOB, S_RET = GATES[1][1], GATES[2][1], GATES[3][1]
SLOW = 0.42
# u in [0,1) -> s with a slower pace after RETIREMENT
_W = S_RET + (L - S_RET) / SLOW


def s_of_u(u):
    w = u * _W
    return w if w < S_RET else S_RET + (w - S_RET) * SLOW


RATE = 0.035
V = RATE * _W                       # px per second before retirement
N = 22


def track(c, t):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for w, col, dy in ((86, (0.08, 0.1, 0.14), 14), (86, (0.2, 0.25, 0.32), 0), (70, (0.13, 0.16, 0.21), 0)):
        c.set_line_width(w); c.set_source_rgb(*col); c.move_to(P[0][0], P[0][1] + dy)
        for x, y in P[1:]: c.line_to(x, y + dy)
        c.stroke()
    # moving chevrons along the track (the conveyor of life)
    for k in range(70):
        s = (k * 42 + t * 30) % L
        x, y, f = at(s)
        c.set_source_rgba(0.45, 0.52, 0.62, 0.45); c.set_line_width(3)
        c.move_to(x - 5 * f, y - 7); c.line_to(x + 3 * f, y); c.line_to(x - 5 * f, y + 7); c.stroke()
    # death drop at the end
    x, y, _ = at(L)
    glow(c, x + 30, y, 150, RED, 0.35 + 0.08 * math.sin(t * 3))
    c.set_source_rgb(0.02, 0.02, 0.03); c.rectangle(x + 4, y - 50, 70, 120); c.fill()


TNOW = [0.0]


def gate(c, nm, s, front):
    x, y, _ = at(s)
    col = RED if nm == "DEATH" else (0.62, 0.7, 0.8)
    if not front:
        c.set_source_rgb(*[v * 0.7 for v in col]); c.rectangle(x - 6, y - 150, 12, 120); c.fill()
        c.rectangle(x - 6, y - 156, 60, 10); c.fill()
        A.font(c, 22, "bold"); w = c.text_extents(nm)[4] + 20
        lx_, dy_ = c.user_to_device(x + 20 - w / 2, y - 180); rx_, _ = c.user_to_device(x + 20 + w / 2, y - 180)
        if (rx_ > 930 and 900 < dy_ < 1480) or rx_ > 1030 or lx_ < 50 or dy_ < (420 if TNOW[0] > OFF else 200): return
        A.rr(c, x - w / 2 + 20, y - 196, w, 34, 8); c.set_source_rgba(0.04, 0.05, 0.07, 0.92); c.fill_preserve()
        c.set_source_rgba(*col, 0.9); c.set_line_width(2); c.stroke()
        label(c, nm, x + 20, y - 172, 22, WHITE)
    else:
        c.set_source_rgb(*col); c.rectangle(x + 40, y - 146 + 50, 12, 120); c.fill()
        c.set_source_rgb(*[v * 0.85 for v in col]); c.move_to(x + 6, y - 150); c.line_to(x + 52, y - 96); c.set_line_width(6); c.stroke()


# ---------------------------------------------------------------- people
def walker(c, x, y, f, t, s, ph, col=PALE, crawl=False, cap=False, tie=None, a=1.0, sc=0.55, hold=False, look=0.0):
    if crawl:
        p = t * 4 + ph
        hip = (x, y - 60 * sc)
        sh = (x + f * 70 * sc, y - 70 * sc)
        hands = ((sh[0] + f * (30 + 14 * math.sin(p)) * sc, y), (sh[0] + f * (30 - 14 * math.sin(p)) * sc, y))
        feet = ((x - f * 60 * sc, y), (x - f * 50 * sc, y))
        J = stick(c, hip, sh, hands, feet, sc, col, a=a, lbend=(f, f), abend=(f, f))
    else:
        if hold:
            feet = ((x - 14 * sc, y), (x + 14 * sc, y)); bob = 0
        else:
            p = t * 9 + ph
            feet = ((x + 24 * sc * math.sin(p), y - 14 * sc * max(0, math.cos(p))), (x - 24 * sc * math.sin(p), y - 14 * sc * max(0, -math.cos(p))))
            bob = abs(math.sin(p)) * 5 * sc
        hip = (x, y - 84 * sc + bob)
        lean = 0.05
        sh = (hip[0] + f * math.sin(lean) * 75 * sc * 1.3, hip[1] - 75 * sc * 1.3)
        sw = 0 if hold else math.sin(t * 9 + ph) * 20 * sc
        hands = ((sh[0] + (-12 + sw) * sc * f, sh[1] + 60 * sc), (sh[0] + (12 - sw) * sc * f, sh[1] + 60 * sc))
        lb = (-1, -1) if f > 0 else (1, 1)
        J = stick(c, hip, sh, hands, feet, sc, col, a=a, lbend=lb, abend=(1, -1) if f > 0 else (-1, 1))
    hd = J["head"]
    if look:
        c.set_source_rgba(0.1, 0.1, 0.12, a); c.arc(hd[0] + look * 9 * sc, hd[1] - 2 * sc, 3.5 * sc * 2, 0, 6.3); c.fill()
    if tie:
        shx, shy = J["sh"]; hx, hy = J["hip"]
        c.set_source_rgba(*tie, a); c.move_to(shx - 4 * sc, shy + 4 * sc); c.line_to(shx + 4 * sc, shy + 4 * sc)
        c.line_to(lerp(shx, hx, 0.45) + 2, lerp(shy, hy, 0.45)); c.line_to(lerp(shx, hx, 0.45) - 2, lerp(shy, hy, 0.45)); c.close_path(); c.fill()
    if cap:
        c.save(); c.translate(hd[0], hd[1] - 16 * sc); c.scale(sc, sc)
        c.set_source_rgba(0.1, 0.1, 0.14, a); c.move_to(-30, 0); c.line_to(0, -10); c.line_to(30, 0); c.line_to(0, 10); c.close_path(); c.fill()
        c.rectangle(-12, 0, 24, 10); c.fill()
        c.set_source_rgba(*GOLD, a); c.set_line_width(3); c.move_to(0, 0); c.line_to(20, 4); c.line_to(22, 20); c.stroke()
        c.restore()
    return J


def crowd(c, t):
    out = []
    for i in range(N):
        u = (i / N + t * RATE) % 1
        s = s_of_u(u)
        x, y, f = at(s)
        a = min(1, u * 40)
        drop = 0
        if s > L - 30:
            k = (s - (L - 30)) / 30; drop = k; a *= 1 - k
            x += 40 * k; y += 140 * k * k
        out.append((y, x, f, s, i, a, drop))
    out.sort()
    hips = []
    for y, x, f, s, i, a, drop in out:
        crawl = s > S_RET - 30
        J = walker(c, x, y, f, t, s, i * 1.7, PALE, crawl, s > S_UNI, (0.3, 0.32, 0.4) if s > S_JOB else None, a)
        if crawl and a > 0.3: hips.append((s, J["hip"], a))
    hips.sort()
    for (s0, h0, a0), (s1, h1, a1) in zip(hips, hips[1:]):   # chains between the crawlers
        if s1 - s0 < 220:
            n = max(3, int(math.hypot(h1[0] - h0[0], h1[1] - h0[1]) / 14))
            for j in range(n + 1):
                k = j / n; px = lerp(h0[0], h1[0], k); py = lerp(h0[1], h1[1], k) + 14 * math.sin(math.pi * k)
                c.set_source_rgba(0.6, 0.63, 0.68, min(a0, a1)); c.set_line_width(2.5)
                c.save(); c.translate(px, py); c.scale(1.6 if j % 2 else 0.7, 1); c.arc(0, 0, 4, 0, 6.3); c.restore(); c.stroke()


S_STOP = S_JOB + 90


def hero_state(t):
    if t < STOP:
        s = S_STOP - V * (STOP - t)
        x, y, f = at(s); return x, y, f, "walk", 0.0
    if t < OFF:
        x, y, f = at(S_STOP)
        k = seg(t, STOP, OFF)
        look = math.sin(k * math.pi * 3)
        return x, y, (-1 if 0.33 < k < 0.66 else 1) * f, "hold", look
    x, y, f = at(S_STOP)
    k1 = ease(seg(t, OFF, OFF + 0.4)); hop = 40 * math.sin(math.pi * seg(t, OFF, OFF + 0.4))
    k2 = ease(seg(t, OFF + 0.45, CUT))
    return x + 150 * k2, y + 120 * k1 - hop, 1, ("hold" if t < OFF + 0.45 else "walk"), 0.0


def hero(c, t, sc=0.58):
    x, y, f, st, look = hero_state(t)
    glow(c, x, y - 60, 90, HERO, 0.25)
    return walker(c, x, y + 6, f, t, 0, 0.0, HERO, hold=(st == "hold"), look=look, sc=sc)


def camera(t):
    hx, hy, _, _, _ = hero_state(t)
    follow = (hx, hy - 70)
    keys = [(0, 0.0), (3.6, 0.0), (5.0, 1.0), (8.0, 1.0), (9.0, 0.0), (10.8, 0.0), (12.0, 1.0), (99, 1.0)]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t0 <= t < t1: f = lerp(v0, v1, ease(seg(t, t0, t1))); break
    zf = 2.0 if t < 9 else 2.3 + 0.25 * ease(seg(t, OFF, CUT))
    wide = (570, 850, 1.12 + 0.03 * math.sin(t * 0.5))
    return lerp(wide[0], follow[0], f), lerp(wide[1], follow[1], f), lerp(wide[2], zf, f)


def world(c, t):
    TNOW[0] = t
    c.set_source_rgb(0.03, 0.04, 0.06); c.paint()
    cx, cy, z = camera(t)
    c.save(); c.translate(540, 900); c.scale(z, z); c.translate(-cx, -cy)
    g = cairo.RadialGradient(540, 860, 50, 540, 860, 800); g.add_color_stop_rgba(0, 0.12, 0.16, 0.24, 1); g.add_color_stop_rgba(1, 0.03, 0.04, 0.06, 1)
    c.set_source(g); c.rectangle(-600, -600, 2400, 3000); c.fill()
    for j in range(30):   # floating dust
        px = (j * 173 + t * 12) % 1100; py = 420 + (j * 97 + t * 6 * (1 + j % 3)) % 900
        c.set_source_rgba(0.6, 0.7, 0.9, 0.18); c.arc(px, py, 2, 0, 6.3); c.fill()
    track(c, t)
    for nm, s in GATES: gate(c, nm, s, False)
    crowd(c, t)
    if t > OFF:   # his own gold path, the other way
        x0, y0, _ = at(S_STOP); pk = ease(seg(t, OFF + 0.2, OFF + 0.9))
        glow(c, x0 + 120, y0 + 126, 220 * pk + 1, GOLD, 0.25)
        c.set_source_rgba(*GOLD, 0.9); c.set_line_width(14); c.set_line_cap(1)
        c.move_to(x0 - 30, y0 + 126); c.line_to(x0 - 30 + 330 * pk, y0 + 126); c.stroke()
    hero(c, t)
    for nm, s in GATES:
        if nm != "DEATH": gate(c, nm, s, True)
    c.restore()
    a = 1 - ease(seg(t, 3.2, 3.6))
    if a > 0:
        text(c, "THE DEFAULT ROUTE", 540, 300, 64, WHITE, a, "anton")
    if t > OFF + 0.1:
        e = ease(seg(t, OFF + 0.1, OFF + 0.4))
        g = cairo.LinearGradient(0, 0, 0, 480); g.add_color_stop_rgba(0, 0.02, 0.02, 0.03, 0.95 * e); g.add_color_stop_rgba(0.7, 0.02, 0.02, 0.03, 0.85 * e); g.add_color_stop_rgba(1, 0.02, 0.02, 0.03, 0)
        c.set_source(g); c.rectangle(0, 0, 1080, 480); c.fill()
        text(c, "HE CHOSE HIS OWN PATH", 540, 300, 60, HERO, e, "anton")


# ---------------------------------------------------------------- room
VALS = [(16.3, 0), (16.5, 489), (17.0, 108970), (17.5, 348312), (18.0, 633170), (18.5, 878201), (19.0, 998061), (19.4, 1000000)]


def money(t):
    if t < VALS[0][0]: return 0
    for (t0, v0), (t1, v1) in zip(VALS, VALS[1:]):
        if t0 <= t < t1: return lerp(v0, v1, ease(seg(t, t0, t1)))
    return VALS[-1][1]


def sky(t):
    k = ease(seg(t, 16.5, 20.0))
    top = (lerp(0.03, 0.25, k), lerp(0.05, 0.3, k), lerp(0.14, 0.55, k))
    bot = (lerp(0.07, 1.0, k), lerp(0.08, 0.62, k), lerp(0.2, 0.35, k))
    return top, bot, k


def room(c, t):
    z = 1.18 + 0.07 * ease(seg(t, CUT, T))
    c.save(); c.translate(600, 1000); c.scale(z, z); c.translate(-600, -1000)
    g = cairo.LinearGradient(0, 400, 0, 1300); g.add_color_stop_rgb(0, 0.06, 0.07, 0.12); g.add_color_stop_rgb(1, 0.12, 0.13, 0.2)
    c.set_source(g); c.paint()
    # window
    top, bot, k = sky(t)
    g = cairo.LinearGradient(0, 480, 0, 800); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot)
    c.set_source(g); c.rectangle(640, 480, 260, 320); c.fill()
    if k < 0.9:
        c.set_source_rgba(1, 0.97, 0.85, 1 - k); c.arc(840, 540, 18, 0, 6.3); c.fill()
    sun_y = lerp(840, 700, k)
    if k > 0.1:
        glow(c, 720, sun_y, 120, (1, 0.7, 0.3), 0.7 * k); c.set_source_rgba(1, 0.85, 0.5, k); c.arc(720, sun_y, 26, 0, 6.3); c.fill()
    for i, (bx, bh) in enumerate(((650, 90), (690, 140), (740, 70), (780, 160), (830, 110), (870, 80))):
        c.set_source_rgb(0.05, 0.05, 0.08); c.rectangle(bx, 800 - bh, 36, bh); c.fill()
    c.set_source_rgb(0.2, 0.22, 0.3); c.set_line_width(10); c.rectangle(640, 480, 260, 320); c.stroke()
    c.move_to(770, 480); c.line_to(770, 800); c.stroke()
    # light from the window
    glow(c, 640, 1150, 500, (1, 0.7, 0.4), 0.18 * k)
    # floor
    c.set_source_rgb(0.1, 0.1, 0.16); c.rectangle(0, 1250, 1080, 300); c.fill()
    # desk
    c.set_source_rgb(0.45, 0.28, 0.16); c.rectangle(380, 1120, 470, 22); c.fill()
    c.set_source_rgb(0.32, 0.2, 0.11); c.rectangle(400, 1142, 16, 108); c.rectangle(820, 1142, 16, 108); c.fill()
    # monitor
    c.set_source_rgb(0.1, 0.11, 0.14); A.rr(c, 470, 880, 330, 210, 10); c.fill()
    c.rectangle(625, 1090, 20, 30); c.fill(); c.rectangle(590, 1112, 90, 8); c.fill()
    c.set_source_rgb(0.04, 0.08, 0.08); c.rectangle(484, 894, 302, 182); c.fill()
    v = money(t)
    col = GREEN if v > 0 else (0.75, 0.8, 0.85)
    s = f"${int(v):,}"
    pop = 1 + 0.08 * math.sin(math.pi * seg((t - 16.3) % 0.5, 0, 0.5)) if 16.3 < t < 19.6 else 1
    c.save(); c.translate(635, 960); c.scale(pop, pop); text(c, s, 0, 0, 46, col, 1, "anton"); c.restore()
    # chart line
    prog = clamp(v / 1e6)
    c.set_source_rgba(*GREEN, 0.9); c.set_line_width(4); c.move_to(500, 1050)
    n = 30
    for j in range(1, n + 1):
        u = j / n
        if u > max(0.05, prog): break
        c.line_to(500 + 270 * u, 1050 - 60 * (u ** 2.2) - 4 * math.sin(j * 1.7))
    c.stroke()
    # coin stacks grow on the desk
    for st in range(4):
        h = int(clamp((v / 1e6 - st * 0.2) / 0.2) * 8)
        for j in range(h):
            coin(c, 740 + st * 34, 1110 - j * 9, 14, 1, 0)
    # hero sitting, typing
    ty = math.sin(t * 16)
    hip = (395, 1160); sh = (425 + 3 * ty, 1060)
    hands = ((492 + 6 * ty, 1112), (512 - 6 * ty, 1114))
    feet = ((478, 1250), (488, 1250))
    c.set_source_rgb(0.34, 0.35, 0.44); c.rectangle(345, 1172, 100, 12); c.fill(); c.rectangle(335, 1030, 14, 154); c.fill(); c.rectangle(390, 1184, 10, 66); c.fill()
    glow(c, 420, 1100, 160, HERO, 0.18)
    J = stick(c, hip, sh, hands, feet, 1.1, HERO, lbend=(1, 1), abend=(1, 1))
    # red thought bubble of the old crowd
    kb = ease(seg(t, 14.5, 14.9)) * (1 - ease(seg(t, 16.0, 16.4)))
    if kb > 0:
        hd = J["head"]; bx, by = 370, 800
        for j, r in enumerate((8, 12, 16)):
            c.set_source_rgba(*RED, 0.6 * kb); c.arc(hd[0] - 30 - j * 20, hd[1] - 50 - j * 40, r, 0, 6.3); c.fill()
        c.save(); c.translate(bx, by); c.scale(1.0 + 0.03 * math.sin(t * 6), 1)
        for dx, dy, r in ((-90, 10, 70), (-20, -30, 85), (70, 0, 75), (0, 40, 80)):
            c.set_source_rgba(0.35, 0.06, 0.09, 0.9 * kb); c.arc(dx, dy, r, 0, 6.3); c.fill()
        c.set_source_rgba(*RED, 0.8 * kb); c.set_line_width(4)
        for dx, dy, r in ((-90, 10, 70), (-20, -30, 85), (70, 0, 75), (0, 40, 80)):
            c.arc(dx, dy, r, 0, 6.3); c.stroke()
        for dx, dy, r in ((-90, 10, 66), (-20, -30, 81), (70, 0, 71), (0, 40, 76)):
            c.set_source_rgba(0.35, 0.06, 0.09, kb); c.arc(dx, dy, r, 0, 6.3); c.fill()
        c.restore()
        for i in range(3):   # tiny chained crawlers inside
            walker(c, bx - 90 + i * 80, by + 50, 1, t, 0, i, (0.95, 0.55, 0.55), crawl=True, cap=True, a=kb, sc=0.6)
        c.set_source_rgba(0.95, 0.55, 0.55, kb); c.set_line_width(2); c.move_to(bx - 90, by + 26); c.line_to(bx + 70, by + 26); c.stroke()
    c.restore()
    if t > 19.5:
        e = ease(seg(t, 19.5, 19.9))
        text(c, "HE BUILT", 540, 300, 64, WHITE, e, "anton")
        text(c, "HIS OWN PATH", 540, 375, 64, HERO, ease(seg(t, 19.7, 20.1)), "anton")
        label(c, "Example numbers. Not financial advice.", 540, 1340, 22, GREY, e)


def draw(c, t):
    if t < CUT:
        world(c, t)
        if t > CUT - 0.15:
            c.set_source_rgba(1, 1, 1, seg(t, CUT - 0.15, CUT)); c.paint()
    else:
        room(c, t)
        if t < CUT + 0.4:
            c.set_source_rgba(1, 1, 1, 1 - seg(t, CUT, CUT + 0.4)); c.paint()


def _sfx():
    s = [(3.6, "whoosh", 0.15), (8.0, "whoosh", 0.12), (10.8, "whoosh", 0.12), (STOP, "sigh", 0.12), (OFF, "stomp", 0.2),
         (CUT - 0.1, "whoosh", 0.35), (14.5, "crack", 0.08)]
    s += [(tt, "coin", 0.14) for tt, v in VALS[1:]]
    s += [(18.4, "coins_pour", 0.2), (19.4, "register", 0.2)]
    return s


EP = {"seconds": T, "draw": draw, "music": "m04_dark_trap.mp3", "music_vol": 0.45, "mark": "", "sfx": _sfx()}
