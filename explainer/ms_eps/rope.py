"""Remake of @mimovisuals DgitkjLBPId (30 s, 284K shares, 950K likes, 14.6M views) WHO KNEW YOU WHEN YOU HAD NOTHING?
Original beats: title 'WHO KNEW YOU / WHEN YOU HAD NOTHING?'. A tall slanted dark wall with steps BROKE, FIRST JOB,
SIDE HUSTLE, BUSINESS, DEBT (labels light up as he passes). He climbs a rope up the face; she stands at the bottom
holding the rope (coil at her feet). A rich man in a top hat walks in, shows a glowing gold coin: 'COME WITH ME.'
She: 'NO.' He leaves. He climbs to DEBT, slips and falls back to FIRST JOB; she holds the rope. Night, moon: he climbs
slowly; she sits and still holds. The rich man returns with a gold bag: 'LAST CHANCE.' She does not even look; he
leaves. The sky turns to sunrise, the camera rises with him past DEBT to COMEBACK and SUCCESS at the top, where a
glowing door waits. He hauls her up the rope, they hug, hearts: 'SHE KNEW HIM / BEFORE THE FIRST WIN.' Zoom out:
'WHO KNEW / YOU THEN?'.
Our version (small changes only): our own wall and colours, a NET WORTH counter that climbs with him ($0, $1,800 ...
falls to -$9,000 at DEBT, then $120,000 at the top), and the rich man's offer is a growing pile of cash and coins."""
import math
import numpy as np
import cairocffi as cairo
from ms import stick, glow, label, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text, coin, pile
import arena as A

T = 30.0
PINK = (1.0, 0.42, 0.62); DRESS = (0.95, 0.38, 0.58); HAIR = (0.16, 0.14, 0.16); ORANGE = (1.0, 0.66, 0.28)
SUIT = (0.38, 0.38, 0.44); RED = (0.95, 0.3, 0.32); GREEN = (0.4, 0.95, 0.6)
TOP = 2100.0                                   # wall height
FALL0, FALL1 = 9.2, 9.75
LABS = [("BROKE", 150), ("FIRST JOB", 470), ("SIDE HUSTLE", 790), ("BUSINESS", 1080), ("DEBT", 1340), ("COMEBACK", 1760), ("SUCCESS", TOP - 60)]
SHE_X = 400.0


def keys(ks, t):
    if t <= ks[0][0]: return ks[0][1]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t0 <= t < t1:
            k = ease(seg(t, t0, t1))
            return tuple(lerp(a, b, k) for a, b in zip(v0, v1)) if isinstance(v0, tuple) else lerp(v0, v1, k)
    return ks[-1][1]


def face_x(y):
    return 560.0 + (-y) * 0.19


ANCHOR = (face_x(-TOP) + 6, -TOP)
HAND0 = (SHE_X + 36, -112.0)


def rope_x(y, base=HAND0):
    k = (y - base[1]) / (ANCHOR[1] - base[1])
    return lerp(base[0], ANCHOR[0], k)


# climber hip height over time
H_KEYS = [(0.0, 330.0), (3.6, 560.0), (7.0, 1000.0), (FALL0, 1330.0)]
H_NIGHT = [(FALL1 + 0.5, 520.0), (13.0, 700.0), (16.0, 1000.0), (19.8, TOP - 40)]


def climber_h(t):
    if t < FALL0:
        return keys(H_KEYS, t)
    if t < FALL1:
        k = seg(t, FALL0, FALL1); return lerp(1330.0, 500.0, k * k)
    if t < FALL1 + 0.5:
        k = seg(t, FALL1, FALL1 + 0.5); return 500.0 + 20 * math.sin(math.pi * k)
    return keys(H_NIGHT, t)


