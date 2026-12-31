"""The lizard drops its tail (remake of @financialmindlab DeWbz0cBk9l, 11,822 shares / 30,682 likes, 516K views, 55 s
calm voice over nature shots and a chart). Same structure: the tail still wriggling, the lizard already gone; it dropped
it on purpose (break points, snap, the tail fools the hunter); your stop loss is the tail; most traders won't let go,
so the market takes the whole lizard; losses don't heal evenly (10 needs 11.1, 50 needs 100, 90 needs 900); the bounce
after the stop is the trap, the lizard never goes back for its tail; small cut, still alive. Ours: a drawn gold lizard
on our black gold chart stage, a dark paw for the market, the stop line as the break point, a recovery table that
counts up live. Maths checked: needed gain = loss / (1 - loss). Brian calm."""
import math
import cairocffi as cairo
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box
from split_eps.kit30 import stage, counter
from arena import stamp
from split_eps.scripts31 import LIZARD

CAP = {"en": LIZARD["cap"]}
SKIN = (0.95, 0.72, 0.20)
DARK = (0.55, 0.38, 0.06)


def tail_pts(x, y, s, T, wig, length=1.0, ang=0.0):
    pts = []
    n = 14
    for i in range(n + 1):
        u = i / n
        px = x - (150 * length) * u * s * math.cos(ang)
        py = y + (150 * length) * u * s * math.sin(ang) + wig * 26 * s * u * math.sin(T * 14 - u * 6)
        pts.append((px, py))
    return pts


def draw_tail(c, pts, s, a=1.0):
    n = len(pts) - 1
    for i in range(n):
        w = (16 - 13 * i / n) * s
        c.set_source_rgba(*SKIN, a); c.set_line_width(w); c.set_line_cap(1)
        c.move_to(*pts[i]); c.line_to(*pts[i + 1]); c.stroke()
    for i in range(1, n, 3):   # stripes
        c.arc(pts[i][0], pts[i][1], 3 * s, 0, 2 * math.pi); c.set_source_rgba(*DARK, a); c.fill()


