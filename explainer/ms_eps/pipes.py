"""Remake of @thoughtlinevisuals Df2UEKtIbee (20 s, 13K likes) "Buckets vs pipes": two floors, SAME 24 HOURS. TWO WAYS.
Top, WORKING FOR MONEY (9 TO 5 JOB tag): a grey man carries two buckets on a yoke from a tap to his barrel, trip after
trip, the barrel creeps up and stalls; Year 10 his back gives out ("MY BACK..."). Bottom, BUILDING ASSETS: a man
hammers pipes one by one (REAL ESTATE, CONTENT, SIDE BUSINESS, INVESTMENTS) that all drain into his barrel; Year 5 he
goes to bed while it keeps filling; Year 10 the barrel overflows, a geyser shoots up through the floor and smashes the
bucket man's barrel ($0, "MY SAVINGS!!"). He works for money. His money works for him. End: Stop carrying buckets.
Start building pipes.
Our differences: stick figures, the pipes carry liquid gold (money = gold), the EXPENSES bucket leaks the whole time,
our numbers, a teal tie for the builder, a small example numbers note."""
import math
import numpy as np
import cairocffi as cairo
from ms import stick, coin, glow, label, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text
import arena as A

T = 20.0
TOP = (380, 840); BOT = (870, 1350)
RED = (0.95, 0.32, 0.34); GREEN = (0.35, 0.92, 0.55); TEAL = (0.3, 0.88, 0.75); PALE = (0.7, 0.72, 0.77)
WATER = (0.35, 0.65, 1.0); WOOD = (0.5, 0.32, 0.16); WOOD2 = (0.36, 0.22, 0.1)
S = 1.3
BX = 772                                   # both barrels
PERIODS = [(0.0, "DAY 1"), (3.4, "YEAR 1"), (6.6, "YEAR 3"), (9.6, "YEAR 5"), (11.9, "YEAR 10")]
TOPV = [(0.0, 0), (1.7, 0), (2.2, 2400), (4.8, 2400), (5.3, 4800), (7.9, 4800), (8.4, 7200)]
BOTV = [(0.0, 0), (3.0, 0), (3.4, 1900), (6.6, 11800), (9.6, 61500), (11.9, 138000), (13.6, 251000), (15.2, 472000), (20, 498000)]
PIPES = [("REAL ESTATE", (1.0, 0.62, 0.2), 0.3, 3.0, 150), ("CONTENT", (1.0, 0.45, 0.68), 3.8, 6.1, 420),
         ("SIDE BUSINESS", (0.4, 0.65, 1.0), 6.8, 8.0, 230), ("INVESTMENTS", (0.35, 0.92, 0.55), 8.4, 9.5, 520)]
COLLAPSE = 12.3
GEYSER = 13.6; SMASH = 13.85


def keyval(keys, t):
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t0 <= t < t1:
            return lerp(v0, v1, ease(seg(t, t0, t1)) if v1 != v0 and t1 - t0 < 1 else seg(t, t0, t1))
    return keys[-1][1]


def period(t):
    cur = PERIODS[0]
    for p in PERIODS:
        if t >= p[0]: cur = p
    return cur


def floors(c, t):
    for (y0, fy), tint, ln, nm in ((TOP, (0.16, 0.08, 0.09), RED, "WORKING FOR MONEY"), (BOT, (0.06, 0.13, 0.1), GREEN, "BUILDING ASSETS")):
        c.set_source_rgb(*tint); c.rectangle(0, y0, 1080, fy - y0 + 10); c.fill()
        for x in range(0, 1080, 54):
            c.set_source_rgba(0, 0, 0, 0.16); c.rectangle(x, y0, 3, fy - y0); c.fill()
        for sx in (270, 540, 810):
            g = cairo.LinearGradient(0, y0, 0, fy); g.add_color_stop_rgba(0, 1, 1, 0.9, 0.09); g.add_color_stop_rgba(1, 1, 1, 0.9, 0)
            c.set_source(g); c.move_to(sx - 20, y0); c.line_to(sx + 20, y0); c.line_to(sx + 100, fy); c.line_to(sx - 100, fy); c.close_path(); c.fill()
        c.set_source_rgb(0.06, 0.06, 0.08); c.rectangle(0, fy, 1080, 22); c.fill()
        c.set_source_rgba(*ln, 0.95); c.rectangle(0, fy - 2, 1080, 4); c.fill()
        c.set_source_rgba(*ln, 0.6); c.rectangle(0, y0, 1080, 3); c.fill()
        text(c, nm, 560, y0 + 52, 34, WHITE, 1, "anton")
    # 9 TO 5 tag
    A.font(c, 20, "bold"); w = c.text_extents("9 TO 5 JOB")[4] + 26
    A.rr(c, 70, TOP[0] + 24, w, 38, 10); c.set_source_rgb(0.1, 0.06, 0.07); c.fill_preserve(); c.set_source_rgba(*RED, 0.9); c.set_line_width(2.5); c.stroke()
    label(c, "9 TO 5 JOB", 70 + w / 2, TOP[0] + 50, 20, WHITE)


