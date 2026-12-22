"""Remake of @thequietfixx DepCNK_s74x (13 s, 186K shares, 1.46M likes, 38M views) THEY THREW BRICKS, HE BUILT WITH THEM.
Original beats (frame sheet 23 Dec): grey blue dusk, two cliffs with a gap. 1) close on a laughing crowd of black stick
figures holding bricks overhead. 2) wide: the crowd throws bricks across the gap at one figure alone on the right
cliff; a gold trophy hangs from a red balloon high above him. 3) close: he catches a brick, looks at it, lays it down.
4) bricks keep flying in, he stacks each one, the wall rises, the camera rises with it past carved words (WORK, LEARN,
BUILD, GROW). 5) the crowd again, still throwing. 6) wide: he stands on a tall tower (WORK LEARN BUILD GROW SUCCESS)
level with the trophy, the crowd tiny below. 7) close: he holds the balloon and trophy and looks down. 8) payoff joke
on the crowd (dropped, see runbook).
Our version (runbook): the bricks carry what people throw (GET A REAL JOB, YOU'LL FAIL, TOO LATE ...); each key brick
flips to a money word when he lays it (SKILL, SAVINGS, FIRST SALE, TEAM, OWN BUSINESS), a small balance counter climbs
with the tower; ending: he lowers a ladder and one of the crowd drops his brick and starts climbing. KEEP THROWING."""
import math
import numpy as np
import cairocffi as cairo
from ms import person, stick, glow, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, text
import arena as A

T = 14.0
RED = (0.95, 0.25, 0.25); INK = (0.04, 0.04, 0.05); CROWD = (0.12, 0.12, 0.15)
BW, BH = 100, 40                       # brick size (world)
TX0, TX1, HERO_X = 330, 630, 520       # tower span and where he stands
TOP = 1500                             # final tower height
TROPHY = (585, -1700)                  # where the trophy hangs before he takes it
CROWD_X = [-700, -610, -520, -430, -340, -250]
INSULTS = ["GET A REAL JOB", "YOU'LL FAIL", "TOO LATE", "WHO ARE YOU?", "STAY SMALL", "NO WAY"]
KEYS = [(40, "YOU'LL FAIL", "SKILL"), (380, "TOO LATE", "SAVINGS"), (760, "GET A REAL JOB", "FIRST SALE"),
        (1120, "STAY SMALL", "TEAM"), (1460, "NO WAY", "OWN BUSINESS")]
FOOT = (-165, 0)                       # ladder foot on the left cliff edge
LTOP = (TX0 + 10, -TOP)


def h_of(t):
    if t < 3.7: return 0.0
    if t < 3.9: return 40 * ease(seg(t, 3.7, 3.9))
    return 40 + (TOP - 40) * ease(seg(t, 3.9, 8.0))


def t_at_h(hh):
    lo, hi = 3.7, 8.0
    for _ in range(40):
        m = (lo + hi) / 2
        if h_of(m) < hh: lo = m
        else: hi = m
    return hi


KEY_T = [3.75] + [t_at_h(k[0]) for k in KEYS[1:]]

# ---------- camera keys: (time, cx, cy, zoom) ----------
WIDE = (0, -683, 0.6)
CAM = [(0.0, -470, -240, 2.1), (0.75, -470, -245, 2.25), (1.15, *WIDE), (2.55, 40, -700, 0.62),
       (2.95, 400, -160, 2.0), (3.85, 410, -170, 2.1), (4.25, None, None, 1.15), (6.55, None, None, 1.2),
       (6.75, -470, -190, 2.0), (7.3, -470, -195, 2.1), (7.55, *WIDE), (8.75, 20, -690, 0.62),
       (9.05, 400, -1620, 1.3), (9.95, 405, -1630, 1.38), (10.3, *WIDE), (14.0, -20, -700, 0.62)]
CUTS = {1.15: 0.4, 2.95: 0.35, 4.25: 0.4, 6.75: 0.2, 7.55: 0.25, 9.05: 0.3, 10.3: 0.35}


def follow(t):
    return (300, -h_of(t) - 80)


