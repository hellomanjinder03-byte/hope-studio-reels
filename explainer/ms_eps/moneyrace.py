"""Remake of @brickbybrick.labs DhBatSbKJIV (39 s, 763K likes) "Hard work vs money", a race with live % counters.
Dark stage, two levels. MONEY (gold) on the upper level steps into a glowing glass lift, then rides a glowing
escalator; HARD WORK (white) climbs every stair on foot below. A boulder rolls at both: Money's bodyguard shoves his
away; Hard Work pushes his (it turns red with effort) and smashes it. Money walks through glowing VIP doors while a block
drops in Hard Work's way. A tall wall: Hard Work climbs it by hand, Money climbs stacks of cash. Side by side at 93% vs
91%, Money hands Hard Work a stack of cash ("I'll give you $1,000 to lose."), he stops, Money strolls to 100% and crosses
FINISH. End card: MONEY ALWAYS WINS.
Our differences: stick figures, our colours and props, and the owner's honest closing line (make your hard work buy
assets), so it is not just cynical."""
import math
import numpy as np
import cairocffi as cairo
from ms import stick, coin, glow, label, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text
import arena as A

T = 39.0
B = [0.0, 6.0, 12.0, 18.0, 25.0, 29.0, 33.0, 35.6, T]
UF, LF = 820, 1320                      # upper floor, lower floor (lane baselines)
S = 1.05
STONE = (0.2, 0.22, 0.3); STONE2 = (0.27, 0.29, 0.38); EDGEC = (0.45, 0.48, 0.6)
CASH = (0.35, 0.82, 0.45); RED = (0.95, 0.27, 0.3); GUARD = (0.36, 0.37, 0.44)
HWK = [(0, 2), (3, 5), (6, 12), (12, 36), (14, 38), (16, 40), (18, 48), (25, 76), (29, 92), (30, 93), (39, 93)]
MK = [(0, 3), (3, 6), (6, 12), (12, 36), (14, 38), (16, 40), (18, 48), (25, 76), (29, 90), (30, 91), (33.0, 91), (34.6, 100), (39, 100)]


def kv(keys, t):
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t0 <= t < t1: return lerp(v0, v1, seg(t, t0, t1))
    return keys[-1][1]


def beat(t):
    return max(i for i in range(len(B) - 1) if t >= B[i])


def walk_feet(x, fy, ph, stride=20, lift=12):
    return ((x + stride * math.sin(ph), fy - lift * max(0, math.cos(ph))), (x - stride * math.sin(ph), fy - lift * max(0, -math.cos(ph))))


def person(c, x, fy, col, walk=None, hands=None, lean=0.0, s=S, face=1, a=1.0):
    hiph = 84 * s
    feet = walk_feet(x, fy, walk) if walk is not None else ((x - 14, fy), (x + 14, fy))
    bob = abs(math.sin(walk)) * 4 if walk is not None else 0
    hip = (x, fy - hiph + bob)
    sh = (hip[0] + face * math.sin(lean) * 98 * s, hip[1] - math.cos(lean) * 98 * s)
    if hands is None:
        sw = math.sin(walk) * 18 if walk is not None else 0
        hands = ((sh[0] - 20 - sw, sh[1] + 56), (sh[0] + 20 + sw, sh[1] + 56))
    lb = (-1, -1) if face > 0 else (1, 1); ab = (1, 1) if face > 0 else (-1, -1)
    return stick(c, hip, sh, hands, feet, s, col, lbend=lb, abend=ab, a=a)


def tie(c, J, col):
    sh, hip = J["sh"], J["hip"]
    c.set_source_rgb(*col); c.move_to(sh[0] - 5, sh[1] + 5); c.line_to(sh[0] + 5, sh[1] + 5)
    c.line_to(lerp(sh[0], hip[0], 0.45) + 3, lerp(sh[1], hip[1], 0.45)); c.line_to(lerp(sh[0], hip[0], 0.45) - 3, lerp(sh[1], hip[1], 0.45)); c.close_path(); c.fill()


def money_guy(c, x, fy, **kw):
    J = person(c, x, fy, GOLD, **kw)
    tie(c, J, (0.6, 0.4, 0.08))
    hd = J["head"]
    c.set_source_rgb(0.08, 0.08, 0.1); A.rr(c, hd[0] - 4, hd[1] - 6, 24, 9, 3); c.fill()   # shades
    return J