def lizard(c, x, y, s, T, walk=0.0, tail=1.0, wig=0.0, a=1.0, look=0.0):
    """body centred at x,y facing right; tail 1 = attached, 0 = stump (regrows with values between)"""
    c.save()
    st = math.sin(T * 10) * walk
    # legs
    c.set_source_rgba(*SKIN, a); c.set_line_width(9 * s); c.set_line_cap(1)
    for lx, ph in ((40, 0), (-40, math.pi)):
        for side in (-1, 1):
            sw = 18 * s * math.sin(T * 10 + ph + (0 if side > 0 else math.pi)) * walk
            c.move_to(x + lx * s, y); c.line_to(x + lx * s + 22 * s * (1 if lx > 0 else -1) + sw, y + side * 34 * s); c.stroke()
    # body
    c.save(); c.translate(x, y + 2 * st); c.scale(1, .42)
    g = cairo.RadialGradient(0, -20 * s, 0, 0, 0, 90 * s)
    g.add_color_stop_rgba(0, 1.0, .88, .45, a); g.add_color_stop_rgba(1, *SKIN, a)
    c.arc(0, 0, 80 * s, 0, 2 * math.pi); c.set_source(g); c.fill(); c.restore()
    for i in range(4):
        c.arc(x - 45 * s + i * 30 * s, y - 6 * s, 5 * s, 0, 2 * math.pi); c.set_source_rgba(*DARK, a); c.fill()
    # head
    hx = x + 92 * s; hy = y - 6 * s + 2 * st
    c.save(); c.translate(hx, hy); c.rotate(-0.15 * look); c.scale(1, .62)
    c.arc(0, 0, 34 * s, 0, 2 * math.pi); c.set_source_rgba(*SKIN, a); c.fill(); c.restore()
    ex = hx + (10 - 20 * look) * s
    c.arc(ex, hy - 10 * s, 7 * s, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
    c.arc(ex + 2 * s * (1 - 2 * look), hy - 10 * s, 3.5 * s, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    # tail (attached part)
    if tail > 0.02:
        pts = tail_pts(x - 75 * s, y + 4 * s, s, T, wig, tail)
        draw_tail(c, pts, s, a)
    else:
        c.arc(x - 78 * s, y + 4 * s, 9 * s, 0, 2 * math.pi); c.set_source_rgba(*DARK, a); c.fill()
    c.restore()


def paw(c, x, y, k, grip=0.0):
    """the market: a dark paw coming down from above to (x, y)"""
    if k <= 0: return
    yy = y - 420 * (1 - eout(k))
    c.set_source_rgba(.18, .16, .22, .97); c.set_line_width(80); c.set_line_cap(1)
    c.move_to(x, yy - 500); c.line_to(x, yy - 40); c.stroke()
    c.arc(x, yy, 62, 0, 2 * math.pi); c.fill()
    for i in range(4):
        a = math.pi * (.15 + .23 * i)
        tx, ty = x + 66 * math.cos(a) * (1 - .3 * grip), yy + 40 + 30 * math.sin(a) * (1 - .4 * grip)
        c.arc(tx, ty, 20, 0, 2 * math.pi); c.set_source_rgba(.18, .16, .22, .97); c.fill()
        c.arc(tx, ty + 4, 9, 0, 2 * math.pi); c.set_source_rgba(.85, .45, .55, .9); c.fill()
    text(c, "MARKET", x, yy - 120, 30, WHITE, .9 * min(1, k), "anton")


def spark(c, x, y, k):
    if k <= 0 or k >= 1: return
    for i in range(10):
        a = i * math.pi / 5; r = 20 + 90 * eout(k)
        c.set_source_rgba(*GOLD, 1 - k); c.set_line_width(6)
        c.move_to(x + r * .5 * math.cos(a), y + r * .5 * math.sin(a)); c.line_to(x + r * math.cos(a), y + r * math.sin(a)); c.stroke()


def ground(c, y=1180):
    stage(c, (110, 600, 970, 1250))
    c.set_source_rgba(*GOLD, .35); c.set_line_width(3); c.move_to(110, y); c.line_to(970, y); c.stroke()


def drop_scene(c, T, t_snap, x0=600, y=1110, walk_after=True):
    """paw grabs the tail; snap at t_snap (seconds into the beat); tail stays and wriggles, lizard walks off"""
    dt = T - t_snap
    s = 1.15
    lx = x0 + (max(0, dt) * 110 if walk_after else 0)
    tail_x = x0 - 75 * s
    if dt < 0:
        lizard(c, lx, y, s, T, walk=0, tail=1, wig=.25)
    else:
        pts = tail_pts(tail_x, y + 4 * s, s, T, 1.0)
        draw_tail(c, pts, s)
        lizard(c, lx, y, s, T, walk=1 if walk_after else 0, tail=0)
        spark(c, tail_x, y, clamp(dt / .5))
    return tail_x - 80, y


def b0(x):
    c, T = x.c, x.T
    ground(c)
    # payoff on frame 1: the tail already wriggles on the ground, the lizard already leaving
    pts = tail_pts(420, 1110, 1.15, T, 1.0)
    draw_tail(c, pts, 1.15)
    lizard(c, min(740, 620 + 50 * T), 1110, 1.15, T, walk=1 if 620 + 50 * T < 740 else .3, tail=0)
    c.set_source_rgba(*DN, .9); c.set_line_width(4); c.set_dash([14, 10]); c.move_to(130, 1180); c.line_to(950, 1180); c.stroke(); c.set_dash([])
    pill(c, "THE TAIL = YOUR STOP LOSS", 540, 700, 1, DN, WHITE, 34, 14)
    pill(c, "STILL ALIVE", min(810, 690 + 50 * T), 1000, clamp(.4 + T), UP, INK, 26, 12)


def b1(x):
    c, T = x.c, x.T
    ground(c)
    ts = x.ws("snap"); kp = clamp(x.f / max(.05, ts))
    s = 1.15; X0, Y0 = 560, 1110
    if x.f < ts:
        lizard(c, X0, Y0, s, T, walk=0, tail=1, wig=.2, look=.3)
        paw(c, X0 - 75 * s - 100, Y0 - 10, kp, grip=kp)
    else:
        dt = (x.f - ts) * 6
        pts = tail_pts(X0 - 75 * s, Y0 + 4 * s, s, T, 1.0)
        draw_tail(c, pts, s)
        paw(c, X0 - 75 * s - 100, Y0 - 10 - 160 * clamp(dt / 3), 1, grip=1)
        lizard(c, min(770, X0 + 90 * dt), Y0, s, T, walk=1 if X0 + 90 * dt < 770 else .3, tail=0)
        spark(c, X0 - 75 * s, Y0, clamp(dt / 1.2))
        stamp(c, "SNAP", 760, 830, clamp(dt / .6), GOLD, 90)
    pill(c, "BUILT IN BREAK POINT", 700, 680, x.k(x.ws("grabs"), .1), GOLD, INK, 28, 12)
    pill(c, "ALIVE", 780, 980, x.k(x.ws("alive"), .1), UP, INK, 28, 12)


R = (150, 640, 930, 1150)


def chart(c, pts, k, col=GOLD):
    from split_eps.kit30 import chart_line
    return chart_line(c, R, pts, k, col)


def yv(v):
    return R[3] - v * (R[3] - R[1])


def b2(x):
    c, T = x.c, x.T
    stage(c, (110, 600, 970, 1250))
    P = [(0, .55), (.15, .62), (.3, .58), (.45, .5), (.6, .42), (.75, .33), (.9, .3), (1, .31)]
    kc = clamp(.25 + x.f * 1.0)
    ex, ey = chart(c, P, kc, DN if kc > .5 else GOLD)
    # entry and stop lines
    ye, ys = yv(.6), yv(.35)
    c.set_source_rgba(*WHITE, .8); c.set_line_width(3); c.set_dash([10, 8]); c.move_to(150, ye); c.line_to(930, ye); c.stroke()
    c.set_source_rgba(*DN, .95); c.move_to(150, ys); c.line_to(930, ys); c.stroke(); c.set_dash([])
    text(c, "ENTRY", 920, ye - 12, 24, WHITE, 1, "bold", "r")
    ks = x.k(x.ws("exit"), .1)
    pill(c, "STOP LOSS = AUTOMATIC EXIT", 540, ys + 60, clamp(.3 + ks), DN, WHITE, 28, 12)
    hit = ey >= ys - 4
    lizard(c, 300, ye - 30, .7, T, walk=0, tail=0 if hit else 1, wig=.3)
    if hit:
        pts = tail_pts(300 - 52, ys - 8, .7, T, 1.0); draw_tail(c, pts, .7)
        stamp(c, "SMALL CUT", 620, 1220, 1, GOLD, 54)
    else:
        c.set_source_rgba(*SKIN, .5); c.set_line_width(3); c.move_to(250, ye - 26); c.line_to(250, ys); c.stroke()
    pill(c, "PICKED BEFORE THE TRADE", 540, 690, x.k(x.ws("before"), .1), GOLD, INK, 26, 12)


def b3(x):
    c, T = x.c, x.T
    stage(c, (110, 600, 970, 1250))
    P = [(0, .7), (.2, .62), (.4, .5), (.6, .36), (.8, .2), (1, .06)]
    kc = clamp(.15 + x.f * 1.0)
    ex, ey = chart(c, P, kc, DN)
    # the stop keeps moving down: "give it room"
    moves = clamp((x.f - .1) / .45) * 3
    sv = .55 - .14 * min(3, moves)
    ys = yv(sv)
    c.set_source_rgba(*DN, .95); c.set_line_width(3); c.set_dash([10, 8]); c.move_to(150, ys); c.line_to(930, ys); c.stroke(); c.set_dash([])
    text(c, "STOP MOVED", 920, ys - 12, 24, DN, 1, "bold", "r")
    for i in range(int(min(3, moves))):
        c.set_source_rgba(*DN, .3); c.set_line_width(2); y_old = yv(.55 - .14 * i); c.move_to(150, y_old); c.line_to(930, y_old); c.stroke()
    kw = x.k(x.ws("market"), .25)
    ly = 760 + 380 * eout(kw)
    lizard(c, 300, ly, .7, T, walk=.3 * (1 - kw), tail=1 + .6 * min(3, moves) / 3, wig=.5)
    if kw > 0:
        paw(c, 300, ly - 20, clamp(kw * 2), grip=1)
        stamp(c, "WHOLE LIZARD", 640, 1010, kw, DN, 54)
    bal = 100 - 50 * eout(kw)
    counter(c, f"ACCOUNT {bal:.0f}%", 700, 720, 48, DN if bal < 90 else WHITE, 1)
    pill(c, "GIVE IT ROOM?", 560, 1215, clamp(x.k(x.ws("room"), .1)) * (1 - kw), WHITE, INK, 26, 12)


def b4(x):
    c, T = x.c, x.T
    stage(c, (110, 600, 970, 1250))
    text(c, "LOSE", 270, 680, 40, DN, 1, "anton"); text(c, "NEED BACK", 680, 680, 40, UP, 1, "anton")
    rows = [(10, 11.1, "10"), (50, 100, "50"), (90, 900, "90")]
    for i, (lo, need, w) in enumerate(rows):
        y = 790 + i * 150
        k = clamp(.35 + x.k(x.ws(w), .15)) if i == 0 else x.k(x.ws(w), .15)
        if k <= 0: continue
        text(c, f"{lo}%", 270, y + 20, 64, DN, k, "anton")
        bw = 360 * min(1, need / 900) ** .5 * eout(k)
        rr(c, 470, y - 34, max(10, bw), 60, 14); c.set_source_rgba(*UP, .85 * k); c.fill()
        v = need * eout(clamp(k * 1.2))
        s = f"{v:.1f}%" if need < 20 else f"{v:,.0f}%"
        text(c, s, 470 + max(10, bw) + 20 if bw < 230 else 470 + bw - 20, y + 20, 52, WHITE if bw >= 230 else UP, k, "anton", "l" if bw < 230 else "r")
    pill(c, "LOSSES DON'T HEAL EVENLY", 540, 1215, clamp(.3 + x.k(0, .1)), GOLD, INK, 28, 12)


def b5(x):
    c, T = x.c, x.T
    stage(c, (110, 600, 970, 1250))
    P = [(0, .7), (.25, .55), (.45, .36), (.55, .34), (.75, .55), (1, .78)]
    kc = clamp(.25 + x.f * 1.05)
    ex, ey = chart(c, P, kc, UP if kc > .55 else DN)
    ys = yv(.38)
    c.set_source_rgba(*DN, .95); c.set_line_width(3); c.set_dash([10, 8]); c.move_to(150, ys); c.line_to(930, ys); c.stroke(); c.set_dash([])
    text(c, "STOP HIT", 160, ys + 36, 24, DN, 1, "bold", "l")
    pts = tail_pts(560, ys + 40, .8, T, 1.0); draw_tail(c, pts, .8)
    pill(c, "THE TRAP", 470, ys + 110, x.k(x.ws("trap"), .1), DN, WHITE, 30, 12)
    kl = clamp(.2 + x.f)
    lizard(c, 520 + 230 * eout(kl), 1200, .6, T, walk=1, tail=0)
    pill(c, "NEVER GO BACK FOR IT", 640, 690, x.k(x.ws("never"), .1), GOLD, INK, 28, 12)


def b6(x):
    c, T = x.c, x.T
    ground(c)
    grow = clamp(.2 + x.f * .9)
    lizard(c, 300 + 120 * x.f, 1110, 1.0, T, walk=1, tail=grow * .7)
    pill(c, "SMALL CUT, STILL ALIVE", 540, 1000, clamp(.4 + x.k(0, .1)), UP, INK, 32, 12)
    save_box(c, x.k(x.ws("Save"), .1), 760)


EP = {"voice": {"en": "lizard_en"}, "cap": CAP, "hook": {"en": ["A LIZARD DROPS ITS OWN TAIL", "YOUR STOP LOSS SHOULD TOO"]},
      "foot": {"en": "Example chart, not live data. Education only, not financial advice."},
      "gap": 0.24, "icons": False, "music": "m05_ambient_piano.mp3",
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True}