def barrel(c, x, fy, frac, liq, val, vcol, a=1.0, glowk=0.0):
    w, h = 140, 160
    if glowk > 0: glow(c, x, fy - h / 2, 200, GOLD, 0.35 * glowk)
    c.save(); c.translate(x, fy - h)
    A.rr(c, -w / 2, 0, w, h, 16); c.set_source_rgba(*WOOD, a); c.fill()
    if frac > 0:
        c.save(); A.rr(c, -w / 2 + 8, 8, w - 16, h - 16, 10); c.clip()
        c.set_source_rgba(*liq, 0.9 * a); c.rectangle(-w / 2, h - 8 - (h - 16) * min(1, frac), w, h); c.fill(); c.restore()
    for yy in (26, h - 30):
        c.set_source_rgba(*WOOD2, a); c.rectangle(-w / 2, yy, w, 9); c.fill()
    for xx in (-30, 0, 30):
        c.set_source_rgba(0, 0, 0, 0.18 * a); c.rectangle(xx - 1, 0, 3, h); c.fill()
    s = f"${int(val):,}"
    A.font(c, 26, "bold"); tw = c.text_extents(s)[4] + 22
    A.rr(c, -tw / 2, h / 2 - 22, tw, 42, 10); c.set_source_rgba(0.04, 0.05, 0.06, 0.92 * a); c.fill_preserve(); c.set_source_rgba(*vcol, a); c.set_line_width(2); c.stroke()
    text(c, s, 0, h / 2 + 9, 26, vcol, a, "bold")
    c.restore()


def bubble(c, s, x, y, k):
    if k <= 0: return
    sc = eob(min(1, k * 1.0)); al = min(1, k * 3)
    c.save(); c.translate(x, y); c.scale(sc, sc)
    A.font(c, 30, "bold"); w = c.text_extents(s)[4] + 36
    A.rr(c, -w / 2, -28, w, 54, 16); c.set_source_rgba(1, 1, 1, al); c.fill()
    c.move_to(w / 2 - 50, 24); c.line_to(w / 2 - 30, 46); c.line_to(w / 2 - 20, 24); c.fill()
    text(c, s, 0, 11, 30, (0.08, 0.08, 0.1), al, "bold")
    c.restore()


def walk_feet(x, fy, ph, stride=26, lift=16):
    return ((x + stride * math.sin(ph), fy - lift * max(0, math.cos(ph))), (x - stride * math.sin(ph), fy - lift * max(0, -math.cos(ph))))


# ---------------- top floor: the bucket carrier ----------------
WK = [(0.0, 420, "walk"), (1.5, 660, "pour"), (2.2, 660, "walk"), (3.2, 220, "fill"), (3.6, 220, "walk"), (4.6, 660, "pour"),
      (5.3, 660, "walk"), (6.3, 220, "fill"), (6.7, 220, "walk"), (7.7, 660, "pour"), (8.4, 660, "walk"), (9.4, 220, "fill"),
      (9.8, 220, "slow"), (11.8, 560, "stagger"), (COLLAPSE, 560, "down"), (99, 560, "down")]


def worker_state(t):
    for (t0, x0, st), (t1, x1, _) in zip(WK, WK[1:]):
        if t0 <= t < t1:
            k = seg(t, t0, t1)
            if st in ("walk", "slow"):
                return lerp(x0, x1, ease(k) if st == "walk" else k), st, k, t0, t1
            return x0, st, k, t0, t1
    return 560, "down", 1, 0, 0


