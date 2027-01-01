"""Remake of @mullinart.studio Dg0e6coN3gl (20 s, 88,731 shares / 576K likes, 68M views) TWO COINS AND A TROPHY.
Original beats (frame sheet studied 2 Jan 2027, 1 and 3 fps): an office; a conveyor belt runs from the young worker
typing at the front desk, past the manager's desk, up to the fat boss at the back. Cash bundles ride up the belt. The
manager takes one bundle off the belt for his own stack; the boss grabs the bundles that arrive and stacks them. The
manager leans over and puts TWO small coins on the worker's desk; the worker keeps typing. Close up: the boss picks the
trophy off his desk and hands it to the manager; the manager hands it to the worker, who beams and holds it up. The
worker sets it on his desk, the manager claps, the worker types with a proud smile. Wide: the belt now carries a solid
carpet of cash and the boss disappears behind a wall of bundles. Last shot: close up of the trophy (plaque: FOR
DEDICATION) and, next to it, the two coins.
Our version (small changes only): white stick figures on a muted office set, boss big belly + red tie, manager small
belly + blue tie, worker flat; the plaque reads FOR DEDICATION; a small YOU tag on the worker. Wordless, 20 s."""
import math
import cairocffi as cairo
from ms import ik, coin, glow, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text, rr

T = 20.0
S = 1.35
FLOOR = 1150.0
INK = (0.05, 0.05, 0.07)
CASH = (0.36, 0.62, 0.42); CASH_D = (0.2, 0.4, 0.27); BAND = (0.86, 0.82, 0.62)
RED = (0.86, 0.14, 0.18); BLUE = (0.3, 0.45, 0.9)
B0, B1 = (398.0, 1028.0), (705.0, 926.0)      # belt from the worker's desk up to the boss's desk
BL = math.dist(B0, B1)
BOSS_HIP = (872.0, 948.0)
MGR_X0 = 522.0
WK_HIP = (172.0, 1074.0)
COINS = (314.0, 1031.0)
TROPHY_SPOT = (376.0, 1035.0)


def belt_pt(u):
    return (lerp(B0[0], B1[0], u), lerp(B0[1], B1[1], u))


# ---------------------------------------------------------------- camera
CAM = [(0.0, (600, 935, 1.2)), (5.6, (600, 935, 1.2)), (6.6, (730, 900, 1.65)), (8.4, (730, 900, 1.65)),
       (9.4, (345, 990, 1.75)), (14.0, (345, 990, 1.75)), (14.9, (600, 935, 1.2)), (17.3, (600, 935, 1.23)),
       (18.2, (348, 1000, 3.0)), (20.0, (352, 1004, 3.25))]


def cam(t):
    for (t0, a), (t1, b) in zip(CAM, CAM[1:]):
        if t0 <= t <= t1:
            k = ease(seg(t, t0, t1)); return tuple(lerp(x, y, k) for x, y in zip(a, b))
    return CAM[-1][1]