def worth(t):
    if t < FALL0:
        h = climber_h(t)
        pts = [(150, 0), (470, 1800), (790, 2400), (1080, 15000), (1330, 15000)]
        for (h0, v0), (h1, v1) in zip(pts, pts[1:]):
            if h0 <= h < h1: return lerp(v0, v1, seg(h, h0, h1))
        return 0 if h < 150 else 15000
    if t < FALL1 + 0.2:
        return lerp(15000, -9000, seg(t, FALL0, FALL1))
    return keys([(FALL1 + 0.2, -9000.0), (16.0, 0.0), (18.4, 40000.0), (19.8, 120000.0)], t)


# ------------------------------------------------------------------ figures
def girl_extras(c, J, s, face, a=1.0):
    shp, hp = J["sh"], J["hip"]
    ux, uy = shp[0] - hp[0], shp[1] - hp[1]
    m = (lerp(hp[0], shp[0], 0.62), lerp(hp[1], shp[1], 0.62))
    px, py = -uy, ux; L = math.hypot(px, py) or 1; px, py = px / L, py / L
    c.set_source_rgba(*DRESS, a)
    c.move_to(m[0] + px * 12 * s, m[1] + py * 12 * s); c.line_to(m[0] - px * 12 * s, m[1] - py * 12 * s)
    c.line_to(hp[0] - px * 34 * s - ux * 0.25, hp[1] - py * 34 * s - uy * 0.25)
    c.line_to(hp[0] + px * 34 * s - ux * 0.25, hp[1] + py * 34 * s - uy * 0.25); c.close_path(); c.fill()
    hd = J["head"]
    c.set_source_rgba(*HAIR, a)
    c.arc(hd[0] - face * 4 * s, hd[1] - 6 * s, 18 * s, math.pi * 0.95, math.pi * 2.05); c.fill()
    c.save(); c.translate(hd[0] - face * 20 * s, hd[1] - 4 * s); c.rotate(-face * 0.5)
    c.scale(1, 1.7); c.arc(0, 6 * s, 9 * s, 0, 2 * math.pi); c.restore(); c.fill()


def lb(face): return (-1, -1) if face > 0 else (1, 1)
def ab(face): return (1, -1) if face > 0 else (-1, 1)


def climber(c, h, ph, s=1.0, col=WHITE, girl=False, base=HAND0):
    y = -h
    hip = (face_x(y) - 64 * s, y)
    ys = y - 92 * s
    sh = (rope_x(ys, base) + 16 * s, ys)
    sw = math.sin(ph)
    hy1 = ys - 40 * s - 22 * s * sw; hy2 = ys - 40 * s + 22 * s * sw
    hands = ((rope_x(hy1, base), hy1), (rope_x(hy2, base) + 2, hy2))
    fy1 = y + 46 * s + 16 * s * sw; fy2 = y + 46 * s - 16 * s * sw
    feet = ((face_x(fy1) - 2, fy1), (face_x(fy2) - 2, fy2))
    J = stick(c, hip, sh, hands, feet, s, col, lbend=(-1, -1), abend=(1, -1))
    if girl: girl_extras(c, J, s, 1)
    return J


def she_stand(c, t, mode, s=0.92):
    """she holds the rope at the bottom: mode 'hold', 'yank', 'sit'"""
    x = SHE_X; fy = 0.0
    if mode == "sit":
        hip = (x - 20, fy - 40); sh = (hip[0] + 30, hip[1] - 82)
        feet = ((x + 50, fy), (x + 64, fy))
        lbd = (1, 1)
    else:
        lean = -0.18 if mode == "hold" else -0.42
        hip = (x - (10 if mode == "yank" else 0), fy - 84 * s + (12 if mode == "yank" else 0))
        sh = (hip[0] + math.sin(lean) * 96 * s + 6 * math.sin(t * 1.3), hip[1] - math.cos(lean) * 96 * s)
        feet = ((x - 22, fy), (x + 26, fy))
        lbd = (-1, -1)
    hands = ((HAND0[0] - 4, HAND0[1] + 6), (HAND0[0] - 22, HAND0[1] + 18))
    if mode == "sit":
        hands = ((HAND0[0] - 4, HAND0[1] + 50), (HAND0[0] - 20, HAND0[1] + 60))
    J = stick(c, hip, sh, hands, feet, s, WHITE, lbend=lbd, abend=(1, -1))
    girl_extras(c, J, s, 1)
    return J