def cam(t):
    def at(i, tt):
        k = CAM[i]
        if k[1] is None:
            fx, fy = follow(tt); return fx, fy, k[3]
        return k[1], k[2], k[3]
    for i in range(len(CAM) - 1):
        t0, t1 = CAM[i][0], CAM[i + 1][0]
        if t0 <= t < t1:
            a = at(i, t); b = at(i + 1, t)
            d = CUTS.get(t1)
            # hold-drift between keys; a quick eased move in the last d seconds before a key with a cut time
            if d:
                k = ease(seg(t, t1 - d, t1))
                a2 = at(i, t) if CAM[i + 1][1] is not None or CAM[i][1] is None else at(i, t)
                return (lerp(a2[0], b[0], k), lerp(a2[1], b[1], k), math.exp(lerp(math.log(a2[2]), math.log(b[2]), k)))
            k = seg(t, t0, t1)
            return (lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k))
    k = CAM[-1]; return k[1], k[2], k[3]


# ---------- the brick schedule ----------
FLY = 0.85
LAUNCH = []                                       # (launch time, thrower index, kind, word)
i = 0
tt = 0.15
while tt < 2.3:
    LAUNCH.append((tt, (i * 4 + 1) % 6, "pile", INSULTS[i % 6])); i += 1; tt += 0.27
LAUNCH.append((2.15, 5, "catch", "YOU'LL FAIL"))
tt = 3.3
while tt < 7.7:
    LAUNCH.append((tt, (i * 4 + 1) % 6, "build", INSULTS[i % 6])); i += 1; tt += 0.32
tt = 7.8
while tt < 13.4:
    th = (i * 4 + 1) % 6
    if th == 5 and tt > 10.2: th = 3
    LAUNCH.append((tt, th, "miss", INSULTS[i % 6])); i += 1; tt += 0.38


def hero_hand_catch(t):
    hh = h_of(t)
    return (HERO_X - 70, -hh - 200)


def thrower_hand(j, t):
    return (CROWD_X[j] + 20, crowd_ground(j) - 300)


def crowd_ground(j):
    return 0


def brick(c, x, y, ang, word, col_txt=(0.85, 0.85, 0.88), a=1.0, flip=1.0, face=(0.2, 0.2, 0.24)):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(1, max(0.02, abs(flip)))
    c.set_source_rgba(0.07, 0.07, 0.09, a); A.rr(c, -BW / 2 - 3, -BH / 2 - 3, BW + 6, BH + 6, 5); c.fill()
    c.set_source_rgba(*face, a); A.rr(c, -BW / 2, -BH / 2, BW, BH, 4); c.fill()
    c.set_source_rgba(1, 1, 1, 0.08 * a); c.rectangle(-BW / 2 + 4, -BH / 2 + 3, BW - 8, 5); c.fill()
    if word:
        text(c, word, 0, 6, 15, col_txt, a, "bold", "c", maxw=BW - 10)
    c.restore()


def flight(L, t):
    t0, j, kind, w = L
    k = (t - t0) / FLY
    p0 = thrower_hand(j, t0)
    if kind == "pile":
        n = LAUNCH.index(L)
        p1 = (650 + (n * 47) % 110, -18 - (n % 2) * 36)
    elif kind == "catch":
        p1 = (HERO_X - 75, -200)
    elif kind == "build":
        p1 = hero_hand_catch(t0 + FLY)
    else:
        p1 = (TX0 - 40, -560 - (hash(w) % 5) * 40)
    if k <= 1:
        x = lerp(p0[0], p1[0], k); y = lerp(p0[1], p1[1], k) - 330 * math.sin(math.pi * k)
        return x, y, (t - t0) * 9, k
    if kind == "miss":   # bounce off the tower face and fall into the gap
        f = (t - t0 - FLY)
        return p1[0] - 120 * f, p1[1] + 900 * f * f + 60 * f, (t - t0) * 9, k
    return None


