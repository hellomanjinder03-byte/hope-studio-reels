"""Remake of @thatsneilryan DgJ0k6XkqM_ (48 s, 206K likes) "Studying with haters", money version, wordless.
Four stacked lanes on a dark stage, each a person at a desk with a crowd of grey haters throwing red insult cards.
MOTIVATION starts strong, gets hit, slumps, quits and walks off ($0). DISCIPLINE ignores the cards and stacks blue
cash every month, the haters drift away ($48,000). OBSESSION turns every thrown card into a purple step under his chair
and keeps going, the haters drop (most money). ANGER stands up and fights the crowd, builds nothing; then the lane turns
into EGO, the insults become a brick wall he hides behind. End: WHICH ONE ARE YOU?
Our differences: money not grades (live balance per lane), our insult words, our colours, 44 s instead of 48."""
import math
import numpy as np
import cairocffi as cairo
from ms import stick, coin, glow, label, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text
import arena as A

T = 44.0
Y0 = [262, 547, 832, 1117]
FL = 240                       # floor inside a lane
LH = 285
S = 0.86
ORANGE = (1.0, 0.6, 0.22); BLUE = (0.35, 0.62, 1.0); PURPLE = (0.66, 0.45, 1.0); RED = (0.95, 0.27, 0.3)
EGOC = (0.62, 0.14, 0.17); HATER = (0.5, 0.52, 0.57); BRICK = (0.95, 0.55, 0.28); CASHB = (0.3, 0.55, 0.95)
NAMES = [("MOTIVATION", ORANGE), ("DISCIPLINE", BLUE), ("OBSESSION", PURPLE), ("ANGER", RED)]
WORDS = ["GET A REAL JOB", "BROKE", "IT WON'T WORK", "LOL", "QUIT", "LAZY", "WHO ARE YOU?", "SCAM", "DREAMER"]
HX = [565 + j * 56 for j in range(7)]
EGO_T = 31.6

# ------------------------------------------------------------------ hater schedule
def hater_state(i, j, t):
    """returns (x, alpha, mode) mode: stand / walk / fall / gone"""
    x = HX[j]
    if i == 0:
        t0 = 10.0 + j * 0.25
        if t < t0: return x, 1, "stand"
        return x + (t - t0) * 260, 1, "walk"
    if i == 1:
        t0 = 15.0 + (6 - j) * 1.2
        if t < t0: return x, 1, "stand"
        return x + (t - t0) * 200, 1, "walk"
    if i == 2:
        t0 = 16.0 + ((j * 3) % 7) * 1.3
        if t < t0: return x, 1, "stand"
        return x, 1 - seg(t, t0 + 1.2, t0 + 1.8), "fall"
    t0 = 36.5 + j * 0.2
    if t < t0: return x, 1, "stand"
    return x + (t - t0) * 240, 1, "walk"


def extra_haters(t):
    """anger lane: more join the crowd"""
    out = []
    for k in range(3):
        tj = 18.0 + k * 1.6
        if t < tj: continue
        x = lerp(1150, 600 + k * 60, ease(seg(t, tj, tj + 1.2)))
        if t > 36.5: x += (t - 36.5) * 240
        out.append((x, t < tj + 1.2))
    return out


def throws(i):
    rnd = np.random.RandomState(11 + i)
    end = [9.4, 22.0, 24.0, 33.0][i]
    tt = 0.6 + i * 0.13; out = []
    while tt < end:
        j = rnd.randint(0, 7)
        out.append((tt, j, WORDS[rnd.randint(0, len(WORDS))], rnd.uniform(-1, 1)))
        tt += rnd.uniform(0.35, 0.7) if i != 0 or tt < 6.5 else rnd.uniform(0.18, 0.32)
    return out


THROWS = [throws(i) for i in range(4)]
FLY = 0.75


