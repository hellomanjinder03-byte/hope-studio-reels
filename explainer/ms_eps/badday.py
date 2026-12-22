"""Remake of @soulmatevisuals DHGlSF2KfMB (7 s, 542K shares, 2.58M likes, 56M views) ONE BAD DAY IS NOT A BAD LIFE.
Original beats: black screen, title 'One bad day'. A thin red stock line falls in steps from top left to bottom right;
a small white figure, head low, stands on one step, walks down to the next and stops. A red glow pulses down the line.
The camera eases out, a green line appears at the bottom of the fall and the camera ZOOMS OUT fast: the red fall
shrinks to a tiny dip at a peak on a long green line that keeps rising to the top right; the figure is a speck.
A glowing green line joins the title: 'is not a bad life'. The green line keeps drawing up and right to the end.
Our version (small changes only): same zoom and same figure; the red steps get small labels as the pulse hits them
(LOST JOB, BIG BILL, BAD TRADE), the green line is a 10 year net worth line (a YEAR 1 to YEAR 10 axis fades in on the
zoom out) and a quiet 'zoom out.' closes it. 9 s so it loops."""
import math
import numpy as np
from ms import person, glow, seg, ease, eout, clamp, lerp, WHITE, text

T = 9.0
RED = (1.0, 0.16, 0.36); GREEN = (0.2, 1.0, 0.62); GREYT = (0.55, 0.57, 0.62)

# ---------- the world line (x = days, y = screen style, up is negative) ----------
rnd = np.random.RandomState(7)
pre = [(0.0, 0.0)]
x, y = 0.0, 0.0
while x < 590:
    x += rnd.uniform(9, 16)
    y -= rnd.uniform(-14, 24) * 0.85 + 0.0
    pre.append((x, y))
# bend the pre line so it ends exactly on the peak (596, -500)
k0 = -500.0 / pre[-1][1] if pre[-1][1] else 1
pre = [(px * 596.0 / pre[-1][0], py * k0) for px, py in pre]
red = [(596.0, -500.0)]
x, y = 596.0, -500.0
STEPS = []
for i in range(8):
    x += 3.2; y += 0.3; red.append((x, y)); STEPS.append((x - 1.6, y - 0.15))   # flat middle
    x += 1.2; y += 5.0; red.append((x, y))
RED_END = red[-1]
post = [RED_END]
x, y = RED_END
while x < 1000:
    x += rnd.uniform(8, 14)
    y -= rnd.uniform(-12, 28) * 0.9
    post.append((x, y))
kp = (-1100 - RED_END[1]) / (post[-1][1] - RED_END[1])
post = [(px, RED_END[1] + (py - RED_END[1]) * kp) for px, py in post]
DROPS = [red[4], red[8], red[12]]          # where the labels sit
LABS = ["LOST JOB", "BIG BILL", "BAD TRADE"]


def y_at(pts, x):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return lerp(y0, y1, (x - x0) / max(1e-6, x1 - x0))
    return pts[-1][1]


# ---------- camera ----------
Z0, Z1, Z2 = 26.0, 22.0, 0.8
REV = 3.3
FIG_A, FIG_B = STEPS[2], STEPS[3]


def fig_x(t):
    return lerp(FIG_A[0], FIG_B[0], ease(seg(t, 1.25, 2.55)))


def cam(t):
    if t < REV:
        z = lerp(Z0, Z1, seg(t, 0, REV))
        fx = lerp(FIG_A[0], FIG_B[0], ease(seg(t, 0.8, 3.0)))
        cx, cy = fx + 2.5, y_at(red, fx) - 1.0
        return z, (cx, cy), (540, 820)
    k = ease(seg(t, REV, 8.2))
    z = math.exp(lerp(math.log(Z1), math.log(Z2), k))
    fx = FIG_B[0]; f = (fx, y_at(red, fx) - 1.0)
    sx = lerp(540 - 2.5 * Z1, 540 + (f[0] - 500) * Z2, k); sy = lerp(820, 820 + (f[1] + 560) * Z2, k)
    return z, (f[0] - (sx - 540) / z, f[1] - (sy - 820) / z), (540, 820)


def S(p, cm):
    z, (cx, cy), (ox, oy) = cm
    return (ox + (p[0] - cx) * z, oy + (p[1] - cy) * z)


def polyline(c, pts, col, a, cm, w=4.0):
    sp = [S(p, cm) for p in pts]
    for lw, al in ((w * 5, 0.10), (w * 2.4, 0.22), (w, 1.0)):
        c.set_source_rgba(*col, a * al); c.set_line_width(lw)
        c.move_to(*sp[0])
        for q in sp[1:]:
            c.line_to(*q)
        c.stroke()