def tag(c, s, x, y, col=WHITE):
    A.font(c, 18, "bold"); w = c.text_extents(s)[4] + 18
    A.rr(c, x - w / 2, y - 15, w, 28, 14); c.set_source_rgba(0.05, 0.05, 0.08, 0.85); c.fill()
    text(c, s, x, y + 6, 18, col, 1, "bold")


def stairs(c, x0, y0, p, w=78, h=44, col=STONE, edge=EDGEC, kmin=-7, kmax=9, bottom=None):
    """staircase rising to the right, scrolled so world step p sits at (x0, y0)"""
    bottom = bottom or y0 + 400
    f = p - math.floor(p)
    c.move_to(x0 + (kmin - f) * w, bottom)
    for k in range(kmin, kmax):
        sx = x0 + (k - f) * w; sy = y0 - (k - f) * h
        c.line_to(sx, sy); c.line_to(sx + w, sy)
    c.line_to(x0 + (kmax - f) * w, bottom); c.close_path(); c.set_source_rgb(*col); c.fill()
    c.set_source_rgba(*edge, 0.8); c.set_line_width(3)
    for k in range(kmin, kmax):
        sx = x0 + (k - f) * w; sy = y0 - (k - f) * h
        c.move_to(sx, sy); c.line_to(sx + w, sy); c.stroke()


def climber(c, x0, y0, p, col, w=78, h=44, s=S, strain=0.0):
    """figure climbing the stairs drawn with stairs(x0, y0, p)"""
    f = p - math.floor(p); n = math.floor(p)
    def stp(k):  # screen point on the top of world step k (centre)
        return (x0 + (k - p) * w + w * 0.45, y0 - (k - p) * h)
    back = stp(n); front = stp(n + 1)
    lift = math.sin(math.pi * f)
    if int(n) % 2 == 0:
        fa = back; fb = (lerp(stp(n - 1)[0], front[0], f), lerp(stp(n - 1)[1], front[1], f) - 22 * lift)
    else:
        fb = back; fa = (lerp(stp(n - 1)[0], front[0], f), lerp(stp(n - 1)[1], front[1], f) - 22 * lift)
    hx = x0 + w * 0.35; hy = y0 - 84 * s + 6 - 0.35 * h - 6 * lift
    sh = (hx + 14, hy - 96 * s)
    sw = math.sin(math.pi * p)
    hands = ((sh[0] - 22 + 18 * sw, sh[1] + 56), (sh[0] + 22 - 18 * sw, sh[1] + 56))
    J = stick(c, (hx, hy), sh, hands, (fa, fb), s, col, lbend=(-1, -1), abend=(1, 1))
    return J


def boulder(c, x, y, r, rot, heat=0.0, a=1.0):
    col = (lerp(0.22, 0.85, heat), lerp(0.23, 0.2, heat), lerp(0.28, 0.22, heat))
    if heat > 0.3: glow(c, x, y, r * 1.8, RED, 0.35 * heat)
    c.arc(x, y, r, 0, 6.3); c.set_source_rgba(*col, a); c.fill()
    c.set_source_rgba(0, 0, 0, 0.3 * a); c.set_line_width(3)
    for k in range(5):
        an = rot + k * 1.26
        c.move_to(x + math.cos(an) * r * 0.2, y + math.sin(an) * r * 0.2); c.line_to(x + math.cos(an + 0.4) * r * 0.9, y + math.sin(an + 0.4) * r * 0.9); c.stroke()


def backdrop(c, t):
    c.set_source_rgb(0.05, 0.055, 0.09); c.paint()
    for x in range(0, 1080, 36):   # curtain folds
        sh = 0.5 + 0.5 * math.sin(x * 0.21 + 0.3 * math.sin(t * 0.4))
        c.set_source_rgba(0.12, 0.13, 0.2, 0.35 + 0.25 * sh); c.rectangle(x, 190, 18, 1250); c.fill()
    g = cairo.RadialGradient(540, 820, 0, 540, 820, 900); g.add_color_stop_rgba(0, 0.25, 0.27, 0.4, 0.25); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.paint()