# ---------------------------------------------------------------- figures
def fig(c, hip, sh, hands, feet, s=S, belly=0, tie=None, face=1, smile=0.0, col=WHITE, a=1.0):
    ua, fa, th, sn = 34 * s, 32 * s, 44 * s, 44 * s
    legs = [ik(hip, f, th, sn, -face) for f in feet]
    arms = [ik(sh, h, ua, fa, face) for h in hands]
    ux, uy = sh[0] - hip[0], sh[1] - hip[1]; L = math.hypot(ux, uy) or 1
    head = (sh[0] + ux / L * 28 * s, sh[1] + uy / L * 28 * s)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)

    def strokes(segs):
        for pass_ in (0, 1):
            c.set_line_width((15 if pass_ == 0 else 10) * s); c.set_source_rgba(*(INK if pass_ == 0 else col), a)
            for p, q, r in segs:
                c.move_to(*p); c.line_to(*q); c.line_to(*r); c.stroke()
    strokes([(hip, k, f) for (k, f) in legs] + [(hip, ((hip[0] + sh[0]) / 2, (hip[1] + sh[1]) / 2), sh)])
    if belly:
        fx_, fy_ = face * -uy / L, face * ux / L
        bx, by = hip[0] + ux * 0.42 + fx_ * belly * 0.5 * s, hip[1] + uy * 0.42 + fy_ * belly * 0.5 * s
        c.save(); c.translate(bx, by); c.rotate(math.atan2(uy, ux) + math.pi / 2); c.scale(1.0, 1.3)
        c.arc(0, 0, (belly + 3) * s, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
        c.arc(0, 0, belly * s, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
        c.restore()
    if tie:
        tx, ty = sh[0] + face * 4 * s, sh[1] + 6 * s
        bx, by = sh[0] + ux * -0.0 + (hip[0] - sh[0]) * 0.42 + face * 8 * s, sh[1] + (hip[1] - sh[1]) * 0.42
        c.move_to(tx - 4 * s, ty); c.line_to(tx + 4 * s, ty); c.line_to(bx + 5 * s, by); c.line_to(bx, by + 8 * s); c.line_to(bx - 5 * s, by); c.close_path()
        c.set_source_rgba(*tie, a); c.fill()
    strokes([(sh, e, h) for (e, h) in arms])
    c.arc(head[0], head[1], 22 * s, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    c.arc(head[0], head[1], 19 * s, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
    if smile > 0:
        c.set_source_rgba(*INK, a * smile); c.set_line_width(3.2 * s)
        c.arc(head[0] + face * 7 * s, head[1] + 2 * s, 8 * s, 0.25 * math.pi, 0.8 * math.pi); c.stroke()
        c.arc(head[0] + face * 11 * s, head[1] - 6 * s, 2.2 * s, 0, 2 * math.pi); c.fill()
    return {"head": head, "hands": [h for (_, h) in arms]}


def standp(x, face=1, lean=0.04, hands=None, crouch=0.0, spread=16, ph=None):
    s = S
    if ph is not None:
        fL = (x + face * 22 * s * math.sin(ph), FLOOR - 10 * s * max(0, math.cos(ph)))
        fR = (x - face * 22 * s * math.sin(ph), FLOOR - 10 * s * max(0, -math.cos(ph)))
        bob = abs(math.sin(ph)) * 3 * s
    else:
        fL, fR, bob = (x - spread * s, FLOOR), (x + spread * s, FLOOR), 0
    hip = (x, FLOOR - 84 * s + crouch + bob)
    sh = (hip[0] + face * math.sin(lean) * 96 * s, hip[1] - math.cos(lean) * 96 * s)
    hands = hands or ((-12, 62), (12, 62))
    hs = [(sh[0] + face * dx * s, sh[1] + dy * s) for dx, dy in hands]
    return dict(hip=hip, sh=sh, hands=hs, feet=[fL, fR])


def seatp(x, hipy, face=1, lean=0.1, hands=None):
    s = S
    hip = (x, hipy)
    sh = (hip[0] + face * math.sin(lean) * 96 * s, hip[1] - math.cos(lean) * 96 * s)
    hands = hands or ((20, 50), (30, 46))
    hs = [(sh[0] + face * dx * s, sh[1] + dy * s) for dx, dy in hands]
    feet = [(x + face * 40 * s, FLOOR), (x + face * 50 * s, FLOOR)]
    return dict(hip=hip, sh=sh, hands=hs, feet=feet)


def mixp(a, b, k):
    L = lambda p, q: (lerp(p[0], q[0], k), lerp(p[1], q[1], k))
    return dict(hip=L(a["hip"], b["hip"]), sh=L(a["sh"], b["sh"]), hands=[L(p, q) for p, q in zip(a["hands"], b["hands"])],
                feet=[L(p, q) for p, q in zip(a["feet"], b["feet"])])


def sethands(p, hs, k=1.0):
    p = dict(p); p["hands"] = [(lerp(a[0], b[0], k), lerp(a[1], b[1], k)) for a, b in zip(p["hands"], hs)]; return p


# ---------------------------------------------------------------- props
def bundle(c, x, y, ang=0.0, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.set_source_rgba(*CASH_D, a); rr(c, -24, -13, 48, 26, 4); c.fill()
    c.set_source_rgba(*CASH, a); rr(c, -22, -11, 44, 20, 3); c.fill()
    c.set_source_rgba(*BAND, a); c.rectangle(-5, -11, 10, 20); c.fill()
    c.restore()


def trophy(c, x, y, s=1.0, a=1.0, plaque=False):
    """gold cup, base centre at (x, y)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, -40, 60, GOLD, 0.25 * a)
    c.set_source_rgba(0.16, 0.16, 0.18, a); rr(c, -25, -17, 50, 17, 3); c.fill()           # base
    c.set_source_rgba(0.75, 0.52, 0.08, a); c.rectangle(-4, -30, 8, 15); c.fill()         # stem
    c.move_to(-17, -62); c.line_to(17, -62); c.curve_to(17, -40, 8, -30, 0, -30); c.curve_to(-8, -30, -17, -40, -17, -62); c.close_path()
    c.set_source_rgba(*GOLD, a); c.fill()
    c.set_line_width(4); c.set_source_rgba(*GOLD, a)
    c.arc(-19, -52, 8, 0.5 * math.pi, 1.5 * math.pi); c.stroke(); c.arc(19, -52, 8, -0.5 * math.pi, 0.5 * math.pi); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.35 * a); c.rectangle(-11, -58, 4, 18); c.fill()
    if plaque:
        c.set_source_rgba(0.78, 0.62, 0.25, a); rr(c, -23, -15.5, 46, 13, 1.5); c.fill()
        c.set_source_rgba(0.1, 0.08, 0.04, a); A = __import__("arena"); A.font(c, 4.5, "bold")
        for i, w in enumerate(("FOR", "DEDICATION")):
            e = c.text_extents(w); c.move_to(-e[4] / 2, -10.0 + i * 5.6); c.show_text(w)
        c.new_path()
    c.restore()


def room(c, t):
    # back wall, window, clock, floor
    c.set_source_rgb(0.085, 0.085, 0.1); c.rectangle(-400, -800, 1900, FLOOR + 800); c.fill()
    c.set_source_rgb(0.06, 0.06, 0.07); c.rectangle(-400, FLOOR, 1900, 900); c.fill()
    c.set_source_rgba(0.7, 0.72, 0.8, 0.25); c.set_line_width(2); c.move_to(-400, FLOOR); c.line_to(1500, FLOOR); c.stroke()
    # window with a dim skyline
    wx, wy, ww, wh = 600, 560, 300, 200
    c.set_source_rgb(0.1, 0.12, 0.17); c.rectangle(wx, wy, ww, wh); c.fill()
    c.set_source_rgb(0.13, 0.15, 0.2)
    for i, hgt in enumerate((90, 130, 70, 150, 100, 120)):
        c.rectangle(wx + 10 + i * 48, wy + wh - hgt, 38, hgt); c.fill()
    c.set_source_rgba(0.5, 0.52, 0.6, 0.5); c.set_line_width(4); c.rectangle(wx, wy, ww, wh); c.stroke()
    c.move_to(wx + ww / 2, wy); c.line_to(wx + ww / 2, wy + wh); c.stroke()
    # clock
    cx, cy = 300, 620
    c.set_source_rgb(0.14, 0.14, 0.16); c.arc(cx, cy, 42, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(0.6, 0.62, 0.68, 0.8); c.set_line_width(4); c.arc(cx, cy, 42, 0, 2 * math.pi); c.stroke()
    for ang, L_, w in ((t * 0.3 - 1.2, 22, 5), (t * 3.0, 32, 3)):
        c.set_line_width(w); c.move_to(cx, cy); c.line_to(cx + math.sin(ang) * L_, cy - math.cos(ang) * L_); c.stroke()
    # filing shelf behind the manager
    c.set_source_rgb(0.11, 0.11, 0.13); c.rectangle(440, 760, 110, 150); c.fill()
    for i in range(4):
        c.set_source_rgba(*((0.22, 0.3, 0.5) if i % 2 else (0.18, 0.2, 0.26)), 1); c.rectangle(450 + i * 25, 775, 20, 56); c.fill()


def desk(c, x0, x1, top, legs=True, col=(0.2, 0.19, 0.2)):
    c.set_source_rgb(*col); c.rectangle(x0, top, x1 - x0, 14); c.fill()
    c.set_source_rgb(col[0] * 0.75, col[1] * 0.75, col[2] * 0.75); c.rectangle(x0 + 10, top + 14, x1 - x0 - 20, FLOOR - top - 14); c.fill()
    c.set_source_rgba(0.7, 0.72, 0.8, 0.18); c.set_line_width(2); c.move_to(x0, top); c.line_to(x1, top); c.stroke()


def chair(c, x, y, face=1, big=False):
    c.set_source_rgb(0.16, 0.16, 0.18)
    h = 190 if big else 120
    rr(c, x - face * 46 - 14, y - h, 28, h + 12, 10); c.fill()
    rr(c, x - 50, y + 6, 100, 18, 8); c.fill()
    c.set_source_rgb(0.3, 0.31, 0.34); c.set_line_width(6); c.move_to(x, y + 24); c.line_to(x, FLOOR - 12); c.stroke()
    c.move_to(x - 30, FLOOR - 4); c.line_to(x + 30, FLOOR - 4); c.stroke()


# ---------------------------------------------------------------- belt contents
def speed(t):
    return 95.0 if t < 14.3 else lerp(95.0, 260.0, ease(seg(t, 14.3, 15.2)))


def dist(t):
    # integral of speed
    if t < 14.3: return 95.0 * t
    d = 95.0 * 14.3; s0 = 14.3; n = 24
    for i in range(n):
        a = s0 + (t - s0) * i / n; b = s0 + (t - s0) * (i + 1) / n
        d += speed((a + b) / 2) * (b - a)
    return d


def emit_times():
    out = []; e = -8.0
    while e < T:
        if e < 5.0: gap = 0.62
        elif e < 7.0: gap = 1.6
        elif e < 14.0: gap = 0.8
        else: gap = 0.16
        out.append(e); e += gap
    return out


EMIT = emit_times()
TAKE = None   # the bundle the manager lifts off the belt


def pos_of(te, t):
    """distance travelled on the belt by a bundle put on at te"""
    if te < 0:
        return dist(t) + 95.0 * -te
    return dist(t) - dist(te)


def grabbed_index():
    best, bi = 9, None
    for i, te in enumerate(EMIT):
        d = pos_of(te, 0.75); u = d / BL
        tgt = (MGR_X0 - 28 - B0[0]) / (B1[0] - B0[0])
        if abs(u - tgt) < best: best, bi = abs(u - tgt), i
    return bi


GI = grabbed_index()


def arrived(t):
    n = 0
    for i, te in enumerate(EMIT):
        if i != GI and pos_of(te, t) >= BL: n += 1
    return n


def belt(c, t):
    ang = math.atan2(B1[1] - B0[1], B1[0] - B0[0])
    # legs
    c.set_source_rgb(0.28, 0.29, 0.32); c.set_line_width(7)
    for u in (0.12, 0.5, 0.88):
        p = belt_pt(u); c.move_to(p[0], p[1] + 14); c.line_to(p[0], FLOOR); c.stroke()
    c.save(); c.translate(*B0); c.rotate(ang)
    c.set_source_rgb(0.12, 0.12, 0.14); rr(c, -14, -2, BL + 28, 26, 13); c.fill()
    c.set_source_rgb(0.42, 0.43, 0.48); c.set_line_width(3); rr(c, -14, -2, BL + 28, 26, 13); c.stroke()
    off = dist(t) % 40
    c.set_source_rgba(0.5, 0.52, 0.58, 0.5); c.set_line_width(2)
    for i in range(int(BL / 40) + 2):
        x = i * 40 + off - 40
        if 0 < x < BL: c.move_to(x, 4); c.line_to(x + 8, 20); c.stroke()
    c.restore()
    for i, te in enumerate(EMIT):
        if i == GI and t > 0.55:
            continue
        d = pos_of(te, t)
        if 0 <= d <= BL:
            u = d / BL; p = belt_pt(u)
            bundle(c, p[0] - math.sin(ang) * 14, p[1] - math.cos(ang) * 14 - 2, ang)


# ---------------------------------------------------------------- boss
def boss_stack_h(t):
    return 2 + min(3, arrived(t) // 4) if t < 14.5 else 5


def boss(c, t):
    face = -1
    hx, hy = BOSS_HIP
    base = seatp(hx, hy, face, -0.18, ((20, 60), (24, 58)))   # leans back, content
    p = base
    # 1.3 to 3.2: leans forward, grabs arriving bundles, stacks them (hands alternate)
    if 1.3 <= t < 3.4:
        k = ease(seg(t, 1.3, 1.7)) * (1 - ease(seg(t, 3.0, 3.4)))
        lean = lerp(-0.18, 0.45, k)
        ph = math.sin((t - 1.3) * 6.5)
        p = seatp(hx, hy, face, lean, ((lerp(20, 60, k), lerp(60, 50 + 14 * ph, k)), (lerp(24, 52, k), lerp(58, 56 - 14 * ph, k))))
    # 6.6 to 8.2: picks the trophy off his desk, hands it to the manager
    elif 6.4 <= t < 8.6:
        k1 = ease(seg(t, 6.4, 6.9)); k2 = ease(seg(t, 7.1, 7.7)); k3 = ease(seg(t, 8.0, 8.6))
        lean = lerp(-0.18, 0.1, k1) + 0.35 * k2 - 0.45 * k3
        p = seatp(hx, hy, face, lean)
        grip = (lerp(hx - 40, 722, k2), lerp(900, 872, k2))
        if k3 > 0: grip = (lerp(722, hx - 10, k3), lerp(880, 900, k3))
        hand0 = p["hands"][0]
        tgt = (lerp(hand0[0], 838, k1), lerp(hand0[1], 905, k1))
        if k2 > 0: tgt = grip
        p = sethands(p, [tgt, (tgt[0] + 10, tgt[1] - 4)])
    elif t >= 14.5:
        # leans on the growing wall, peeking
        k = ease(seg(t, 14.5, 15.2))
        ph = math.sin((t - 14.5) * 7)
        p = seatp(hx, hy, face, lerp(-0.18, 0.3, k), ((lerp(20, 58, k), lerp(60, 44 + 12 * ph, k)), (lerp(24, 48, k), lerp(58, 50 - 12 * ph, k))))
    chair(c, hx + 8, hy + 14, face, big=True)
    J = fig(c, p["hip"], p["sh"], p["hands"], p["feet"], S, belly=17, tie=RED, face=face, smile=0.8)
    if 6.95 <= t < 7.8:
        h = J["hands"][0]; trophy(c, h[0] - 4, h[1] + 24, 0.9)
    return J


def boss_back(c, t):
    for i in range(boss_stack_h(t) if t < 14.5 else 5 + int(7 * clamp(seg(t, 14.6, 17.3) * 1.3))):
        bundle(c, 912, 935 - 13 - i * 24.5, 0, 0.98)


def boss_desk(c, t, hands_tr):
    desk(c, 700, 935, 935, col=(0.22, 0.2, 0.2))
    # his trophy waits on the desk until 7.1
    if t < 6.95:
        trophy(c, 838, 935, 0.9)
    # stacks: left stack grows with what arrives; after 14.5 a wall fills the desk in front of him
    cols = []
    if t >= 14.5:
        k = seg(t, 14.6, 17.3)
        for j, x in enumerate((770, 818, 866, 914)):
            hmax = 11 + (j % 2)
            cols.append((x, int(lerp(0, hmax, clamp(k * 1.35 - j * 0.1)))))
    for x, n in cols:
        for i in range(n):
            bundle(c, x, 935 - 13 - i * 24.5, 0, 0.98)
    if t >= 15.0:
        glow(c, 820, 800, 220, CASH, 0.08)


# ---------------------------------------------------------------- manager
MX = [(0.0, MGR_X0), (3.55, MGR_X0), (4.15, 432), (4.75, 432), (5.35, MGR_X0), (6.0, MGR_X0), (6.75, 640), (8.3, 640),
      (9.3, 440), (13.5, 440), (14.4, MGR_X0), (T, MGR_X0)]
SEATED = [(0.0, 3.2), (5.6, 5.95), (14.65, T + 1)]


def mgr_x(t):
    for (t0, a), (t1, b) in zip(MX, MX[1:]):
        if t0 <= t <= t1:
            return lerp(a, b, ease(seg(t, t0, t1))), (b - a) / max(1e-6, t1 - t0) if a != b and t0 < t < t1 else 0.0
    return MX[-1][1], 0.0


def mgr_sit(t):
    """1 seated, 0 standing (0.3 s blends)"""
    v = 0.0
    for a, b in SEATED:
        v = max(v, ease(seg(t, a - 0.3, a)) if t < a else (1 - ease(seg(t, b, b + 0.3))))
    return v


def mgr_has_trophy(t):
    return 7.8 <= t < 10.0


def manager(c, t):
    x, v = mgr_x(t)
    sit = mgr_sit(t)
    face = 1 if v >= 0 else -1
    if 3.55 <= t < 5.4 and v == 0: face = -1
    if 9.3 <= t < 13.5: face = -1
    if 6.75 <= t < 8.3: face = 1
    moving = abs(v) > 1
    ph = x * 0.05
    st = standp(x, face, 0.08, ph=ph if moving else None, hands=((-14 - 12 * math.sin(ph), 62), (14 + 12 * math.sin(ph), 62)) if moving else None)
    se = seatp(x, 1076, 1, 0.08, ((28, 52), (36, 48)))
    p = mixp(st, se, sit)
    # grabs one bundle off the belt (0.35 to 1.2) and puts it on his stack
    if t < 1.5:
        k1 = ease(seg(t, 0.3, 0.55)); k2 = ease(seg(t, 0.65, 1.25))
        bp = belt_pt((MGR_X0 - 28 - B0[0]) / (B1[0] - B0[0]))
        tgt = (lerp(bp[0], 652, k2), lerp(bp[1] - 16, 990, k2) - 40 * math.sin(math.pi * k2))
        p = sethands(p, [tgt, (tgt[0] + 14, tgt[1] - 2)], k1 * (1 - ease(seg(t, 1.25, 1.5))))
    # leans over the worker's desk and puts down two coins
    if 4.15 <= t < 4.75:
        k = math.sin(math.pi * seg(t, 4.15, 4.75))
        p = standp(x, -1, lerp(0.08, 0.75, k), hands=((lerp(14, 52, k), lerp(62, 70, k)), (lerp(14, 58, k), lerp(62, 70, k))), crouch=16 * k)
    # reaches up for the trophy
    if 7.2 <= t < 8.3:
        k = ease(seg(t, 7.2, 7.7))
        p = standp(x, 1, lerp(0.08, 0.2, k), hands=((lerp(14, 40, k), lerp(62, -26, k)), (lerp(14, 48, k), lerp(62, -22, k))))
    # holds it while walking down, hands it to the worker
    if 7.8 <= t < 10.0:
        hold = ((36, 10), (44, 8))
        if 9.3 <= t < 10.0:
            k = ease(seg(t, 9.3, 9.75)); hold = ((lerp(36, 70, k), lerp(10, 20, k)), (lerp(44, 78, k), lerp(8, 18, k)))
        if t >= 8.3:
            p = standp(x, face, 0.1 if not moving else 0.12, ph=ph if moving else None, hands=hold)
    # claps for him
    if 10.8 <= t < 13.4:
        k = ease(seg(t, 10.8, 11.1)) * (1 - ease(seg(t, 13.1, 13.4)))
        cl = abs(math.sin((t - 10.8) * 9.5)) * 14
        p = standp(x, -1, 0.06, hands=((lerp(14, 32, k), lerp(62, 26, k) - cl * 0), (lerp(14, 32, k) + cl * k, lerp(62, 26, k))))
    chair(c, MGR_X0 - 8, 1090, 1)
    # his own stack on the side table
    desk(c, 615, 690, 1000, col=(0.19, 0.18, 0.19))
    n = 3 + (1 if t > 1.25 else 0)
    for i in range(n):
        bundle(c, 652, 1000 - 13 - i * 24.5, 0, 0.98)
    J = fig(c, p["hip"], p["sh"], p["hands"], p["feet"], S, belly=15, tie=BLUE, face=face, smile=0.7 if 10.8 <= t < 13.6 else 0.0)
    # what he carries
    if 0.55 <= t < 1.25:
        h = J["hands"][0]; bundle(c, h[0] + 6, h[1] - 4, 0)
    if 3.6 <= t < 4.45:
        h = J["hands"][0]; coin(c, h[0], h[1] + 4, 8); coin(c, h[0] + 10, h[1] + 6, 8)
    if mgr_has_trophy(t):
        h = J["hands"]; trophy(c, (h[0][0] + h[1][0]) / 2, (h[0][1] + h[1][1]) / 2 + 24, 0.9)
    return J


# ---------------------------------------------------------------- worker
def worker(c, t):
    face = 1
    hx, hy = WK_HIP
    typing_speed = 11 if t < 12.6 else 17
    tp = t * typing_speed
    kb = ((244, 1026), (262, 1026))
    base = seatp(hx, hy, face, 0.42)
    tap = [(kb[0][0] + 4 * math.sin(tp), kb[0][1] - 6 * max(0, math.sin(tp))), (kb[1][0] + 4 * math.sin(tp * 1.3 + 1), kb[1][1] - 6 * max(0, math.sin(tp + 2)))]
    p = sethands(base, tap)
    sm = 0.0
    # takes the trophy (9.7 to 10.1), holds it up beaming (10.1 to 11.6), sets it down (11.6 to 12.2)
    if 9.55 <= t < 12.4:
        k1 = ease(seg(t, 9.55, 9.95)); k2 = ease(seg(t, 10.1, 10.6)); k3 = ease(seg(t, 11.6, 12.2))
        lean = lerp(0.42, 0.2, k1) - 0.15 * k2 + 0.3 * k3
        p = seatp(hx, hy, face, lean)
        rx = (lerp(300, 236, k2), lerp(990, 872, k2) + 6 * math.sin(t * 8) * k2 * (1 - k3))
        if k3 > 0: rx = (lerp(rx[0], TROPHY_SPOT[0] - 8, k3), lerp(rx[1], TROPHY_SPOT[1] - 36, k3))
        start = tap[0]
        tgt = (lerp(start[0], rx[0], k1), lerp(start[1], rx[1], k1))
        back = ease(seg(t, 12.2, 12.4))
        p = sethands(p, [(tgt[0] - 10, tgt[1] + 2), (tgt[0] + 10, tgt[1] - 2)])
        if back > 0: p = sethands(p, tap, back)
    if t >= 10.0:
        sm = ease(seg(t, 10.0, 10.3))
    chair(c, hx - 10, hy + 14, face)
    J = fig(c, p["hip"], p["sh"], p["hands"], p["feet"], S, belly=0, face=face, smile=sm)
    if 10.0 <= t < 12.0:
        h = J["hands"]; trophy(c, (h[0][0] + h[1][0]) / 2, (h[0][1] + h[1][1]) / 2 + 24, 0.9)
    if 10.15 <= t < 11.9:
        k = seg(t, 10.15, 11.9)
        hd = J["head"]
        for i in range(8):
            a = i * math.pi / 4 + k * 1.5; r = 60 + 50 * ((k * 3 + i * 0.13) % 1)
            c.set_source_rgba(1, 0.85, 0.35, 0.8 * (1 - ((k * 3 + i * 0.13) % 1))); c.arc(hd[0] + 20 + math.cos(a) * r, hd[1] - 20 + math.sin(a) * r, 4, 0, 2 * math.pi); c.fill()
    return J


def worker_desk(c, t):
    desk(c, 198, 392, 1035)
    # keyboard and monitor
    c.set_source_rgb(0.5, 0.51, 0.56); rr(c, 226, 1026, 60, 9, 3); c.fill()
    c.set_source_rgb(0.18, 0.18, 0.2); rr(c, 292, 946, 58, 66, 6); c.fill()
    c.set_source_rgba(0.35, 0.55, 0.9, 0.35 + 0.1 * math.sin(t * 3)); rr(c, 298, 952, 46, 52, 4); c.fill()
    c.set_source_rgb(0.3, 0.31, 0.34); c.rectangle(316, 1012, 10, 23); c.fill()
    # two coins appear when the manager puts them down
    if t >= 4.45:
        k = eob(seg(t, 4.45, 4.7))
        coin(c, COINS[0], COINS[1] - 9 - 4 * (1 - k), 8.5, 1.0, 0.0)
        coin(c, COINS[0] + 18, COINS[1] - 9, 8.5, 1.0, 0.0)
        if t < 5.4: glow(c, COINS[0] + 8, COINS[1] - 8, 30, GOLD, 0.4 * (1 - seg(t, 4.5, 5.4)))
    if t >= 12.0:
        trophy(c, TROPHY_SPOT[0], TROPHY_SPOT[1], 1.0, plaque=True)


def draw(c, t):
    cx, cy, z = cam(t)
    c.save(); c.translate(540, 960); c.scale(z, z); c.translate(-cx, -cy)
    room(c, t)
    manager_behind = True
    worker(c, t)
    worker_desk(c, t)
    front = mgr_sit(t) < 0.5
    if not front:
        manager(c, t)
    belt(c, t)
    if front:
        manager(c, t)
    boss_back(c, t)
    boss(c, t)
    boss_desk(c, t, None)
    # small YOU tag under the worker's desk, only in the wide shots
    wide = clamp((1.55 - z) / 0.3)
    if wide > 0:
        text(c, "YOU", 262, 1215, 34, WHITE, wide, "bold")
    c.restore()


EP = {"seconds": T, "draw": draw, "music": "m05_ambient_piano.mp3", "music_vol": 0.5, "mark": "",
      "sfx": [(0.8, "coin", 0.12), (1.6, "coins_pour", 0.12), (2.5, "coins_pour", 0.1), (4.45, "coin", 0.35), (4.55, "coin", 0.25),
              (7.6, "whoosh", 0.1), (9.75, "whoosh", 0.1), (10.2, "chest", 0.2), (12.1, "stomp", 0.1),
              (14.6, "coins_pour", 0.18), (15.8, "coins_pour", 0.18), (17.0, "register", 0.2), (18.5, "coin", 0.3)]}