def draw(c, t):
    cm = cam(t)
    z = cm[0]
    rv = ease(seg(t, REV - 0.1, REV + 0.5))
    # green before the peak fades in on the reveal
    if rv > 0:
        polyline(c, pre, GREEN, rv, cm)
    # green after the fall draws on, up and to the right, until the end
    dk = ease(seg(t, REV - 0.3, 8.7))
    xend = lerp(RED_END[0], 1000, dk)
    xx = RED_END[0]
    while xx < xend:   # never let the head run up into the titles or off the right edge
        sx_, sy_ = S((xx, y_at(post, xx)), cm)
        if sy_ < 480 or sx_ > 990:
            xend = xx; break
        xx += 0.4
    if xend > RED_END[0] + 0.01:
        pts = [p for p in post if p[0] <= xend] + [(xend, y_at(post, xend))]
        polyline(c, pts, GREEN, 1.0, cm)
        hx, hy = S(pts[-1], cm)
        glow(c, hx, hy, 70, GREEN, 0.45)
    polyline(c, red, RED, 1.0, cm)
    # red pulse sliding down the steps (the bad day happening)
    if t < REV + 0.3:
        pk = seg(t, 0.35, 3.1)
        n = len(red) - 1; f = pk * n; i = min(n - 1, int(f)); r = f - i
        px = lerp(red[i][0], red[i + 1][0], r); py = lerp(red[i][1], red[i + 1][1], r)
        sx, sy = S((px, py), cm)
        glow(c, sx, sy, 90, RED, 0.75 * (1 - seg(t, REV, REV + 0.3)))
    # labels on the steps, one at a time, as the pulse hits them
    for j, (d, s_) in enumerate(zip(DROPS, LABS)):
        t0 = 0.35 + 2.75 * (4 * (j + 1)) / (len(red) - 1) - 0.1
        a = ease(seg(t, t0, t0 + 0.25)) * (1 - ease(seg(t, t0 + 0.85, t0 + 1.05))) if j < 2 else \
            ease(seg(t, t0, t0 + 0.25)) * (1 - ease(seg(t, REV + 0.1, REV + 0.4)))
        if a > 0:
            sx, sy = S(d, cm)
            text(c, s_, sx - 40, sy + 70 + 12 * (1 - eout(seg(t, t0, t0 + 0.3))), 40, RED, a, "bold", "r")
    # the figure, head low
    fx = fig_x(t); fy = y_at(red, fx)
    walk = 1.25 < t < 2.55
    ph = (t - 1.25) * 7.0
    sw = math.sin(ph) * 0.45 if walk else 0.0
    P = {"lean": 0.1, "head": 0.55, "legL": (0.05 + sw, 0.1 * abs(sw)), "legR": (-0.05 - sw, 0.1 * abs(sw)),
         "armL": (-0.12 - sw * 0.4, 0.15), "armR": (0.12 + sw * 0.4, 0.15)}
    s = 0.062 * z
    if t > 2.55:   # small sigh: shoulders drop and rise
        P["head"] = 0.55 + 0.12 * math.sin(seg(t, 2.6, 3.4) * math.pi)
    hx, hy = S((fx, fy), cm)
    if s > 0.06:
        bob = abs(math.sin(ph)) * 4 * s if walk else 0
        person(c, hx, hy - 84 * s - bob, s, P, WHITE)
    else:
        c.set_source_rgb(*WHITE); c.arc(hx, hy - 4, 2.5, 0, 6.3); c.fill()
    # 10 year bracket under the line fades in on the zoom out
    ax = ease(seg(t, 7.7, 8.3))
    if ax > 0:
        x0, _ = S((0, 0), cm); x1, _ = S((1000, 0), cm)
        c.set_source_rgba(*GREYT, 0.7 * ax); c.set_line_width(3)
        c.move_to(x0, 1300); c.line_to(x0, 1316); c.line_to(x1, 1316); c.line_to(x1, 1300); c.stroke()
        text(c, "10 YEARS", (x0 + x1) / 2, 1360, 30, GREYT, ax, "bold")
    # titles
    text(c, "One bad day", 540, 330, 62, WHITE, 1.0, "bold")
    sa = ease(seg(t, 4.0, 4.6))
    if sa > 0:
        glow(c, 540, 400, 300, GREEN, 0.16 * sa)
        text(c, "is not a bad life", 540, 410 + 10 * (1 - sa), 64, GREEN, sa, "bold")
    za = ease(seg(t, 6.9, 7.5))
    if za > 0:
        text(c, "zoom out.", 540, 490, 36, (0.8, 0.82, 0.86), za, "bold")


EP = {"seconds": T, "draw": draw, "music": "m05_ambient_piano.mp3", "music_vol": 0.55, "mark": "",
      "sfx": [(1.4, "stomp", 0.05), (2.2, "stomp", 0.05), (2.7, "sigh", 0.10), (REV, "whoosh", 0.22)]}