# ------------------------------------------------------------------ money lane (upper)
def money_lane(c, t):
    b = beat(t); u = t - B[b]
    c.save(); c.rectangle(0, 380, 1080, UF + 30 - 380); c.clip()
    if b == 0:   # glass lift
        c.set_source_rgb(*STONE); c.rectangle(0, UF, 1080, 60); c.fill(); c.set_source_rgba(*EDGEC, 0.8); c.rectangle(0, UF, 1080, 3); c.fill()
        lx = 620
        rise = ease(seg(u, 2.2, 5.0)) * 520
        g = cairo.LinearGradient(0, 380, 0, UF); g.add_color_stop_rgba(0, 1, 0.85, 0.4, 0.0); g.add_color_stop_rgba(1, 1, 0.85, 0.4, 0.25)
        c.set_source(g); c.rectangle(lx - 70, 380, 140, UF - 380); c.fill()
        for dx in (-74, 70):
            c.set_source_rgba(1, 0.85, 0.45, 0.9); c.rectangle(lx + dx, 380, 4, UF - 380); c.fill()
        cy = UF - rise
        glow(c, lx, cy - 90, 160, GOLD, 0.35)
        if u < 1.8:
            mx = lerp(260, lx, ease(seg(u, 0.0, 1.6))); J = money_guy(c, mx, UF, walk=u * 8 if u < 1.6 else None)
        else:
            J = money_guy(c, lx, cy)
        c.set_source_rgba(1, 0.9, 0.6, 0.18); c.rectangle(lx - 68, cy - 200, 136, 200); c.fill()
        c.set_source_rgba(1, 0.85, 0.45, 1); c.set_line_width(4); c.rectangle(lx - 68, cy - 200, 136, 200); c.stroke()
        hd = J["head"]
    elif b == 1:   # escalator
        p = u * 1.6
        stairs(c, 420, UF, p, 70, 40, (0.18, 0.18, 0.24), (1, 0.85, 0.45), bottom=UF + 60)
        f = p - math.floor(p)
        g = cairo.LinearGradient(0, 0, 1080, 0)
        c.set_source_rgba(1, 0.85, 0.45, 0.9); c.set_line_width(6)
        c.move_to(0, UF + 420 * 40 / 70 - 130); c.line_to(1080, UF - 660 * 40 / 70 - 130); c.stroke()
        glow(c, 540, UF - 200, 220, GOLD, 0.15)
        x = 420 + 0.45 * 70; y = UF
        J = money_guy(c, x, y, hands=((x - 10, UF - 150), (x + 30, UF - 150)))
        c.set_source_rgba(1, 0.85, 0.45, 0.7); c.rectangle(0, UF + 40, 1080, 3); c.fill()
        hd = J["head"]
    elif b == 2:   # boulder, bodyguard shoves it away
        c.set_source_rgb(*STONE); c.rectangle(0, UF, 1080, 60); c.fill(); c.set_source_rgba(*EDGEC, 0.8); c.rectangle(0, UF, 1080, 3); c.fill()
        J = money_guy(c, 380, UF, hands=((380 - 30, UF - 140), (380 + 40, UF - 150 + 10 * math.sin(u * 2))))
        hd = J["head"]
        r = 62
        if u < 1.0:
            bx = lerp(1180, 720, eout(seg(u, 0.2, 1.0)))
        elif u < 1.4:
            bx = 720
        else:
            bx = 720 + 900 * seg(u, 1.4, 2.6) ** 1.5
        by = UF - r + (300 * seg(u, 2.0, 2.6) ** 2 if bx > 1000 else 0)
        boulder(c, bx, by, r, -bx / r)
        gx = lerp(470, 600, ease(seg(u, 0.6, 1.1)))
        push = ease(seg(u, 1.1, 1.5)) * (1 - ease(seg(u, 2.2, 2.8)))
        GJ = person(c, gx, UF, GUARD, hands=((gx + lerp(20, 70, push), UF - 150), (gx + lerp(30, 76, push), UF - 130)), lean=0.15 * push, s=S * 1.15)
        c.set_source_rgb(0.05, 0.05, 0.07); A.rr(c, GJ["head"][0] - 4, GJ["head"][1] - 6, 24, 9, 3); c.fill()
        if 0.4 < u < 5.5: tag(c, "BODYGUARD", GJ["head"][0], GJ["head"][1] - 48, GREY)
    elif b == 3:   # VIP doors
        c.set_source_rgb(*STONE); c.rectangle(0, UF, 1080, 60); c.fill(); c.set_source_rgba(*EDGEC, 0.8); c.rectangle(0, UF, 1080, 3); c.fill()
        doors = (360, 800)
        for i, dx in enumerate(doors):
            pul = 0.7 + 0.3 * math.sin(t * 4 + i)
            glow(c, dx, UF - 120, 150, GOLD, 0.25 * pul)
            c.set_source_rgba(1, 0.85, 0.45, pul); c.set_line_width(6); c.move_to(dx - 50, UF); c.line_to(dx - 50, UF - 230); c.line_to(dx + 50, UF - 230); c.line_to(dx + 50, UF); c.stroke()
            c.set_source_rgb(0.75, 0.12, 0.16); A.rr(c, dx - 28, UF - 262, 56, 24, 5); c.fill()
            label(c, "VIP", dx, UF - 243, 17, WHITE)
        cyc = u % 3.5
        if cyc < 1.2:
            x = lerp(150, 360, ease(seg(cyc, 0, 1.2))); a = 1 - seg(cyc, 0.9, 1.2)
        elif cyc < 1.6:
            x = 360; a = 0
        else:
            x = lerp(800, 960, ease(seg(cyc, 1.6, 3.5))); a = seg(cyc, 1.6, 1.9) * (1 - seg(cyc, 3.2, 3.5))
        J = money_guy(c, x, UF, walk=t * 8, a=a)
        hd = J["head"] if a > 0.3 else (800, UF - 220)
    else:   # cash steps
        p = u * 1.2
        stairs(c, 420, UF, p, 76, 44, (0.2, 0.55, 0.3), CASH, bottom=UF + 60)
        f = p - math.floor(p)
        for k in range(-6, 9):   # bill lines on the cash steps
            sx = 420 + (k - f) * 76; sy = UF - (k - f) * 44
            for j in range(3):
                c.set_source_rgba(0.1, 0.35, 0.18, 0.8); c.rectangle(sx + 6, sy + 10 + j * 10, 64, 3); c.fill()
        J = climber(c, 420, UF, p, GOLD, 76, 44)
        tie(c, J, (0.6, 0.4, 0.08)); hd = J["head"]
    c.restore()
    return hd