def bucket(c, hx, hy, tilt, nm, fill, leak, t):
    """bucket hanging from (hx, hy) on a rope; tilt rotates it (pour)"""
    c.save(); c.translate(hx, hy); c.rotate(tilt)
    c.set_source_rgb(0.75, 0.75, 0.78); c.set_line_width(3); c.move_to(0, 0); c.line_to(0, 34); c.stroke()
    c.move_to(-26, 34); c.line_to(26, 34); c.line_to(20, 86); c.line_to(-20, 86); c.close_path()
    c.set_source_rgb(0.62, 0.66, 0.72); c.fill()
    if fill > 0:
        c.move_to(-24 + 4 * (1 - fill), 86 - 50 * fill); c.line_to(24 - 4 * (1 - fill), 86 - 50 * fill); c.line_to(20, 84); c.line_to(-20, 84); c.close_path()
        c.set_source_rgb(*WATER); c.fill()
    c.restore()
    if abs(tilt) < 0.3:
        A.font(c, 17, "bold"); w = c.text_extents(nm)[4] + 14
        A.rr(c, hx - w / 2, hy + 90, w, 26, 7); c.set_source_rgb(*(RED if nm == "EXPENSES" else (0.25, 0.5, 0.9))); c.fill()
        label(c, nm, hx, hy + 109, 17, WHITE)
    if leak:
        for j in range(3):
            ph = (t * 1.6 + j / 3) % 1
            c.set_source_rgba(*WATER, 0.9 * (1 - ph)); c.arc(hx + 6, hy + 90 + ph * 120, 4, 0, 6.3); c.fill()


def worker(c, t):
    y0, fy = TOP
    x, st, k, t0, t1 = worker_state(t)
    hiph = 84 * S
    pour = 0.0
    if st == "pour":
        pour = math.sin(math.pi * k) if k < 1 else 0
    if st in ("walk", "slow"):
        sp = 9.5 if st == "walk" else 6
        ph = t * sp; feet = walk_feet(x, fy, ph, 26 if st == "walk" else 16)
        bob = abs(math.sin(ph)) * 6; lean = 0.08 if st == "walk" else 0.3
    elif st == "stagger":
        ph = t * 4; feet = walk_feet(x, fy, ph, 10, 6); bob = 4 * math.sin(t * 18); lean = 0.32 + 0.08 * math.sin(t * 9)
    elif st == "down":
        feet = None; bob = 0; lean = 0
    else:
        feet = ((x - 18, fy), (x + 18, fy)); bob = 0; lean = 0.05 + 0.12 * pour
    if st == "down":
        kk = ease(seg(t, COLLAPSE, COLLAPSE + 0.35))
        hip = (x, lerp(fy - hiph, fy - 58, kk)); lean_v = lerp(0.35, 0.6, kk)
        sh = (hip[0] + math.sin(lean_v) * 98, hip[1] - math.cos(lean_v) * 98)
        feet = ((x - 70, fy - 2), (x + 50, fy - 2))
        hands = ((sh[0] - 6, fy - 4 - 30 * (1 - kk)), (sh[0] + 30, fy - 4 - 30 * (1 - kk)))
        J = stick(c, hip, sh, hands, feet, S, PALE, lbend=(1, 1), abend=(1, -1))
        # buckets on the floor, spilt
        for bxp, nm, rot in ((x - 150, "SALARY", -1.45), (x + 150, "EXPENSES", 1.45)):
            c.save(); c.translate(bxp, fy - 30); c.rotate(rot * kk)
            c.move_to(-26, -30); c.line_to(26, -30); c.line_to(20, 22); c.line_to(-20, 22); c.close_path(); c.set_source_rgb(0.62, 0.66, 0.72); c.fill(); c.restore()
        pk = ease(seg(t, COLLAPSE + 0.2, COLLAPSE + 1.0))
        c.save(); c.translate(x, fy + 2); c.scale(1, 0.12); c.arc(0, 0, 260 * pk, 0, 6.3); c.restore(); c.set_source_rgba(*WATER, 0.5); c.fill()
        hd = J["head"]
        for j in range(3):   # sweat
            ph = (t * 1.2 + j / 3) % 1
            c.set_source_rgba(0.6, 0.85, 1, 0.9 * (1 - ph)); c.arc(hd[0] + 26 + j * 6, hd[1] - 10 + ph * 40, 4, 0, 6.3); c.fill()
        return hd
    hip = (x, fy - hiph + bob)
    sh = (hip[0] + math.sin(lean) * 98, hip[1] - math.cos(lean) * 98)
    # yoke on the shoulders
    yl, yr = (sh[0] - 105, sh[1] - 4 + 6), (sh[0] + 105, sh[1] - 4 + 6)
    tip = pour * 0.35
    yr = (yr[0], yr[1] + 30 * tip); yl = (yl[0], yl[1] - 30 * tip)
    hands = ((sh[0] - 55, lerp(yl[1], yr[1], 0.24) - 2), (sh[0] + 55, lerp(yl[1], yr[1], 0.76) - 2))
    if feet is None: feet = ((x - 18, fy), (x + 18, fy))
    full = 1.0
    if st == "fill": full = ease(k)
    elif st == "walk" and t0 in (2.2, 5.3, 8.4): full = 0.0
    elif st == "pour": full = 1 - ease(seg(k, 0.35, 0.8))
    J = stick(c, hip, sh, hands, feet, S, PALE, lbend=(-1, -1), abend=(1, 1))
    c.set_source_rgb(0.55, 0.38, 0.2); c.set_line_width(9); c.set_line_cap(1); c.move_to(*yl); c.line_to(*yr); c.stroke()
    bucket(c, yl[0], yl[1], 0, "EXPENSES", max(0.0, 1.0 if full > 0 else 0.15) * (0.75 if st != "fill" else full), True, t)
    bucket(c, yr[0], yr[1], -1.9 * pour, "SALARY", full, False, t)
    if st == "pour" and 0.3 < k < 0.85:   # stream into the barrel
        c.set_source_rgba(*WATER, 0.85); c.set_line_width(12); c.move_to(yr[0] + 40, yr[1] + 40); c.curve_to(yr[0] + 60, yr[1] + 70, BX - 20, fy - 190, BX - 10, fy - 150); c.stroke()
    if st == "fill":   # tap runs
        c.set_source_rgba(*WATER, 0.8); c.set_line_width(10); c.move_to(118, fy - 238); c.line_to(118, yl[1] + 60); c.stroke()
    return J["head"]