def stand(c, x, fy, face, s=1.0, hands=None, lean=0.04, col=WHITE, girl=False, walkph=None):
    if walkph is not None:
        p = walkph
        feet = ((x + 24 * s * math.sin(p), fy - 12 * max(0, math.cos(p))), (x - 24 * s * math.sin(p), fy - 12 * max(0, -math.cos(p))))
        hip = (x, fy - 84 * s + abs(math.sin(p)) * 4)
    else:
        feet = ((x - 16 * s, fy), (x + 16 * s, fy)); hip = (x, fy - 84 * s)
    sh = (hip[0] + face * math.sin(lean) * 96 * s, hip[1] - math.cos(lean) * 96 * s)
    if hands is None:
        sw = math.sin(walkph) * 18 if walkph is not None else 0
        hands = ((-14 + sw, 62), (14 - sw, 62))
    hs = tuple((sh[0] + face * dx * s, sh[1] + dy * s) for dx, dy in hands)
    J = stick(c, hip, sh, hs, feet, s, col, lbend=lb(face), abend=ab(face))
    if girl: girl_extras(c, J, s, face)
    return J


def tophat(c, J, s=1.0):
    hx, hy = J["head"]
    c.set_source_rgb(0.08, 0.08, 0.1)
    c.rectangle(hx - 26 * s, hy - 20 * s, 52 * s, 7 * s); c.fill()
    c.rectangle(hx - 16 * s, hy - 54 * s, 32 * s, 36 * s); c.fill()
    c.set_source_rgb(0.75, 0.2, 0.25); c.rectangle(hx - 16 * s, hy - 26 * s, 32 * s, 6 * s); c.fill()
    # suit jacket
    sh, hp = J["sh"], J["hip"]
    c.set_source_rgb(0.12, 0.12, 0.15); c.move_to(sh[0] - 18, sh[1] + 4); c.line_to(sh[0] + 18, sh[1] + 4)
    c.line_to(hp[0] + 22, hp[1] + 10); c.line_to(hp[0] - 22, hp[1] + 10); c.close_path(); c.fill()
    c.set_source_rgb(1, 1, 1); c.move_to(sh[0] - 5, sh[1] + 6); c.line_to(sh[0] + 5, sh[1] + 6); c.line_to(sh[0], sh[1] + 30); c.close_path(); c.fill()


def bubble(c, s, x, y, k, size=26, fg=WHITE, bg=(0.05, 0.05, 0.06)):
    if k <= 0: return
    sc = eob(min(1, k * 1.6)); al = min(1, k * 4)
    A.font(c, size, "bold"); w = c.text_extents(s)[4] + 30
    x = clamp(x, 70 + w / 2, 920 - w / 2)
    c.save(); c.translate(x, y); c.scale(sc, sc)
    A.rr(c, -w / 2, -size * 0.95, w, size * 1.75, 8); c.set_source_rgba(*bg, 0.95 * al); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, 0.45 * al); c.set_line_width(2); c.stroke()
    text(c, s, 0, size * 0.38, size, fg, al, "bold")
    c.restore()


def bub(c, s, t, t0, t1, x, y, size=26, fg=WHITE):
    if t0 <= t <= t1:
        bubble(c, s, x, y, seg(t, t0, t0 + 0.3) * (1 - seg(t, t1 - 0.25, t1)), size, fg)


def heart(c, x, y, r, a):
    c.save(); c.translate(x, y); c.scale(r / 10, r / 10)
    c.move_to(0, 4); c.curve_to(-12, -4, -6, -14, 0, -7); c.curve_to(6, -14, 12, -4, 0, 4); c.close_path()
    c.set_source_rgba(1, 0.4, 0.6, a); c.fill(); c.restore()