# ------------------------------------------------------------------ hard work lane (lower)
def hw_lane(c, t):
    b = beat(t); u = t - B[b]
    c.save(); c.rectangle(0, UF + 40, 1080, 1400 - UF - 40); c.clip()
    c.set_source_rgba(*EDGEC, 0.35); c.rectangle(0, UF + 40, 1080, 3); c.fill()
    hd = None
    if b in (0, 1):
        p = t * 1.25
        stairs(c, 420, LF, p)
        J = climber(c, 420, LF, p, WHITE); hd = J["head"]
    elif b == 2:   # pushes and smashes his boulder
        c.set_source_rgb(*STONE); c.rectangle(0, LF, 1080, 100); c.fill(); c.set_source_rgba(*EDGEC, 0.8); c.rectangle(0, LF, 1080, 3); c.fill()
        r = 66
        heat = ease(seg(u, 1.0, 3.8))
        smash = seg(u, 4.0, 5.2)
        bx = lerp(1180, 560, eout(seg(u, 0.1, 0.9))) if u < 0.9 else 560 - 30 * ease(seg(u, 0.9, 1.4)) + 40 * ease(seg(u, 1.6, 3.9)) + 3 * math.sin(u * 30) * heat
        if smash <= 0:
            boulder(c, bx, LF - r, r, -bx / r, heat)
            for k in range(int(heat * 6)):   # cracks
                an = k * 1.1
                c.set_source_rgba(1, 0.9, 0.6, 0.9); c.set_line_width(3)
                c.move_to(bx, LF - r); c.line_to(bx + math.cos(an) * r * 0.9, LF - r + math.sin(an) * r * 0.9); c.stroke()
        else:
            rnd = np.random.RandomState(9)
            for k in range(14):
                vx, vy = rnd.uniform(-300, 500), rnd.uniform(-700, -250)
                px = bx + vx * smash; py = min(LF - 10, LF - r + vy * smash + 1400 * smash * smash)
                c.set_source_rgb(lerp(0.85, 0.25, smash), 0.2, 0.22); c.arc(px, py, rnd.uniform(8, 20), 0, 6.3); c.fill()
            if smash < 0.3:
                c.set_source_rgba(1, 0.9, 0.6, 0.8 * (1 - smash / 0.3)); c.arc(bx, LF - r, 60 + 300 * smash, 0, 6.3); c.fill()
        if smash <= 0:
            x = bx - r - 64
            hand = (bx - r + 4, LF - r - 6)
            sh = (hand[0] - 56, hand[1] - 16)
            ph = u * 6
            J = stick(c, (x, LF - 70), sh, (hand, (hand[0] - 4, hand[1] + 18)), ((x - 30 + 10 * math.sin(ph), LF), (x - 50 - 10 * math.sin(ph), LF)), S, WHITE, lbend=(-1, -1), abend=(1, 1))
            for j in range(3):
                ph2 = (u * 1.5 + j / 3) % 1
                c.set_source_rgba(0.6, 0.85, 1, 0.9 * (1 - ph2) * heat); c.arc(sh[0] - 6 + j * 8, sh[1] - 46 + ph2 * 30, 4, 0, 6.3); c.fill()
        else:   # fist up, then walks on
            x = lerp(430, 520, ease(seg(u, 4.6, 6.0)))
            J = person(c, x, LF, WHITE, hands=((x - 30, LF - 150), (x + 26, LF - 250 + 30 * seg(u, 4.6, 5.6))), walk=u * 8 if u > 4.6 else None)
        hd = J["head"]
    elif b == 3:   # stairs, a block drops in the way
        stop = seg(u, 2.0, 2.3) - seg(u, 4.4, 4.6)
        p = 7.5 + u * 1.25 - 1.25 * clamp(u - 2.0, 0, 2.5)
        stairs(c, 420, LF, p)
        J = climber(c, 420, LF, p, WHITE) if not (2.0 < u < 4.5) else None
        bx = 420 + 1.45 * 78; drop = eout(seg(u, 1.6, 2.1))
        by = lerp(840, LF - 1.0 * 44 - 90, drop)
        shove = ease(seg(u, 3.0, 4.2))
        if u < 4.6:
            c.save(); c.translate(bx + 260 * shove, by + 300 * shove ** 2); c.rotate(shove * 1.2)
            c.set_source_rgb(0.15, 0.16, 0.2); A.rr(c, -45, -45, 90, 90, 6); c.fill(); c.set_source_rgba(*EDGEC, 0.6); c.set_line_width(2); A.rr(c, -45, -45, 90, 90, 6); c.stroke()
            c.restore()
        if 2.0 < u < 4.5:
            x = 420 + 0.35 * 78; fy = LF - 0.35 * 44
            hand = (bx - 42 + 260 * shove, by)
            J = stick(c, (x - 20, fy - 74), (hand[0] - 60, hand[1] - 10), (hand, (hand[0] - 4, hand[1] + 16)), ((x - 30, fy + 10), (x - 46, fy + 14)), S, WHITE, lbend=(-1, -1), abend=(1, 1))
        hd = J["head"]
    elif b == 4:   # climbs a tall wall by hand
        c.set_source_rgb(*STONE); c.rectangle(560, UF + 40, 520, 700); c.fill()
        scroll = u * 70
        for row in range(30):
            y = UF + 40 + ((row * 40 + scroll) % 1200) - 100
            off = 0 if row % 2 else 40
            for bx in range(560 - off, 1080, 80):
                c.set_source_rgba(*STONE2, 1); c.rectangle(bx + 3, y + 3, 74, 34); c.fill()
        ph = u * 4
        hx = 540
        hipy = 1230 + 8 * math.sin(ph)
        hip = (hx - 10, hipy); sh = (hx + 6, hipy - 98 * S)
        hands = ((568, sh[1] - 30 - 30 * max(0, math.sin(ph))), (568, sh[1] - 30 - 30 * max(0, -math.sin(ph))))
        feet = ((556, hipy + 80 - 20 * max(0, -math.sin(ph))), (556, hipy + 80 - 20 * max(0, math.sin(ph))))
        J = stick(c, hip, sh, hands, feet, S, WHITE, lbend=(-1, -1), abend=(-1, -1))
        hd = J["head"]
        for j in range(2):
            ph2 = (u * 1.4 + j / 2) % 1
            c.set_source_rgba(0.6, 0.85, 1, 0.9 * (1 - ph2)); c.arc(hd[0] - 30, hd[1] + ph2 * 40, 4, 0, 6.3); c.fill()
    c.restore()
    return hd