def tap(c):
    fy = TOP[1]
    c.set_source_rgb(0.5, 0.52, 0.57); c.rectangle(0, fy - 262, 120, 24); c.fill()
    c.rectangle(104, fy - 262, 24, 34); c.fill()
    c.set_source_rgb(*RED); c.rectangle(96, fy - 276, 40, 12); c.fill()


# ---------------- bottom floor: the pipe builder ----------------
PY = [968, 990, 1012, 1034]
DX = [735, 760, 785, 810]


def pipe_progress(i, t):
    nm, col, a, b, lx = PIPES[i]
    return clamp((t - a) / (b - a))


def pipe_path(i, p):
    """horizontal from x=0 to DX, then down to the barrel top"""
    top = BOT[1] - 160
    L1 = DX[i]; L2 = top - PY[i]; L = (L1 + L2) * p
    pts = [(0, PY[i])]
    if L <= L1:
        pts.append((L, PY[i])); return pts, (L, PY[i]), False
    pts.append((L1, PY[i])); pts.append((L1, PY[i] + (L - L1))); return pts, (L1, PY[i] + L - L1), True


def pipes(c, t):
    for i, (nm, col, a, b, lx) in enumerate(PIPES):
        p = pipe_progress(i, t)
        if p <= 0: continue
        pts, end, _ = pipe_path(i, p)
        for w, cc in ((18, (0.05, 0.05, 0.07)), (13, col)):
            c.set_line_width(w); c.set_line_join(1); c.set_source_rgb(*cc); c.move_to(*pts[0])
            for q in pts[1:]: c.line_to(*q)
            c.stroke()
        c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(3); c.move_to(pts[0][0], pts[0][1] - 3); c.line_to(pts[1][0], pts[1][1] - 3); c.stroke()
        for jx in range(90, int(min(end[0], DX[i])), 150):   # joints
            c.set_source_rgb(*[v * 0.7 for v in col]); c.rectangle(jx - 5, PY[i] - 9, 10, 18); c.fill()
        if end[0] > lx + 60 or p >= 1:
            A.font(c, 16, "bold"); w = c.text_extents(nm)[4] + 14
            A.rr(c, lx - w / 2, PY[i] - 11, w, 22, 6); c.set_source_rgb(0.06, 0.06, 0.08); c.fill()
            label(c, nm, lx, PY[i] + 6, 16, WHITE)
        if p >= 1:   # gold drips into the barrel, faster over time
            rate = 1.2 + 0.25 * (t - b)
            for j in range(3):
                ph = (t * rate + j / 3 + i * 0.21) % 1
                coin(c, DX[i], BOT[1] - 160 + ph * 40, 7, 1 - ph, t * 8 + j)