def scene(c, t):
    hh = h_of(t)
    # ---- far background (world space, slight parallax handled by drawing big) ----
    c.set_source_rgb(0.2, 0.22, 0.28)
    c.move_to(-2600, 200)
    for q in range(0, 27):
        x = -2600 + q * 200; c.line_to(x, -260 - 160 * abs(math.sin(q * 1.7)) - 90 * (q % 3))
    c.line_to(2600, 200); c.close_path(); c.fill()
    # ---- cliffs ----
    c.set_source_rgb(0.1, 0.1, 0.13)
    c.move_to(-2000, 0); c.line_to(-150, 0)
    for q in range(14): c.line_to(-150 - 18 * ((q * 7) % 3), q * 70)
    c.line_to(-2000, 1200); c.close_path(); c.fill()
    c.move_to(2000, 0); c.line_to(150, 0)
    for q in range(14): c.line_to(150 + 18 * ((q * 5) % 3), q * 70)
    c.line_to(2000, 1200); c.close_path(); c.fill()
    c.set_source_rgba(1, 1, 1, 0.12); c.set_line_width(4)
    c.move_to(-2000, 1); c.line_to(-150, 1); c.stroke(); c.move_to(150, 1); c.line_to(2000, 1); c.stroke()
    # ---- balloon + trophy (before he takes it) ----
    took = t > 8.35
    if not took:
        bob = math.sin(t * 2.2) * 10
        trophy(c, TROPHY[0], TROPHY[1] + bob, t)
    # ---- the tower ----
    if hh > 0.5:
        c.set_source_rgb(0.16, 0.16, 0.2); c.rectangle(TX0, -hh, TX1 - TX0, hh); c.fill()
        c.set_source_rgba(0.06, 0.06, 0.08, 1); c.set_line_width(4)
        rows = int(hh // BH) + 1
        for r in range(rows):
            y = -r * BH
            if y - BH < -hh - 1: pass
            c.move_to(TX0, max(-hh, y)); c.line_to(TX1, max(-hh, y)); c.stroke()
            off = 50 if r % 2 else 0
            for x in range(TX0 + off, TX1, BW):
                if x > TX0:
                    c.move_to(x, max(-hh, y)); c.line_to(x, max(-hh, y - BH)); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.1); c.rectangle(TX1 - 10, -hh, 10, hh); c.fill()
    # rubble pile from the first bricks (at the tower's right foot)
    for L in LAUNCH:
        if L[2] == "pile" and t > L[0] + FLY:
            n = LAUNCH.index(L)
            px = 650 + (n * 47) % 120; py = -18 - (n % 2) * 36
            brick(c, px, py, 0.1 * ((n % 3) - 1), L[3], a=1.0)
    # carved words + flipping key bricks
    for (hk, bad, good), tk in zip(KEYS, KEY_T):
        if t < tk - 0.4: continue
        y = -hk + BH / 2
        f = seg(t, tk, tk + 0.25)
        flipv = math.cos(math.pi * f)
        word = bad if f < 0.5 else good
        col = RED if f < 0.5 else (0.1, 0.08, 0.02)
        face = (0.2, 0.2, 0.24) if f < 0.5 else GOLD
        if hk == 40 and t < 3.68: continue
        brick(c, TX0 + BW / 2 + 4, y, 0, word, col, 1.0, flipv, face)
        if f >= 1:
            ga = 1 - seg(t, tk + 0.25, tk + 1.0)
            glow(c, TX0 + BW / 2, y, 140, GOLD, 0.5 * ga)
            cx_, cy_, z_ = cam(t); sy = 960 + (y - cy_) * z_
            if 200 < sy < 1380:
                text(c, good, TX0 - 22, y + 11, 30, GOLD, ease(seg(t, tk + 0.2, tk + 0.5)), "bold", "r")
    # ---- ladder ----
    lk = ease(seg(t, 10.35, 11.1))
    if lk > 0:
        bot = (lerp(LTOP[0], FOOT[0], lk), lerp(LTOP[1], FOOT[1], lk))
        dx, dy = bot[0] - LTOP[0], bot[1] - LTOP[1]; L = math.hypot(dx, dy); nx, ny = -dy / L * 22, dx / L * 22
        c.set_source_rgb(0.75, 0.55, 0.25); c.set_line_width(7)
        for s_ in (-1, 1):
            c.move_to(LTOP[0] + nx * s_, LTOP[1] + ny * s_); c.line_to(bot[0] + nx * s_, bot[1] + ny * s_); c.stroke()
        c.set_line_width(5)
        for q in range(int(L // 45)):
            u = (q + 0.5) * 45 / L; px, py = LTOP[0] + dx * u, LTOP[1] + dy * u
            c.move_to(px - nx, py - ny); c.line_to(px + nx, py + ny); c.stroke()
    # ---- crowd ----
    for j, x in enumerate(CROWD_X):
        draw_crowd(c, j, x, t)
    # ---- hero ----
    draw_hero(c, t, hh)
    # ---- flying bricks ----
    for L in LAUNCH:
        if L[0] <= t:
            if L[2] == "catch" and t > L[0] + FLY: continue
            if L[2] in ("build", "pile") and t > L[0] + FLY: continue
            if L[2] == "miss" and t > L[0] + FLY + 1.2: continue
            f = flight(L, t)
            if f:
                brick(c, f[0], f[1], f[2], L[3])


def trophy(c, x, y, t, a=1.0):
    # string + balloon above, cup below
    bx, by = x + math.sin(t * 1.3) * 8, y - 190
    c.set_source_rgba(0.85, 0.85, 0.85, 0.8 * a); c.set_line_width(2.5)
    c.move_to(x, y - 30); c.curve_to(x + 10, y - 90, bx - 10, by + 100, bx, by + 52); c.stroke()
    c.save(); c.translate(bx, by); c.scale(1, 1.18)
    c.arc(0, 0, 46, 0, 2 * math.pi); c.set_source_rgba(0.82, 0.08, 0.1, a); c.fill()
    c.arc(-14, -16, 10, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.35 * a); c.fill()
    c.restore()
    glow(c, x, y, 90, GOLD, 0.35 * a)
    c.set_source_rgba(*GOLD, a)
    c.move_to(x - 28, y - 30); c.line_to(x + 28, y - 30); c.curve_to(x + 26, y + 6, x + 8, y + 10, x + 6, y + 14)
    c.line_to(x + 6, y + 24); c.line_to(x + 18, y + 30); c.line_to(x - 18, y + 30); c.line_to(x - 6, y + 24)
    c.line_to(x - 6, y + 14); c.curve_to(x - 8, y + 10, x - 26, y + 6, x - 28, y - 30); c.close_path(); c.fill()


def eyes(c, head, face, s, up=0.0):
    for dx in (-5, 7):
        c.arc(head[0] + face * (dx + 6) * s, head[1] - 3 * s - up * 6 * s, 3.2 * s, 0, 2 * math.pi)
        c.set_source_rgb(0.95, 0.95, 0.95); c.fill()


def draw_crowd(c, j, x, t):
    s = 1.2
    climber = j == 5 and t > 10.85
    if climber:
        draw_climber(c, t); return
    # last throw by this figure
    mine = [L for L in LAUNCH if L[1] == j and L[0] <= t + 0.35]
    k_throw = 1.0
    if mine:
        lt = mine[-1][0]; k_throw = (t - (lt - 0.35)) / 0.6
    laugh = math.sin(t * 13 + j * 1.3) * 0.5 + 0.5
    look_up = ease(seg(t, 7.6, 8.6)) * (0.45 if j != 5 else 0.6)
    P = {"lean": -0.05 - 0.06 * laugh - 0.12 * look_up, "head": -0.25 * laugh - look_up}
    if k_throw < 1:   # wind up behind the head, then whip forward
        if k_throw < 0.58:
            w = ease(k_throw / 0.58); P["armL"] = (lerp(2.6, 3.4, w), 0.2); P["armR"] = (lerp(2.6, 3.3, w), 0.3); P["lean"] = -0.2 * w
        else:
            w = eout((k_throw - 0.58) / 0.42); P["armL"] = (lerp(3.4, 1.1, w), 0.1); P["armR"] = (lerp(3.3, 1.0, w), 0.1); P["lean"] = lerp(-0.2, 0.18, w)
        holding = k_throw < 0.58
    else:   # holding the next brick overhead, or pointing and laughing
        P["armL"] = (2.75, 0.25); P["armR"] = (2.7, 0.35); holding = True
    if j == 5 and 10.2 < t <= 10.85:   # the one who stops: lowers his brick and lets it drop
        d = ease(seg(t, 10.2, 10.55)); P["armL"] = (lerp(2.75, 0.4, d), 0.3); P["armR"] = (lerp(2.7, 0.5, d), 0.3)
        P["head"] = -0.6; P["lean"] = 0.0; holding = False
    bob = laugh * 6
    hd = person(c, x, -84 * s - bob, s, P, CROWD, face=1)
    eyes(c, hd, 1, s, laugh * 0.5)
    if holding:
        brick(c, hd[0] + 8, hd[1] - 62 - bob * 0.3, 0.05, INSULTS[(j * 2 + int(t / 1.7)) % 6] if t < 3 or 6.6 < t < 7.6 else INSULTS[j % 6])
    if j == 5 and 10.4 < t < 11.6:   # his dropped brick falls into the gap
        f = t - 10.4
        brick(c, x + 30 + 60 * f, -40 + 700 * f * f, f * 4, "TOO LATE")


def draw_climber(c, t):
    s = 1.2
    if t < 11.45:   # walks to the ladder foot
        k = ease(seg(t, 10.85, 11.45)); x = lerp(-250, FOOT[0] - 10, k); ph = t * 12
        hip = (x, -84 * s + abs(math.sin(ph)) * 4); sh = (x + 4, hip[1] - 68 * s)
        st = 22 * s
        feet = [(x + math.sin(ph) * st, 0), (x - math.sin(ph) * st, 0)]
        hands = [(sh[0] - math.sin(ph) * 18, sh[1] + 58), (sh[0] + math.sin(ph) * 18, sh[1] + 58)]
        J = stick(c, hip, sh, hands, feet, s, CROWD, lbend=(-1, -1))
        eyes(c, J["head"], 1, s, 0.5)
        return
    u = 0.02 + 0.2 * seg(t, 11.45, 14.0)   # fraction up the ladder
    dx, dy = LTOP[0] - FOOT[0], LTOP[1] - FOOT[1]; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
    base = (FOOT[0] + dx * u, FOOT[1] + dy * u)
    ph = (t - 11.45) * 6
    off = (-uy * -30, ux * -30)   # stand a little off the rails, on the near side
    hip = (base[0] - 26, base[1] - 10)
    sh = (hip[0] + ux * 70, hip[1] + uy * 70)
    hands = [(base[0] + ux * (150 + 22 * math.sin(ph)), base[1] + uy * (150 + 22 * math.sin(ph))),
             (base[0] + ux * (150 - 22 * math.sin(ph)), base[1] + uy * (150 - 22 * math.sin(ph)))]
    feet = [(base[0] + ux * (-60 + 22 * math.sin(ph)), base[1] + uy * (-60 + 22 * math.sin(ph))),
            (base[0] + ux * (-60 - 22 * math.sin(ph)), base[1] + uy * (-60 - 22 * math.sin(ph)))]
    J = stick(c, hip, sh, hands, feet, s, CROWD, abend=(-1, -1), lbend=(1, 1))
    eyes(c, J["head"], 1, s, 0.8)


def draw_hero(c, t, hh):
    s = 1.3; g = -hh
    x = HERO_X
    face = -1
    hip = (x, g - 84 * s); sh = (x - 3 * s, hip[1] - 68 * s)
    feet = [(x - 14 * s, g), (x + 14 * s, g)]
    rest = [(sh[0] - 14 * s, sh[1] + 62 * s), (sh[0] + 14 * s, sh[1] + 62 * s)]
    hands = rest; held = None; held_word = None; up = 0.0
    if t < 2.8:   # stands alone, flinches as bricks land
        fl = max([math.sin(math.pi * seg(t, L[0] + FLY - 0.1, L[0] + FLY + 0.2)) for L in LAUNCH if L[2] == "pile"] + [0])
        hip = (x + 6 * fl, hip[1] + 4 * fl); sh = (x + 10 * fl, sh[1] + 10 * fl)
        hands = [(sh[0] - 20, sh[1] + 40 - 20 * fl), (sh[0] + 4, sh[1] + 44 - 20 * fl)]
    elif t < 3.0:   # reaches up, catches
        k = ease(seg(t, 2.8, 3.0)); tgt = (HERO_X - 75, -200)
        hands = [(lerp(rest[0][0], tgt[0] - 12, k), lerp(rest[0][1], tgt[1], k)), (lerp(rest[1][0], tgt[0] + 12, k), lerp(rest[1][1], tgt[1], k))]
        if t > 2.97: held = tgt; held_word = "YOU'LL FAIL"
    elif t < 3.5:   # looks at it
        k = ease(seg(t, 3.0, 3.25)); p = (lerp(HERO_X - 75, HERO_X - 85, k), lerp(-200, -175, k) + math.sin(t * 5) * 3)
        hands = [(p[0] - 30, p[1] + 10), (p[0] + 30, p[1] + 10)]; held = p; held_word = "YOU'LL FAIL"; up = -0.3
    elif t < 3.72:   # bends and lays it down
        k = ease(seg(t, 3.5, 3.72)); p = (lerp(HERO_X - 85, TX0 + BW / 2 + 4, k), lerp(-175, -20, k))
        hip = (x + 10 * k, hip[1] + 30 * k); sh = (x - 40 * k, sh[1] + 70 * k)
        hands = [(p[0] - 30, p[1] + 8), (p[0] + 30, p[1] + 8)]; held = p; held_word = "YOU'LL FAIL"
    elif t < 8.05:   # builds: catch from the left, lay at his feet, repeat
        ph = ((t - 3.3) % 0.32) / 0.32
        lift = math.sin(math.pi * ph)
        catch = hero_hand_catch(t)
        lay = (x - 120, g - 10)
        k = 0.5 - 0.5 * math.cos(2 * math.pi * ph)
        p = (lerp(catch[0], lay[0], k), lerp(catch[1], lay[1], k))
        hip = (x + 6 * k, hip[1] + 20 * k); sh = (x - 30 * k, sh[1] + 50 * k)
        hands = [(p[0] - 26, p[1]), (p[0] + 26, p[1] + 4)]
        if t > 3.9: held = p; held_word = ""
        up = 0.3 * (1 - k)
    else:   # turns, takes the trophy, then looks down and lowers the ladder
        face = 1
        k = ease(seg(t, 8.05, 8.35))
        hip = (x, g - 84 * s); sh = (x + 3 * s, hip[1] - 68 * s)
        tro = (lerp(TROPHY[0], x + 58, ease(seg(t, 8.35, 8.8))), lerp(TROPHY[1], g - 140, ease(seg(t, 8.35, 8.8))))
        hR = (lerp(rest[1][0], TROPHY[0] - 4, k), lerp(rest[1][1], TROPHY[1] + 28, k)) if t < 8.35 else (tro[0] - 4, tro[1] + 28)
        hL = rest[0]
        if t > 9.95:   # turns back to the crowd, lowers the ladder with the free hand
            face = -1; sh = (x - 3 * s, sh[1])
            lk = ease(seg(t, 10.0, 10.4))
            hL = (lerp(rest[0][0], LTOP[0] + 20, lk), lerp(rest[0][1], LTOP[1] - 30, lk))
            up = -0.5
        hands = [hL, hR]
        if t > 8.35:
            bob = math.sin(t * 2.2) * 4
            trophy(c, tro[0], tro[1] + bob, t)
        if t > 8.4:
            glow(c, x, g - 190, 230, GOLD, 0.22 * ease(seg(t, 8.4, 9.0)))
    J = stick(c, hip, sh, hands, feet, s, INK, lbend=(face, face))
    eyes(c, J["head"], face, s, up)
    if held is not None:
        brick(c, held[0], held[1], 0, held_word, RED if held_word else (0.85, 0.85, 0.88))


def draw(c, t):
    g = cairo.LinearGradient(0, 0, 0, 1920)
    g.add_color_stop_rgb(0, 0.36, 0.39, 0.47); g.add_color_stop_rgb(0.7, 0.27, 0.29, 0.36); g.add_color_stop_rgb(1, 0.2, 0.21, 0.27)
    c.set_source(g); c.paint()
    cx, cy, z = cam(t)
    c.save(); c.translate(540, 960); c.scale(z, z); c.translate(-cx, -cy)
    scene(c, t)
    c.restore()
    # hook text, then the balance counter, then the end words
    ha = 1 - ease(seg(t, 2.2, 2.5))
    if ha > 0:
        text(c, "THEY THREW BRICKS.", 540, 330, 78, WHITE, ha, "anton")
    ca = ease(seg(t, 4.0, 4.3)) * (1 - ease(seg(t, 11.3, 11.6)))
    if ca > 0:
        v = int(round(250000 * h_of(t) / TOP / 100.0)) * 100
        A.rr(c, 330, 228, 420, 118, 22); c.set_source_rgba(0.03, 0.03, 0.05, 0.72 * ca); c.fill()
        text(c, "WHAT HE BUILT", 540, 268, 24, (0.8, 0.82, 0.86), ca, "bold")
        text(c, f"${v:,}", 540, 328, 52, GOLD, ca, "anton")
    ea = ease(seg(t, 11.55, 12.0))
    if ea > 0:
        text(c, "KEEP THROWING.", 470, 330 + 14 * (1 - ea), 84, WHITE, ea, "anton")


SFX = [(0.05, "laugh", 0.10)]
for L in LAUNCH:
    if L[2] in ("build",) and L[0] > 4.0:
        SFX.append((L[0] + FLY, "stomp", 0.035))
    if L[2] == "pile":
        SFX.append((L[0] + FLY, "stomp", 0.05))
SFX += [(2.97, "stomp", 0.12), (3.75, "coin", 0.25)] + [(tk, "coin", 0.18) for tk in KEY_T[1:]] + \
       [(6.75, "laugh", 0.07), (8.35, "chest", 0.2), (10.35, "whoosh", 0.18), (12.0, "coins_pour", 0.1)]
EP = {"seconds": T, "draw": draw, "music": "m03_upbeat_tech.mp3", "music_vol": 0.55, "mark": "", "sfx": SFX}