# ------------------------------------------------------------------ together: the bribe and the finish
def together(c, t):
    b = beat(t); u = t - B[b]
    fy = 1150
    c.set_source_rgb(*STONE); c.rectangle(0, fy, 1080, 260); c.fill(); c.set_source_rgba(*EDGEC, 0.8); c.rectangle(0, fy, 1080, 3); c.fill()
    # finish gate
    gx = 860
    c.set_source_rgb(*RED); c.rectangle(gx - 70, fy - 300, 12, 300); c.rectangle(gx + 58, fy - 300, 12, 300); c.fill()
    A.rr(c, gx - 90, fy - 330, 180, 46, 6); c.fill()
    label(c, "FINISH", gx, fy - 297, 28, WHITE)
    hx = 470
    if b == 5:   # the bribe
        mx = 360
        give = ease(seg(u, 0.8, 1.5))
        pat = ease(seg(u, 2.2, 2.6)) * (0.5 + 0.5 * math.sin(u * 9))
        MJ = money_guy(c, mx, fy, hands=((mx - 20 + 4 * math.sin(u * 3), fy - 150), (lerp(lerp(mx + 30, hx - 30, give), hx - 20, ease(seg(u, 2.0, 2.4))), lerp(lerp(fy - 150, fy - 165, give), fy - 230 + 10 * pat, ease(seg(u, 2.0, 2.4))))), lean=0.04 * math.sin(u * 2))
        take = ease(seg(u, 1.5, 2.0))
        look = 0.5 + 0.5 * math.sin(u * 1.6)
        HJ = person(c, hx, fy, WHITE, face=-1, hands=((lerp(hx - 20, hx - 30 + 6 * look, take), lerp(fy - 120, fy - 165 + 20 * look * take, take)), (hx + 20, fy - 120)), lean=0.1 * take * look)
        cx, cy = MJ["hands"][1] if take < 0.5 else HJ["hands"][0]
        if give > 0:
            c.set_source_rgb(*CASH); A.rr(c, cx - 24, cy - 14, 48, 22, 3); c.fill()
            c.set_source_rgb(0.15, 0.45, 0.22); c.rectangle(cx - 24, cy - 6, 48, 4); c.fill()
            glow(c, cx, cy, 60 + 20 * math.sin(u * 5), CASH, 0.35)
        k = seg(u, 1.0, 1.4)
        if k > 0:
            sc = eob(k)
            c.save(); c.translate(mx - 10, MJ["head"][1] - 110); c.scale(sc, sc)
            A.font(c, 32, "bold"); w = c.text_extents("I'll give you $1,000 to lose.")[4] + 40
            A.rr(c, -w / 2 + 120, -30, w, 58, 18); c.set_source_rgb(1, 1, 1); c.fill()
            c.move_to(10, 26); c.line_to(0, 50); c.line_to(34, 26); c.fill()
            text(c, "I'll give you $1,000 to lose.", 120, 10, 32, (0.08, 0.08, 0.1), 1, "bold")
            c.restore()
        tag(c, "MONEY", MJ["head"][0], MJ["head"][1] - 46, GOLD); tag(c, "HARD WORK", HJ["head"][0], HJ["head"][1] - 46)
    else:   # money strolls to the finish
        mx = lerp(360, gx + 10, ease(seg(u, 0.0, 1.6)))
        cheer = seg(u, 1.6, 2.0)
        if cheer <= 0:
            MJ = money_guy(c, mx, fy, walk=t * 7)
        else:
            MJ = money_guy(c, mx, fy, hands=((mx - 40, fy - 250), (mx + 40, fy - 250 + 8 * math.sin(t * 10))))
        HJ = person(c, hx, fy, WHITE, face=-1, hands=((hx - 30, fy - 150), (hx + 20, fy - 120)), lean=-0.05)
        c.set_source_rgb(*CASH); A.rr(c, hx - 54, fy - 162, 48, 22, 3); c.fill()
        if cheer > 0:
            for j in range(24):
                ph = (u * 0.5 + j * 0.07) % 1
                c.save(); c.translate(gx - 200 + (j * 53) % 400, fy - 420 + ph * 380); c.rotate(t * 4 + j)
                c.set_source_rgba(*((GOLD, CASH, (1, 0.5, 0.6))[j % 3]), cheer * math.sin(math.pi * ph)); c.rectangle(-6, -3, 12, 6); c.fill(); c.restore()
        tag(c, "MONEY", MJ["head"][0], MJ["head"][1] - 46, GOLD); tag(c, "HARD WORK", HJ["head"][0], HJ["head"][1] - 46)