def builder_x(t):
    xs = []
    for i, (nm, col, a, b, lx) in enumerate(PIPES):
        if a <= t < b:
            pts, end, down = pipe_path(i, pipe_progress(i, t))
            return clamp(end[0] - 70, 80, 640), "build", end
    gaps = [(3.0, 3.8, 640), (6.1, 6.8, 640), (8.0, 8.4, 640)]
    for a, b, x0 in gaps:
        if a <= t < b:
            return lerp(x0, 80, ease(seg(t, a, b))), "walk", None
    if t < 0.3: return 80, "idle", None
    if t < 9.9: return 640, "idle", None
    if t < 10.7: return lerp(640, 300, ease(seg(t, 9.9, 10.7))), "walk", None
    return 300, "sleep", None


def bed(c, t):
    k = eob(seg(t, 9.6, 9.95))
    if k <= 0: return
    fy = BOT[1]
    c.save(); c.translate(270, fy); c.scale(k, k)
    c.set_source_rgb(0.45, 0.3, 0.15); c.rectangle(-150, -70, 14, 70); c.rectangle(136, -46, 14, 46); c.fill()
    c.set_source_rgb(0.9, 0.9, 0.93); A.rr(c, -140, -64, 280, 34, 8); c.fill()
    c.set_source_rgb(0.98, 0.98, 1); A.rr(c, -134, -92, 70, 30, 12); c.fill()
    c.restore()


def builder(c, t):
    fy = BOT[1]
    x, st, end = builder_x(t)
    hiph = 84 * S
    if st == "sleep":
        k = ease(seg(t, 10.7, 11.1))
        hy = lerp(fy - hiph, fy - 100, k)
        hip = (lerp(x, 300, k), hy)
        sh = (lerp(hip[0], hip[0] - 98, k), lerp(hy - 98, hy - 4, k))
        feet = ((lerp(x - 18, 400, k), lerp(fy, fy - 104, k)), (lerp(x + 18, 404, k), lerp(fy, fy - 98, k)))
        hands = ((sh[0] + 30, sh[1] + 20), (sh[0] + 50, sh[1] + 14))
        J = stick(c, hip, sh, hands, feet, S, WHITE, lbend=(-1, -1), abend=(1, 1))
        if k > 0.6:   # blanket and zzz
            c.set_source_rgba(*TEAL, 0.95); A.rr(c, 190, fy - 128, 230, 42, 12); c.fill()
            for j in range(3):
                ph = (t * 0.6 + j / 3) % 1
                text(c, "z", J["head"][0] + 20 + ph * 40, J["head"][1] - 40 - ph * 70, 26 + 14 * ph, WHITE, (1 - ph) * 0.9, "anton")
        return
    walking = st == "walk"
    ph = t * 10
    feet = walk_feet(x, fy, ph) if walking else ((x - 20, fy), (x + 20, fy))
    hip = (x, fy - hiph + (abs(math.sin(ph)) * 6 if walking else 0))
    sh = (hip[0] + 6, hip[1] - 98)
    if st == "build":
        sw = math.sin(t * 16)
        hx, hy = end[0] - 8, end[1] + 30 + 24 * sw
        hands = ((sh[0] - 30, sh[1] + 50), (hx - 10 + 6 * sw, min(hy, sh[1] + 40)))
    else:
        hands = ((sh[0] - 34, sh[1] + 58), (sh[0] + 34, sh[1] + 58))
    J = stick(c, hip, sh, hands, feet, S, WHITE, lbend=(-1, -1), abend=(1, -1))
    # tie
    c.set_source_rgb(*TEAL); c.move_to(sh[0] - 6, sh[1] + 4); c.line_to(sh[0] + 6, sh[1] + 4); c.line_to(sh[0] + 2, sh[1] + 40); c.line_to(sh[0] - 2, sh[1] + 40); c.close_path(); c.fill()
    # hammer
    hx, hy = J["hands"][1]
    ang = -0.6 + (0.5 * math.sin(t * 16) if st == "build" else 0.6)
    c.save(); c.translate(hx, hy); c.rotate(ang)
    c.set_source_rgb(0.55, 0.38, 0.2); c.rectangle(-4, -46, 8, 50); c.fill()
    c.set_source_rgb(0.7, 0.72, 0.78); c.rectangle(-16, -56, 32, 14); c.fill()
    c.restore()
    if st == "build" and math.sin(t * 16) < -0.85:
        for j in range(5):
            a = j * 1.25 + t
            c.set_source_rgba(1, 0.85, 0.4, 0.9); c.set_line_width(3)
            c.move_to(end[0] + math.cos(a) * 10, end[1] + math.sin(a) * 10); c.line_to(end[0] + math.cos(a) * 24, end[1] + math.sin(a) * 24); c.stroke()