def card(c, x, y, word, rot, a=1.0, col=RED, s=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    A.font(c, 11, "bold"); w = c.text_extents(word)[4] + 12
    c.set_source_rgba(*col, a); A.rr(c, -w / 2, -10, w, 20, 3); c.fill()
    c.move_to(-w / 2 + 6, 4); c.set_source_rgba(1, 1, 1, a); c.show_text(word); c.new_path()
    c.restore()


# ------------------------------------------------------------------ props and people
def desk(c, x=200, col=WHITE, laptop_open=True, glowc=None):
    c.set_source_rgb(0.2, 0.21, 0.26); c.rectangle(x, FL - 78, 130, 9); c.fill()
    c.rectangle(x + 8, FL - 69, 7, 69); c.rectangle(x + 115, FL - 69, 7, 69); c.fill()
    c.set_source_rgb(0.62, 0.64, 0.7); c.rectangle(x + 40, FL - 84, 64, 6); c.fill()
    if laptop_open:
        c.save(); c.translate(x + 102, FL - 84); c.rotate(-0.25)
        c.set_source_rgb(0.62, 0.64, 0.7); c.rectangle(-4, -52, 6, 52); c.fill()
        if glowc:
            c.set_source_rgba(*glowc, 0.8); c.rectangle(-10, -48, 4, 44); c.fill()
        c.restore()
        if glowc: glow(c, x + 92, FL - 110, 60, glowc, 0.25)


def chair(c, x=110, lift=0.0):
    c.set_source_rgb(0.15, 0.16, 0.2)
    c.rectangle(x, FL - 52 - lift, 70, 8); c.fill()
    c.rectangle(x - 4, FL - 130 - lift, 9, 86); c.fill()
    c.rectangle(x + 30, FL - 44 - lift, 7, 44); c.fill()


def seated(c, x, lift=0.0, col=WHITE, hands=None, lean=0.2, head_down=0.0):
    seat = FL - 56 - lift
    hip = (x, seat)
    sh = (x + math.sin(lean) * 98 * S, seat - math.cos(lean) * 98 * S)
    feet = ((x + 44 * S, FL - lift * 0.0 if lift == 0 else seat + 60), (x + 56 * S, FL if lift == 0 else seat + 62))
    if hands is None: hands = ((sh[0] + 40, sh[1] + 50), (sh[0] + 50, sh[1] + 48))
    J = stick(c, hip, sh, hands, feet, S, col, lbend=(-1, -1), abend=(1, 1))
    return J


def typing(x, lift, t, speed=18, k=1.0):
    seat = FL - 56 - lift
    a1 = math.sin(t * speed); a2 = math.sin(t * speed + 1.9)
    return ((x + 92 + 4 * a1, FL - 88 - 5 * max(0, a1) * k - (lift if lift else 0) * 0), (x + 110 + 4 * a2, FL - 88 - 5 * max(0, a2) * k))


def standing(c, x, face=-1, col=HATER, hands=None, walk=None, s=0.8, lean=0.0, a=1.0):
    hiph = 84 * s
    if walk is not None:
        ph = walk; feet = ((x + 18 * math.sin(ph), FL - 10 * max(0, math.cos(ph))), (x - 18 * math.sin(ph), FL - 10 * max(0, -math.cos(ph))))
        bob = abs(math.sin(ph)) * 4
    else:
        feet = ((x - 13, FL), (x + 13, FL)); bob = 0
    hip = (x, FL - hiph + bob)
    sh = (hip[0] + face * math.sin(lean) * 98 * s, hip[1] - math.cos(lean) * 98 * s)
    if hands is None:
        sw = math.sin(walk) * 16 if walk is not None else 0
        hands = ((sh[0] - 18 - sw, sh[1] + 52), (sh[0] + 18 + sw, sh[1] + 52))
    lb = (-1, -1) if face > 0 else (1, 1); ab = (1, 1) if face > 0 else (-1, -1)
    return stick(c, hip, sh, hands, feet, s, col, lbend=lb, abend=ab, a=a)


def fallen(c, x, k, a):
    """hater toppling backwards (to the right)"""
    ang = ease(k) * 1.45
    hip = (x + 30 * ease(k), FL - lerp(67, 14, ease(k)))
    sh = (hip[0] + math.sin(ang) * 78, hip[1] - math.cos(ang) * 78)
    feet = ((x - 16, FL), (x - 26, FL))
    hands = ((sh[0] - 10, sh[1] - 30 * (1 - k) + 20), (sh[0] + 20, sh[1] - 20 * (1 - k) + 10))
    stick(c, hip, sh, hands, feet, 0.8, HATER, lbend=(1, 1), abend=(-1, -1), a=a)


def haters(c, i, t):
    hold = {}
    for (tt, j, w, r) in THROWS[i]:
        if tt - 0.35 <= t < tt + 0.15: hold[j] = seg(t, tt - 0.35, tt)
    for j in range(7):
        x, a, mode = hater_state(i, j, t)
        if a <= 0 or x > 1180: continue
        if mode == "fall":
            fallen(c, x, seg(t, 16.0 + ((j * 3) % 7) * 1.3, 16.0 + ((j * 3) % 7) * 1.3 + 0.5), a); continue
        if mode == "walk":
            standing(c, x, 1, walk=t * 9 + j, a=a); continue
        sway = math.sin(t * 2.2 + j) * 0.06
        hip_sh = (x - math.sin(sway) * 78, FL - 67 - 78)
        if j in hold:
            k = hold[j]
            arm = (hip_sh[0] + lerp(30, -40, ease(k)), hip_sh[1] + lerp(-40, -10, ease(k)))
            hands = ((hip_sh[0] - 14, hip_sh[1] + 50), arm)
        else:
            hands = None
        if i == 0 and t > 9.6:   # cheer as he leaves
            hands = ((hip_sh[0] - 22, hip_sh[1] - 48), (hip_sh[0] + 22, hip_sh[1] - 48 + 6 * math.sin(t * 12 + j)))
        standing(c, x, -1, hands=hands, lean=sway)
    if i == 3:
        for (x, w) in extra_haters(t):
            standing(c, x, -1 if not w or t < 36.5 else 1, walk=t * 9 if w else None)


def flying_cards(c, i, t, target):
    landed = []
    for n, (tt, j, w, r) in enumerate(THROWS[i]):
        if t < tt: break
        u = (t - tt) / FLY
        hx, _, _ = hater_state(i, j, tt)
        sx, sy = hx - 30, FL - 150
        tx, ty = target(tt)
        if u < 1:
            x = lerp(sx, tx, u); y = lerp(sy, ty, u) - 90 * math.sin(math.pi * u)
            card(c, x, y, w, r * 3 + u * 6 * r, 1)
        else:
            landed.append((n, tt, w, r, tx))
    return landed


# ------------------------------------------------------------------ the four lanes
def lane_motivation(c, t):
    desk(c, laptop_open=t < 9.4, glowc=ORANGE if t < 7.2 else None)
    chair(c)
    landed = None
    if t < 9.2:
        if t < 7.2:
            J = seated(c, 140, hands=typing(140, 0, t, 26), lean=0.28)
        else:
            k = ease(seg(t, 7.2, 7.7))
            sh_y = 0
            J = seated(c, 140, hands=((200, FL - 70), (215, FL - 66)), lean=lerp(0.28, -0.05, k))
    elif t < 11.6:
        k = ease(seg(t, 9.2, 9.6))
        x = lerp(150, -120, ease(seg(t, 9.6, 11.6)))
        J = standing(c, x, -1, col=WHITE, walk=t * 8 if t > 9.6 else None, s=S, lean=0.25 * k)
    else:
        J = None
    landed = flying_cards(c, 0, t, lambda tt: (165, FL - 150))
    rnd = np.random.RandomState(5)
    for n, tt, w, r, tx in landed:
        card(c, 150 + rnd.uniform(-40, 140), FL - 8, w, r * 0.4, 1, RED, 0.9)
    if J and t < 9.2 and t > 6.6:   # flinch stars
        for (tt, j, w, r) in THROWS[0]:
            if 0 < t - tt - FLY < 0.25:
                hd = J["head"]; glow(c, hd[0], hd[1], 40, RED, 0.5)


def lane_discipline(c, t):
    desk(c, glowc=BLUE)
    chair(c)
    J = seated(c, 140, hands=typing(140, 0, t, 14), lean=0.24)
    n = int(clamp((t - 0.8) / 1.35, 0, 18)) if t < 26 else 18
    for b in range(n):
        y = FL - 8 - b * 8
        c.set_source_rgb(*CASHB); A.rr(c, 345, y - 7, 46, 8, 2); c.fill()
        c.set_source_rgba(1, 1, 1, 0.35); c.rectangle(366, y - 7, 4, 8); c.fill()
    if n < 18 and t < 26:
        k = seg((t - 0.8) % 1.35, 0, 0.4)
        y = lerp(FL - 200, FL - 8 - n * 8, eout(k))
        c.set_source_rgba(*CASHB, k * 2 if k < 0.5 else 1); A.rr(c, 345, y - 7, 46, 8, 2); c.fill()
    landed = flying_cards(c, 1, t, lambda tt: (300, FL - 130))
    rnd = np.random.RandomState(6)
    for n2, tt, w, r, tx in landed:
        k = seg(t, tt + FLY, tt + FLY + 0.35)
        card(c, lerp(300, 420 + rnd.uniform(0, 120), k), lerp(FL - 130, FL - 8, eout(k)), w, r * 0.4, 1 - 0.3 * k, RED, 0.9)


def lane_obsession(c, t):
    landed_n = sum(1 for (tt, j, w, r) in THROWS[2] if t > tt + FLY)
    lift = min(70, landed_n * 1.9)
    # purple step pile
    rows = int(lift / 10)
    for rr_ in range(rows + 1):
        wdt = 190 + (rows - rr_) * 26
        y = FL - 10 * (rr_ + 1)
        if y < FL - lift - 2: break
        c.set_source_rgb(*PURPLE); A.rr(c, 70, y, wdt, 9, 2); c.fill()
        c.set_source_rgba(0, 0, 0, 0.25); c.rectangle(70, y + 7, wdt, 2); c.fill()
    for k in range(min(landed_n, 40)):   # slabs spreading along the floor
        c.set_source_rgba(*PURPLE, 0.85); A.rr(c, 300 + (k * 37) % 300, FL - 7 - ((k * 37) // 300) * 7, 30, 6, 2); c.fill()
    c.save(); c.translate(0, -lift)
    desk(c, glowc=PURPLE); chair(c)
    c.restore()
    hands = typing(140, 0, t, 22)
    hands = ((hands[0][0], hands[0][1] - lift), (hands[1][0], hands[1][1] - lift))
    c.save(); c.translate(0, -lift)
    J = seated(c, 140, hands=((hands[0][0], hands[0][1] + lift), (hands[1][0], hands[1][1] + lift)), lean=0.3)
    c.restore()
    # cards fly in and turn purple as they land
    for n, (tt, j, w, r) in enumerate(THROWS[2]):
        if t < tt: break
        u = (t - tt) / FLY
        hx, _, _ = hater_state(2, j, tt)
        if u < 1:
            x = lerp(hx - 30, 240, u); y = lerp(FL - 150, FL - 40 - lift, u) - 90 * math.sin(math.pi * u)
            mix = seg(u, 0.6, 1.0)
            col = tuple(lerp(a, b, mix) for a, b in zip(RED, PURPLE))
            card(c, x, y, w, r * 3 + u * 6 * r, 1, col)
        elif u < 1.4:
            glow(c, 240, FL - 30 - lift, 50, PURPLE, 0.6 * (1 - (u - 1) / 0.4))


def lane_anger(c, t):
    ego = t >= EGO_T
    col = WHITE if not ego else tuple(lerp(a, b, ease(seg(t, EGO_T, EGO_T + 0.6))) for a, b in zip(WHITE, EGOC))
    desk(c, glowc=RED if t < 2.8 else None, laptop_open=t < 2.8)
    chair(c)
    if t < 2.8:
        seated(c, 140, hands=typing(140, 0, t, 16), lean=0.24)
    elif not ego or t < 32.2:
        k = ease(seg(t, 2.8, 3.3))
        x = lerp(140, 290, ease(seg(t, 3.0, 3.8)))
        ph = math.sin(t * 7)
        sh = (x + 10, FL - 72 - 84)
        if t < 3.8:
            hands = None
        else:
            hands = ((sh[0] + 40 + 20 * ph, sh[1] - 20 - 30 * max(0, ph)), (sh[0] - 20, sh[1] + 40 - 50 * max(0, -ph)))
        J = standing(c, x, 1, col=col, hands=hands, s=S, lean=0.1)
        if t > 3.8:   # shouting
            hd = J["head"]
            for q in range(3):
                ph2 = (t * 2.2 + q / 3) % 1
                c.set_source_rgba(*RED, 0.8 * (1 - ph2)); c.set_line_width(3)
                c.arc(hd[0] + 24, hd[1], 14 + ph2 * 40, -0.6, 0.6); c.stroke()
            # throws cards back sometimes
            u = (t * 0.9) % 1
            if u < 0.6 and t < 33:
                card(c, lerp(hd[0] + 40, 620, u / 0.6), FL - 170 - 70 * math.sin(math.pi * u / 0.6), "NO U", u * 8)
    else:   # ego crouches at the desk behind the wall
        k = ease(seg(t, 32.2, 32.8))
        x = lerp(290, 175, k)
        hip = (x, FL - lerp(72, 44, k))
        sh = (hip[0] + lerp(10, 40, k), hip[1] - lerp(84, 64, k))
        stick(c, hip, sh, ((sh[0] - 10, sh[1] + 44), (sh[0] + 26, sh[1] + 40)), ((x - 14, FL), (x + 22, FL)), S, col, lbend=(-1, -1), abend=(1, 1))
    landed = flying_cards(c, 3, t, lambda tt: (300 if tt > 3.5 else 170, FL - 150))
    rnd = np.random.RandomState(7)
    floor_cards = []
    for n, tt, w, r, tx in landed:
        floor_cards.append((240 + rnd.uniform(0, 300), FL - 8, w, r * 0.4))
    # ego wall
    COLS, ROWS = 11, 8; BW, BH = 56, 22
    nb = COLS * ROWS
    placed = int(clamp((t - 32.4) / 5.2, 0, 1) * nb) if ego else 0
    for idx, (fx, fy, w, r) in enumerate(floor_cards):
        if idx < placed: continue
        card(c, fx, fy, w, r, 1, RED, 0.9)
    for b in (range(min(placed + 1, nb)) if ego and t > 32.4 else []):
        row, colm = b // COLS, b % COLS
        bx = 340 + colm * BW + (BW / 2 if row % 2 else 0); by = FL - BH * (row + 1)
        if bx > 1000: bx -= BW * COLS
        if b == placed:
            k = ((t - 32.4) / 5.2 * nb) % 1
            sx, sy = floor_cards[b % max(1, len(floor_cards))][:2] if floor_cards else (bx, FL)
            bx2 = lerp(sx, bx, eout(k)); by2 = lerp(sy, by, eout(k)) - 60 * math.sin(math.pi * k)
            c.set_source_rgb(*BRICK); A.rr(c, bx2 - BW / 2 + 2, by2, BW - 4, BH - 3, 2); c.fill()
            continue
        c.set_source_rgb(*BRICK); A.rr(c, bx - BW / 2 + 2, by, BW - 4, BH - 3, 2); c.fill()
        c.set_source_rgba(0.6, 0.3, 0.12, 1); c.rectangle(bx - BW / 2 + 2, by + BH - 6, BW - 4, 3); c.fill()
    if ego and t > 37.4:   # the wall closes over him: buried
        RB = [(cx_, r_) for r_ in range(5) for cx_ in range(5)]
        nr = int(clamp((t - 37.4) / 2.6, 0, 1) * len(RB))
        for q in range(min(nr + 1, len(RB))):
            cx_, r_ = RB[q]
            bx = 92 + cx_ * BW + (BW / 2 if r_ % 2 else 0); by = FL - BH * (r_ + 1)
            if q == nr:
                k = ((t - 37.4) / 2.6 * len(RB)) % 1
                bx = lerp(600, bx, eout(k)); by = lerp(FL - 200, by, eout(k)) - 50 * math.sin(math.pi * k)
            c.set_source_rgb(*BRICK); A.rr(c, bx - BW / 2 + 2, by, BW - 4, BH - 3, 2); c.fill()
            c.set_source_rgba(0.6, 0.3, 0.12, 1); c.rectangle(bx - BW / 2 + 2, by + BH - 6, BW - 4, 3); c.fill()


LANES = [lane_motivation, lane_discipline, lane_obsession, lane_anger]


def bal(i, t):
    if i == 0:
        if t < 6.6: return 400 * seg(t, 0.5, 6.6)
        return 400 * (1 - ease(seg(t, 9.6, 10.4)))
    if i == 1: return 48000 * seg(t, 0.8, 25.0)
    if i == 2: return 15000 * seg(t, 0.8, 16.0) + 105000 * seg(t, 16.0, 27.4) ** 1.6
    return 300 * seg(t, 0.4, 2.8)


REVEAL = [21.6, 25.0, 27.4, 30.4]


def lane_bg(c, i, t):
    nm, col = NAMES[i]
    ego = i == 3 and t >= EGO_T
    g = cairo.LinearGradient(0, 0, 0, FL)
    if ego:
        e = ease(seg(t, EGO_T, EGO_T + 0.6))
        g.add_color_stop_rgb(0, lerp(0.06, 0.2, e), 0.06, lerp(0.1, 0.07, e)); g.add_color_stop_rgb(1, lerp(0.1, 0.28, e), 0.08, lerp(0.16, 0.09, e))
    else:
        g.add_color_stop_rgb(0, 0.05, 0.06, 0.1); g.add_color_stop_rgb(1, 0.1, 0.11, 0.17)
    c.set_source(g); c.rectangle(0, 0, 1080, FL); c.fill()
    c.set_source_rgba(*col, 0.85); c.rectangle(0, FL, 1080, 3); c.fill()
    c.set_source_rgb(0.03, 0.03, 0.05); c.rectangle(0, FL + 3, 1080, LH - FL - 3); c.fill()
    # name
    if i == 3 and t >= EGO_T:
        k = ease(seg(t, EGO_T, EGO_T + 0.5))
        w = text(c, "ANGER", 150, FL + 34, 28, RED, 1 - k, "anton", "l")
        c.set_source_rgba(*RED, 1 - k); c.rectangle(146, FL + 22, (w + 8) * k, 4); c.fill()
        text(c, "EGO", 150, FL + 34, 28, (1, 0.3, 0.3), ease(seg(t, EGO_T + 0.3, EGO_T + 0.8)), "anton", "l")
    else:
        text(c, nm, 150, FL + 34, 28, col, 1, "anton", "l")
    # balance pill
    v = bal(i, t)
    s = f"${int(v):,}"
    r = seg(t, REVEAL[i], REVEAL[i] + 0.4)
    pc = (RED if i in (0, 3) else (CASHB if i == 1 else PURPLE)) if r > 0 else (0.25, 0.27, 0.33)
    A.font(c, 22, "bold"); w = c.text_extents(s)[4] + 24
    sc = 1 + 0.25 * eob(r) * (1 - seg(t, REVEAL[i] + 0.6, REVEAL[i] + 1.0)) if r > 0 else 1
    c.save(); c.translate(480, FL + 23); c.scale(sc, sc)
    if r > 0: glow(c, 0, 0, 90, pc, 0.35)
    A.rr(c, -w / 2, -16, w, 32, 16); c.set_source_rgb(*pc); c.fill()
    text(c, s, 0, 8, 22, WHITE, 1, "bold")
    c.restore()


# ------------------------------------------------------------------ camera
def lane_c(i): return Y0[i] + 135
L12 = (lane_c(1) + lane_c(2)) / 2
CAM = [(0.0, 1.0, 540, 830), (2.4, 1.0, 540, 830), (3.0, 1.3, 455, lane_c(2)), (6.4, 1.3, 455, lane_c(2)),
       (7.0, 1.55, 390, 600), (11.0, 1.55, 390, 600), (11.6, 1.0, 540, 830), (12.9, 1.0, 540, 830),
       (13.5, 1.38, 430, L12), (21.0, 1.38, 430, L12),
       (21.6, 1.0, 540, 830), (23.4, 1.0, 540, 830), (24.0, 1.38, 430, L12),
       (29.4, 1.38, 430, L12), (30.0, 1.5, 400, 1150), (39.6, 1.5, 420, 1150),
       (40.4, 0.82, 540, 840), (44.0, 0.84, 540, 840)]


def cam(t):
    for (t0, z0, x0, y0), (t1, z1, x1, y1) in zip(CAM, CAM[1:]):
        if t0 <= t < t1:
            k = ease(seg(t, t0, t1)) if t1 - t0 < 1.0 else seg(t, t0, t1) * 0.0
            if t1 - t0 >= 1.0:   # hold with a slow push
                d = seg(t, t0, t1)
                return z0 * (1 + 0.035 * d), x0, y0
            return lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    return CAM[-1][1], CAM[-1][2], CAM[-1][3]


def draw(c, t):
    c.set_source_rgb(0.03, 0.03, 0.05); c.paint()
    z, cx, cy = cam(t)
    c.save(); c.translate(540, 830); c.scale(z, z); c.translate(-cx, -cy)
    for i in range(4):
        c.save(); c.translate(0, Y0[i])
        c.rectangle(0, 0, 1080, LH); c.clip()
        lane_bg(c, i, t)
        haters(c, i, t)
        LANES[i](c, t)
        c.restore()
    c.restore()
    if t < 2.6:
        a = 1 - ease(seg(t, 2.2, 2.6))
        w1 = text(c, "Building wealth with ", 540, 236, 34, WHITE, 0, "bold")
        A.font(c, 34, "bold"); wa = c.text_extents("Building wealth with ")[4]; wb = c.text_extents("haters")[4]
        text(c, "Building wealth with ", 540 - (wa + wb) / 2, 236, 34, WHITE, a, "bold", "l")
        text(c, "haters", 540 - (wa + wb) / 2 + wa, 236, 34, (0.4, 0.85, 1.0), a, "bold", "l")
    e = ease(seg(t, 40.4, 41.0))
    if e > 0:
        text(c, "Which one are you?", 540, 300, 62, WHITE, e, "bold")
        k = eob(seg(t, 41.2, 41.6))
        if k > 0:
            c.save(); c.translate(540, 1395 - 60); c.scale(k, k)
            A.font(c, 26, "bold"); w = c.text_extents("COMMENT YOURS + SEND IT")[4] + 44
            A.rr(c, -w / 2, -26, w, 52, 26); c.set_source_rgb(*GOLD); c.fill()
            text(c, "COMMENT YOURS + SEND IT", 0, 9, 26, (0.08, 0.08, 0.1), 1, "bold")
            c.restore()


def _sfx():
    s = [(0.0, "whoosh", 0.08), (3.0, "whoosh", 0.1), (7.0, "whoosh", 0.1), (7.4, "laugh", 0.08), (9.4, "sigh", 0.2),
         (10.2, "laugh", 0.12), (11.6, "whoosh", 0.1), (13.5, "whoosh", 0.1), (21.6, "whoosh", 0.1), (21.8, "crack", 0.12),
         (24.0, "whoosh", 0.1), (25.0, "register", 0.2), (27.4, "coins_pour", 0.22), (30.0, "whoosh", 0.1), (30.4, "crack", 0.12),
         (EGO_T, "thunder", 0.12), (40.4, "whoosh", 0.14), (41.2, "coin", 0.18)]
    for k in range(12):
        s.append((32.6 + k * 0.6, "stomp", 0.06))
    for tt in (17.3, 19.9, 22.5):
        s.append((tt, "stomp", 0.07))
    return s


EP = {"seconds": T, "draw": draw, "music": "m01_tense_cinematic.mp3", "music_vol": 0.42, "mark": "", "sfx": _sfx()}