def counters(c, t):
    hw, m = kv(HWK, t), kv(MK, t)
    label(c, "HARD WORK", 300, 262, 22, GREY)
    label(c, "MONEY", 780, 262, 22, GREY)
    text(c, f"{int(hw)}%", 300, 340, 76, WHITE, 1, "anton")
    win = seg(t, 34.6, 34.9)
    if win > 0: glow(c, 780, 310, 140, GOLD, 0.4 * win)
    text(c, f"{int(m)}%", 780, 340, 76, GOLD if m >= 100 or True else WHITE, 1, "anton")


def draw(c, t):
    backdrop(c, t)
    b = beat(t)
    z = 1 + 0.03 * seg(t, B[b], B[b + 1]) + (0.16 * ease(seg(t, B[5] + 1.0, B[6])) if b == 5 else 0)
    zc = (540, 900) if b != 5 else (420, 1050)
    c.save(); c.translate(*zc); c.scale(z, z); c.translate(-zc[0], -zc[1])
    if b <= 4:
        hm = money_lane(c, t)
        hh = hw_lane(c, t)
        c.restore()
        dz = lambda p: (540 + (p[0] - 540) * z, 900 + (p[1] - 900) * z)
        if hm: hm = dz(hm); tag(c, "MONEY", clamp(hm[0], 80, 900), max(420, hm[1] - 46), GOLD)
        if hh: hh = dz(hh); tag(c, "HARD WORK", clamp(hh[0], 80, 900), hh[1] - 46)
    elif b <= 6:
        together(c, t)
        c.restore()
    else:
        c.restore()
        u = t - B[7]
        e = ease(seg(u, 0, 0.5))
        c.set_source_rgba(0.02, 0.02, 0.04, 0.8 * e); c.paint()
        glow(c, 540, 880, 380 + 40 * math.sin(u * 2.5), GOLD, 0.15 * e)
        for j in range(22):
            ph = (u * 0.3 + j * 0.137) % 1
            coin(c, 90 + (j * 211) % 820, 420 + ph * 900, 12, e * 0.7 * math.sin(math.pi * ph), u * 4 + j)
        zz = 1 + 0.06 * ease(seg(u, 0, 3.4))
        c.save(); c.translate(540, 900); c.scale(zz, zz); c.translate(-540, -900)
        text(c, "MONEY ALWAYS WINS.", 540, 820, 66, WHITE, e, "anton")
        text(c, "Unless your hard work buys assets.", 540, 900, 40, GOLD, ease(seg(u, 0.9, 1.4)), "bold")
        text(c, "Send this to someone who works hard.", 540, 1000, 30, GREY, ease(seg(u, 1.8, 2.3)), "bold")
        c.restore()
    counters(c, t)
    f = 1 - seg(t, B[b], B[b] + 0.22)
    if b > 0 and f > 0 and b < 7:
        c.set_source_rgba(1, 1, 1, 0.2 * f); c.paint()


def _sfx():
    s = [(B[i], "whoosh", 0.1) for i in range(1, 7)]
    s += [(2.2, "pedal", 0.1), (12.5, "stomp", 0.15), (13.4, "crash", 0.15), (16.0, "crack", 0.3), (16.05, "crash", 0.3),
          (19.0, "whoosh", 0.08), (22.5, "whoosh", 0.08), (20.0, "stomp", 0.2), (21.6, "crash", 0.12),
          (29.8, "register", 0.2), (30.5, "coin", 0.2), (34.6, "coins_pour", 0.3), (34.7, "chest", 0.2), (35.6, "whoosh", 0.12)]
    for k in range(18):
        s.append((0.4 + k * 0.8, "stomp", 0.03))
    return s


EP = {"seconds": T, "draw": draw, "music": "m04_dark_trap.mp3", "music_vol": 0.4, "mark": "", "sfx": _sfx()}