# ---------------- geyser ----------------
def geyser(c, t):
    if t < GEYSER: return
    top_y = lerp(BOT[1] - 160, 420, eout(seg(t, GEYSER, SMASH)))
    wob = math.sin(t * 20) * 4
    g = cairo.LinearGradient(BX - 40, 0, BX + 40, 0)
    g.add_color_stop_rgba(0, 0.85, 0.55, 0.1, 0.9); g.add_color_stop_rgba(0.5, 1, 0.92, 0.55, 1); g.add_color_stop_rgba(1, 0.85, 0.55, 0.1, 0.9)
    glow(c, BX, (top_y + BOT[1]) / 2, 260, GOLD, 0.3)
    c.set_source(g); c.move_to(BX - 30 + wob, BOT[1] - 160); c.line_to(BX - 24 - wob, top_y); c.line_to(BX + 24 + wob, top_y); c.line_to(BX + 30 - wob, BOT[1] - 160); c.close_path(); c.fill()
    for j in range(16):   # spray of coins at the top
        ph = (t * 1.1 + j / 16) % 1
        a = -math.pi / 2 + (j / 15 - 0.5) * 2.2
        px = BX + math.cos(a) * 160 * ph; py = top_y + math.sin(a) * 120 * ph + 260 * ph * ph
        coin(c, px, py, 8, 1 - ph, t * 6 + j)
    if t > SMASH - 0.1:   # broken slab between the floors
        c.set_source_rgb(0.03, 0.03, 0.04)
        for side in (-1, 1):
            c.move_to(BX + side * 34, TOP[1] - 4); c.line_to(BX + side * 70, TOP[1] + 6); c.line_to(BX + side * 40, TOP[1] + 26); c.close_path(); c.fill()


def planks(c, t):
    if t < SMASH: return
    u = t - SMASH
    rnd = np.random.RandomState(3)
    for j in range(7):
        vx = rnd.uniform(-420, 420); vy = rnd.uniform(-650, -300); r0 = rnd.uniform(0, 3)
        px = BX + vx * u; py = TOP[1] - 80 + vy * u + 900 * u * u
        py = min(py, TOP[1] - 8)
        if py >= TOP[1] - 8: px = BX + vx * min(u, 1.1)
        c.save(); c.translate(px, py); c.rotate(r0 + u * (6 if py < TOP[1] - 8 else 0))
        c.set_source_rgb(*WOOD); c.rectangle(-42, -8, 84, 16); c.fill(); c.set_source_rgb(*WOOD2); c.rectangle(-42, -8, 84, 4); c.fill()
        c.restore()
    if u < 0.5:
        c.set_source_rgba(1, 0.95, 0.7, 0.8 * (1 - u / 0.5)); c.arc(BX, TOP[1] - 90, 60 + 300 * u, 0, 6.3); c.fill()


def header(c, t):
    if t < 15.2:
        st, nm = period(t)
        a = 1 - ease(seg(t, 14.9, 15.2))
        pop = eob(seg(t, st, st + 0.3))
        c.save(); c.translate(540, 262); c.scale(0.85 + 0.15 * pop, 0.85 + 0.15 * pop)
        text(c, nm, 0, 0, 62, WHITE, a, "anton"); c.restore()
        text(c, "SAME 24 HOURS. TWO WAYS.", 540, 322, 30, GOLD, a, "bold")
    else:
        text(c, "He works for money.", 540, 270, 48, WHITE, ease(seg(t, 15.2, 15.5)), "bold")
        text(c, "His money works for him.", 540, 330, 44, GREEN, ease(seg(t, 15.8, 16.1)), "bold")