def cash(c, x, y, rot=0.0, a=1.0, s=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.set_source_rgba(0.3, 0.62, 0.36, a); c.rectangle(-26, -12, 52, 24); c.fill()
    c.set_source_rgba(0.62, 0.9, 0.6, a); c.set_line_width(2); c.rectangle(-22, -8, 44, 16); c.stroke()
    c.arc(0, 0, 5, 0, 6.3); c.stroke(); c.restore()


def offer(c, x, t, t0, t1, big):
    """the rich man's cash pile grows while he waits"""
    k = ease(seg(t, t0, t0 + 1.6)) * (1 - ease(seg(t, t1 - 0.5, t1)))
    if k <= 0: return
    n = int((10 if not big else 22) * k)
    rnd = np.random.RandomState(4 if big else 2)
    glow(c, x, -30, 130 + 80 * big, GOLD, 0.35 * k)
    for j in range(n):
        cash(c, x + rnd.uniform(-50, 50) * (1 + big * 0.6), -12 - j * (7 if not big else 6), rnd.uniform(-0.3, 0.3), 1.0, 1.0)
    for j in range(int(n * 0.7)):
        coin(c, x + rnd.uniform(-70, 70) * (1 + big * 0.5), -10 - rnd.uniform(0, 30), 10, 1.0, t * 3 + j)


# ------------------------------------------------------------------ scene
CAM = [(0.0, (640.0, -510.0, 0.75)), (7.0, (660.0, -540.0, 0.75)), (FALL0, (700.0, -600.0, 0.68)), (FALL1 + 0.4, (650.0, -510.0, 0.76)),
       (12.0, (640.0, -500.0, 0.76)), (15.0, (660.0, -530.0, 0.76)), (16.6, (720.0, -980.0, 0.8)), (19.8, (900.0, -1830.0, 0.86)),
       (21.0, (1000.0, -1960.0, 1.0)), (23.6, (1010.0, -1990.0, 1.02)), (26.7, (1040.0, -2040.0, 1.25)), (28.8, (820.0, -990.0, 0.42)),
       (30.0, (820.0, -980.0, 0.40))]


def sky(c, t):
    night = ease(seg(t, FALL1 + 0.3, 11.0)) * (1 - ease(seg(t, 19.0, 21.0)))
    dawn = ease(seg(t, 15.5, 18.5)) * (1 - ease(seg(t, 20.5, 22.0)))
    top = (lerp(0.0, 0.03, night), lerp(0.0, 0.04, night), lerp(0.0, 0.1, night))
    bot = (lerp(top[0], 0.45, dawn), lerp(top[1], 0.22, dawn), lerp(top[2], 0.12, dawn))
    gr = cairo.LinearGradient(0, 0, 0, 1920); gr.add_color_stop_rgb(0, *top); gr.add_color_stop_rgb(1, *bot)
    c.set_source(gr); c.paint()
    rnd = np.random.RandomState(9)
    for j in range(60):
        x, y = rnd.uniform(0, 1080), rnd.uniform(200, 1400)
        c.set_source_rgba(1, 1, 1, (0.15 + 0.35 * night) * (0.6 + 0.4 * math.sin(t * 2 + j))); c.arc(x, y, rnd.uniform(1, 2.2), 0, 6.3); c.fill()
    if night > 0:
        mx, my = 200, 760 - 40 * seg(t, 10, 19)
        glow(c, mx, my, 120, (0.9, 0.9, 1.0), 0.25 * night)
        c.set_source_rgba(0.95, 0.95, 0.9, night); c.arc(mx, my, 34, 0, 6.3); c.fill()
        c.save(); c.arc(mx, my, 34, 0, 6.3); c.clip()
        c.set_source_rgba(*top, 1); c.arc(mx + 16, my - 10, 30, 0, 6.3); c.fill(); c.restore()


def wall(c, t, h):
    ys = np.linspace(0, -TOP, 40)
    c.move_to(face_x(0), 3000)
    for y in ys: c.line_to(face_x(y), y)
    c.line_to(3000, -TOP); c.line_to(3000, 3000); c.close_path()
    gr = cairo.LinearGradient(500, 0, 1400, 0); gr.add_color_stop_rgb(0, 0.17, 0.19, 0.25); gr.add_color_stop_rgb(1, 0.1, 0.11, 0.15)
    c.set_source(gr); c.fill()
    c.set_source_rgba(0.35, 0.38, 0.48, 0.9); c.set_line_width(4)
    c.move_to(face_x(0), 0)
    for y in ys: c.line_to(face_x(y), y)
    c.line_to(3000, -TOP); c.stroke()
    rnd = np.random.RandomState(1)
    for j in range(70):   # texture specks
        y = -rnd.uniform(0, TOP); x = face_x(y) + rnd.uniform(20, 500)
        c.set_source_rgba(0, 0, 0, 0.25); c.arc(x, y, rnd.uniform(2, 4), 0, 6.3); c.fill()
    for nm, lh in LABS:
        lit = h > lh - 40 or (nm == "SUCCESS" and h > TOP - 100)
        col = ORANGE if lit else (0.42, 0.38, 0.34)
        if nm == "DEBT" and FALL0 < t:
            col = RED if t < 16 else ORANGE
        x = face_x(-lh) + 34
        A.font(c, 32, "bold"); c.move_to(x, -lh + 10); c.set_source_rgba(*col, 1); c.show_text(nm); c.new_path()
        if lit:
            c.set_source_rgba(*col, 0.5); c.set_line_width(3); c.move_to(face_x(-lh) - 6, -lh); c.line_to(face_x(-lh) + 22, -lh); c.stroke()
    # ground
    c.set_source_rgb(0.06, 0.06, 0.08); c.rectangle(-2000, 0, face_x(0) + 2000, 3000); c.fill()
    c.set_source_rgba(0.3, 0.32, 0.4, 0.8); c.set_line_width(3); c.move_to(-2000, 0); c.line_to(face_x(0), 0); c.stroke()
    # door at the top
    dx = face_x(-TOP) + 170
    dk = 0.45 + 0.55 * ease(seg(t, 19.6, 20.6))
    glow(c, dx + 40, -TOP - 110, 220, (1, 0.86, 0.5), 0.45 * dk)
    c.set_source_rgba(0.55, 0.42, 0.18, 1); c.rectangle(dx - 6, -TOP - 236, 92, 236); c.fill()
    gr = cairo.LinearGradient(0, -TOP - 230, 0, -TOP); gr.add_color_stop_rgba(0, 1, 0.95, 0.75, dk); gr.add_color_stop_rgba(1, 1, 0.8, 0.4, dk)
    c.set_source(gr); c.rectangle(dx, -TOP - 230, 80, 230); c.fill()


def rope_line(c, p, q, a=1.0):
    c.set_source_rgba(0.85, 0.6, 0.3, a); c.set_line_width(3.5); c.move_to(*p); c.line_to(*q); c.stroke()


def draw(c, t):
    sky(c, t)
    cx, cy, z = keys(CAM, t)
    c.save(); c.translate(540, 960); c.scale(z, z); c.translate(-cx, -cy)
    h = climber_h(t)
    wall(c, t, h)
    # rope coil at her feet
    c.set_source_rgba(0.85, 0.6, 0.3, 1); c.set_line_width(3)
    for j in range(3):
        c.save(); c.translate(SHE_X - 50, -8); c.scale(1, 0.35); c.arc(0, 0, 26 - j * 5, 0, 6.3); c.restore(); c.stroke()
    top_phase = t >= 20.2
    rope_line(c, (SHE_X - 50, -8), HAND0)
    if not top_phase or t < 22.5:
        rope_line(c, HAND0, ANCHOR)
    # ---- the rich man
    for (t0, t1, big, line) in ((3.6, 7.4, 0, "COME WITH ME."), (12.4, 16.0, 1, "LAST CHANCE.")):
        if t0 < t < t1:
            enter = seg(t, t0, t0 + 1.2); leave = seg(t, t1 - 1.1, t1)
            x = lerp(-320, 170, ease(enter)) if leave == 0 else lerp(170, -360, ease(leave))
            walking = (enter < 1) or leave > 0
            face = -1 if leave > 0 else 1
            offer(c, 260, t, t0 + 1.0, t1 - 0.6, big)
            hands = None if walking else ((-14, 62), (54, 20 + 6 * math.sin(t * 3)))
            J = stand(c, x, 0, face, 1.0, hands, 0.05, SUIT, walkph=(t * 8 if walking else None))
            tophat(c, J)
            if not walking:
                hx, hy = J["hands"][1]
                if big:
                    glow(c, hx + 20, hy + 10, 70, GOLD, 0.5)
                    c.set_source_rgb(0.85, 0.65, 0.15); c.arc(hx + 18, hy + 22, 24, 0, 6.3); c.fill()
                    c.set_source_rgb(1, 0.8, 0.3); c.rectangle(hx + 6, hy - 6, 24, 12); c.fill()
                    label(c, "$", hx + 18, hy + 32, 26, (0.4, 0.3, 0.05))
                else:
                    glow(c, hx + 6, hy - 6, 60, GOLD, 0.6 + 0.2 * math.sin(t * 6)); coin(c, hx + 6, hy - 6, 14, 1, t * 4)
    # ---- her
    if t < 22.4:
        if FALL1 - 0.05 < t < FALL1 + 0.9:
            sj = she_stand(c, t, "yank")
        elif t > 11.0:
            sj = she_stand(c, t, "sit")
        else:
            sj = she_stand(c, t, "hold")
    else:
        sj = None
    # ---- him
    if t < 20.2:
        ph = h / 38.0
        if FALL0 < t < FALL1:
            k = seg(t, FALL0, FALL1)
            c.save(); hp = (face_x(-h) - 64, -h); c.translate(*hp); c.rotate(-0.8 * math.sin(math.pi * k)); c.translate(-hp[0], -hp[1])
            hj = climber(c, h, 0.0); c.restore()
        else:
            hj = climber(c, h, ph)
    else:
        ex = face_x(-TOP)
        if t < 21.0:     # climbs over the edge and stands up
            k = ease(seg(t, 20.2, 21.0))
            hj = stand(c, ex + lerp(-10, 80, k), -TOP, 1, 1.0, ((-10, 60), (30, -10 + 60 * k)), lean=lerp(0.9, 0.05, k))
        elif t < 22.5:   # turns and hauls the rope
            pull = math.sin((t - 21.0) * 9)
            hj = stand(c, ex + 80, -TOP, -1, 1.0, ((40 + 16 * pull, 40), (40 - 16 * pull, 62)), lean=-0.25)
            rope_line(c, hj["hands"][0], ANCHOR)
        else:
            hj = stand(c, ex + 120, -TOP, -1, 1.0, ((40, 0), (52, 14)), lean=0.08)
        # her coming up
        if 21.4 < t < 22.5:
            k = ease(seg(t, 21.4, 22.5))
            climber(c, lerp(TOP - 380, TOP - 40, k), t * 9, 0.92, girl=True)
        elif 22.5 <= t < 23.2:
            k = ease(seg(t, 22.5, 23.2))
            stand(c, ex + lerp(0, 40, k), -TOP, 1, 0.92, ((10, 20), (40, 30)), lean=lerp(0.8, 0.05, k), girl=True)
        elif t >= 23.2:
            k = ease(seg(t, 23.2, 23.9))
            sj2 = stand(c, ex + lerp(40, 74, k), -TOP, 1, 0.92, ((44, 10), (56, 20)), lean=0.06 + 0.03 * math.sin(t * 2), girl=True)
    c.restore()

    def S(p): return (540 + (p[0] - cx) * z, 960 + (p[1] - cy) * z)
    # bubbles
    if 3.6 < t < 7.4 and sj:
        bub(c, "COME WITH ME.", t, 5.0, 7.0, 240, S((170, -330))[1])
        bub(c, "NO.", t, 6.0, 7.2, S(sj["head"])[0] + 95, S(sj["head"])[1] - 30, 30, PINK)
    if 12.4 < t < 16.0:
        bub(c, "LAST CHANCE.", t, 13.6, 15.2, 260, S((170, -300))[1])
    # hearts at the top
    if t > 23.8:
        hp = S((face_x(-TOP) + 97, -TOP - 240))
        for j in range(4):
            p = ((t - 23.8) * 0.6 + j / 4) % 1
            heart(c, hp[0] + 30 * math.sin(p * 7 + j) * z, hp[1] - 160 * p * z, 16 * z + 3, (1 - p) * clamp((t - 23.8) * 3))
    # drifting dust
    rnd = np.random.RandomState(21)
    for j in range(36):
        x0 = rnd.uniform(40, 1040); y0 = rnd.uniform(200, 1400); sp = rnd.uniform(14, 34); ph0 = rnd.uniform(0, 6.3)
        yy = 200 + (y0 - 200 - sp * t) % 1200; xx = x0 + 16 * math.sin(t * 0.7 + ph0)
        c.set_source_rgba(1, 0.85, 0.6, 0.18 + 0.12 * math.sin(t * 2 + ph0)); c.arc(xx, yy, rnd.uniform(1.5, 3.2), 0, 6.3); c.fill()
    # titles
    ta = 1 - ease(seg(t, 6.6, 7.3))
    if ta > 0:
        text(c, "WHO KNEW YOU", 540, 268, 58, WHITE, ta, "anton")
        text(c, "WHEN YOU HAD NOTHING?", 540, 340, 58, PINK, ta, "anton")
    ka = ease(seg(t, 24.2, 24.8)) * (1 - ease(seg(t, 26.8, 27.3)))
    if ka > 0:
        text(c, "SHE KNEW HIM", 540, 268, 58, WHITE, ka, "anton")
        text(c, "BEFORE THE FIRST WIN.", 540, 340, 58, GREEN, ka, "anton")
    wa = ease(seg(t, 27.4, 28.0))
    if wa > 0:
        c.save(); c.translate(540, 300); sc = 1 + 0.05 * seg(t, 27.4, 30); c.scale(sc, sc)
        text(c, "WHO KNEW", 0, -32, 64, WHITE, wa, "anton")
        text(c, "YOU THEN?", 0, 44, 64, GREEN, wa, "anton"); c.restore()
    # net worth counter
    ca = ease(seg(t, 0.2, 0.8)) * (1 - ease(seg(t, 23.6, 24.2)))
    if ca > 0:
        v = worth(t)
        s = ("-$" if v < -0.5 else "$") + f"{int(round(abs(v) / 100.0)) * 100:,}"
        col = RED if v < -0.5 else (GOLD if v > 50000 else WHITE)
        text(c, "NET WORTH", 70, 440, 24, GREY, ca, "bold", "l")
        pulse = math.sin(math.pi * seg(t, FALL0 + 0.2, FALL1 + 0.3)) * 0.2 + math.sin(math.pi * seg(t, 19.6, 20.2)) * 0.2
        c.save(); c.translate(70, 500); c.scale(1 + pulse, 1 + pulse)
        text(c, s, 0, 0, 58, col, ca, "anton", "l"); c.restore()


EP = {"seconds": T, "draw": draw, "music": "m05_ambient_piano.mp3", "music_vol": 0.55, "mark": "",
      "sfx": [(3.8, "stomp", 0.04), (5.0, "coin", 0.08), (6.0, "stomp", 0.05), (FALL0, "whoosh", 0.18), (FALL1, "stomp", 0.14),
              (11.0, "sigh", 0.08), (13.6, "coins_pour", 0.08), (19.8, "chest", 0.08), (21.2, "whoosh", 0.08), (23.4, "register", 0.06),
              (27.4, "whoosh", 0.08)]}