def draw(c, t):
    z = 1 + 0.035 * ease(seg(t, 0, T)) + 0.02 * eob(seg(t, SMASH, SMASH + 0.4)) * (1 - seg(t, SMASH + 0.4, SMASH + 1.2))
    shake = 6 * math.sin(t * 60) * (1 - seg(t, SMASH, SMASH + 0.5)) if t > SMASH else 0
    c.save(); c.translate(540 + shake, 880); c.scale(z, z); c.translate(-540, -880)
    c.set_source_rgb(0.05, 0.05, 0.08); c.paint()
    floors(c, t)
    tap(c)
    # top barrel
    if t < SMASH:
        v = keyval(TOPV, t)
        barrel(c, BX, TOP[1], 0.12 + 0.5 * v / 7200, WATER, v, WHITE)
    else:
        A.font(c, 30, "bold")
        k = eob(seg(t, SMASH + 0.2, SMASH + 0.5))
        A.rr(c, BX - 175, TOP[1] - 110, 110, 48, 12); c.set_source_rgba(*RED, k); c.fill()
        text(c, "$0", BX - 120, TOP[1] - 74, 32, WHITE, k, "anton")
    hd = worker(c, t)
    # bottom
    bed(c, t)
    pipes(c, t)
    vb = keyval(BOTV, t)
    barrel(c, BX, BOT[1], 0.08 + 0.92 * min(1, vb / 251000), GOLD, vb, GREEN, 1, ease(seg(t, 9.6, 12)))
    if 12.4 < t:   # overflow over the rim
        for j in range(8):
            ph = (t * 0.9 + j / 8) % 1; side = -1 if j % 2 else 1
            coin(c, BX + side * (70 + 40 * ph), BOT[1] - 170 + ph * ph * 160, 8, 1 - ph * 0.6, t * 5 + j)
    builder(c, t)
    geyser(c, t)
    planks(c, t)
    if 12.45 < t < 13.6:
        bubble(c, "MY BACK...", hd[0] - 70, hd[1] - 90, seg(t, 12.45, 12.75) * (1 - seg(t, 13.4, 13.6)))
    if t > SMASH + 0.15:
        bubble(c, "MY SAVINGS!!", hd[0] - 70, hd[1] - 90, seg(t, SMASH + 0.15, SMASH + 0.45))
    c.restore()
    header(c, t)
    e = ease(seg(t, 17.0, 17.4))
    if e > 0:
        c.set_source_rgba(0.02, 0.03, 0.03, 0.86 * e); c.paint()
        glow(c, 540, 900, 420 + 60 * math.sin(t * 2.5), GREEN, 0.18 * e)
        for j in range(22):   # coins raining softly behind the words
            ph = (t * 0.35 + j * 0.137) % 1
            coin(c, 90 + (j * 211) % 820, 260 + ph * 1100, 12, e * 0.8 * math.sin(math.pi * ph), t * 4 + j)
        zz = 1 + 0.08 * ease(seg(t, 17, 20))
        c.save(); c.translate(540, 900); c.scale(zz, zz); c.translate(-540, -900)
        text(c, "Stop carrying buckets.", 540, 860, 60, WHITE, e, "bold")
        text(c, "Start building pipes.", 540, 950, 64, GREEN, ease(seg(t, 17.5, 17.9)), "bold")
        c.restore()
        label(c, "Example numbers. Not financial advice.", 540, 1060, 22, GREY, ease(seg(t, 17.9, 18.3)))


def _sfx():
    s = [(2.0, "whoosh", 0.12), (5.0, "whoosh", 0.12), (8.0, "whoosh", 0.12)]
    for nm, col, a, b, lx in PIPES:
        s += [(a + 0.1, "dig", 0.14), (b - 0.2, "coin", 0.2)]
    s += [(3.4, "register", 0.15), (6.6, "register", 0.15), (9.6, "register", 0.15), (10.9, "sigh", 0.15),
          (COLLAPSE + 0.1, "stomp", 0.35), (12.6, "sigh", 0.3), (12.6, "coins_pour", 0.2), (GEYSER, "whoosh", 0.4),
          (SMASH, "crash", 0.55), (SMASH + 0.05, "crack", 0.3), (14.4, "coins_pour", 0.3), (17.0, "whoosh", 0.15)]
    return s


EP = {"seconds": T, "draw": draw, "music": "m02_lofi_focus.mp3", "music_vol": 0.45, "mark": "", "sfx": _sfx()}
