"""Remake of @thesticksaga DU51XG3kyis (6 s neon loop, 102,762 shares / 49.9K likes, 1.67M views)
YOU THINK YOU'RE CHASING MONEY.
Original beats (frame sheet studied 1 Jan 2027): black reflective floor, side view. A blue stick figure labelled
YOUR BOSS stands on a little tracked cart and holds a long fishing rod forward; a red $ coin dangles on the line just in
front of a red stick figure labelled YOU, who runs flat out after it, front hand reaching. A thin line ties YOU to the
front of the cart, so while he chases the coin he is pulling his boss along. The camera slowly pushes in on YOU until
the boss is half out of frame; the coin never gets closer. Loops.
Our version (small changes only, as the TOPICS row says): gold coin, a HUD with the boss's DISTANCE climbing while
YOU CAUGHT stays 0; then a short second beat: YOU stops, looks back at the rope, snaps it, the coin drops off the line,
he picks it up off the floor himself and starts his own little cart labelled SIDE INCOME, coins land on it (YOU OWN 6).
Wordless, 11 s."""
import math
from ms import stick, glow, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, text, coin, rr
from ms_eps.posekit import P, mix, track, standp, draw_pose
import cairocffi as cairo

T = 11.2
RED = (1.0, 0.30, 0.26)
BLUE = (0.36, 0.60, 1.0)
FY = 1000.0          # world floor
SF = 1250.0          # floor on screen
CX0, CY0 = 300.0, 520.0
CART = (250.0, 420.0)
YX = 610.0           # YOU hip x while running
SNAP = 7.45
DROPS = [9.75, 10.0, 10.25, 10.5, 10.75]


def cam(t):
    """zoom: wide, push in on YOU during the chase, back out for the twist"""
    zin = ease(seg(t, 0.2, 6.4)); zout = ease(seg(t, 6.6, 7.4))
    z = lerp(lerp(1.85, 2.35, zin), 1.62, zout)
    cx = lerp(lerp(500, 600, zin), 575, zout)
    return z, cx


def runpose(t, amp, x):
    ph = t * 10.5
    bob = abs(math.sin(ph)) * 9 * amp
    hip = (x, FY - 84 + bob * 0.6 + 6 * amp)
    lean = 0.04 + 0.34 * amp
    sh = (hip[0] + math.sin(lean) * 92, hip[1] - math.cos(lean) * 92)
    st = 50 * amp
    fL = (x + st * math.sin(ph) - 16 * (1 - amp), FY - max(0, -math.cos(ph)) * 30 * amp)
    fR = (x + st * math.sin(ph + math.pi) + 16 * (1 - amp), FY - max(0, -math.cos(ph + math.pi)) * 30 * amp)
    reach = (sh[0] + lerp(14, 64, amp) + 6 * math.sin(ph) * amp, sh[1] + lerp(62, -4, amp))
    back = (sh[0] + lerp(-14, -46, amp) - 12 * math.sin(ph) * amp, sh[1] + lerp(62, 34, amp))
    return P(hip, sh, back, reach, fL, fR)


def you_pose(t):
    """returns pose, face"""
    if t < 7.0:
        amp = 1 - ease(seg(t, 6.45, 7.0))
        return runpose(t, amp, YX), 1
    st = standp(YX, FY)
    if t < 7.65:
        # turned round, grab the rope, snap it
        g = P(st["hip"], st["sh"], (YX - 54, FY - 70), (YX - 30, FY - 74), st["fL"], st["fR"])
        snap = P((YX + 4, FY - 80), (YX + 10, FY - 176), (YX - 70, FY - 104), (YX + 8, FY - 120), st["fL"], st["fR"])
        return track([(7.0, st), (7.25, g), (SNAP - 0.05, g), (SNAP + 0.1, snap), (7.65, snap)], t), -1

    def walk(tt):
        k = ease(seg(tt, 7.65, 8.0)); x = lerp(YX, 614, k); ph = (tt - 7.65) * 14
        sw = math.sin(ph) * 14 * (1 - abs(2 * k - 1))
        return P((x, FY - 84 + abs(math.sin(ph)) * 3), (x + 6, FY - 180), (x - 14 - sw, FY - 118), (x + 14 + sw, FY - 118),
                 (x - 16 + 18 * math.sin(ph) * (1 - k), FY - 6 * max(0, math.cos(ph)) * (1 - k)),
                 (x + 16 - 18 * math.sin(ph) * (1 - k), FY))
    crouch = P((612, FY - 52), (660, FY - 120), (636, FY - 60), (666, FY - 14), (598, FY), (638, FY))
    hold = P((616, FY - 84), (622, FY - 180), (596, FY - 120), (684, FY - 168), (600, FY), (632, FY))
    place = P((616, FY - 84), (636, FY - 174), (616, FY - 110), (690, FY - 92), (600, FY), (632, FY))
    proud = P((606, FY - 84), (608, FY - 180), (578, FY - 130), (638, FY - 130), (586, FY), (626, FY))
    ks = [(7.65, walk), (8.0, walk), (8.25, crouch), (8.4, crouch), (8.7, hold), (9.15, hold), (9.45, place), (9.6, place), (9.95, proud)]
    p = track(ks, t)
    if t > 9.95:   # small happy bounce on each coin
        b = sum(math.sin(math.pi * seg(t, d, d + 0.22)) for d in DROPS) * 6
        p = {k: (v[0], v[1] - b) for k, v in p.items()}
    return p, 1


def boss(c, t, stopped):
    top = FY - 52
    bx = 334
    bob = 2 * math.sin(t * 10.5) * (1 - stopped)
    hip = (bx, top - 84 + bob)
    sh = (bx + 6, top - 180 + bob)
    lower = ease(seg(t, 8.1, 8.7))
    hA = (lerp(sh[0] + 46, sh[0] + 20, lower), lerp(sh[1] + 30, sh[1] + 60, lower))
    hB = (lerp(sh[0] + 26, sh[0] + 4, lower), lerp(sh[1] + 48, sh[1] + 70, lower))
    glow(c, bx, top - 110, 150, BLUE, 0.16)
    stick(c, hip, sh, [hB, hA], [(bx - 18, top), (bx + 18, top)], 1.0, BLUE, abend=(1, 1), lbend=(-1, -1))
    # rod: butt behind the back hand, bends up and forward to the tip
    wob = 6 * math.sin(t * 7.0) * (1 - stopped)
    droop = 70 * lower
    ang = lerp(-0.42, -0.05, lower)
    butt = (hB[0] - 26 * math.cos(ang), hB[1] - 26 * math.sin(ang))
    tip = (lerp(706, 560, lower), FY - 336 + wob + droop)
    ctrl = (lerp(hA[0], tip[0], 0.45), tip[1] - 40 + droop * 0.3)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for w, a in ((12, 0.15), (4, 1.0)):
        c.set_source_rgba(*BLUE, a); c.set_line_width(w)
        c.move_to(*butt); c.curve_to(hA[0], hA[1], ctrl[0], ctrl[1], *tip); c.stroke()
    return hip, sh, tip


def cart(c, x0, x1, roll, col, a=1.0, top_h=52, wheels=5, build=1.0):
    y = FY
    c.set_line_width(4)
    n = wheels
    r = 19
    for i in range(n):
        kk = eob(seg(build, i / n * 0.6, i / n * 0.6 + 0.3))
        if kk <= 0:
            continue
        wx = lerp(x0 + r + 4, x1 - r - 4, i / max(1, n - 1)); wy = y - r - 1
        glow(c, wx, wy, 34 * kk, col, 0.18 * a)
        c.set_source_rgba(*col, a); c.arc(wx, wy, r * kk, 0, 2 * math.pi); c.stroke()
        c.arc(wx, wy, r * 0.5 * kk, 0, 2 * math.pi); c.stroke()
        sp = roll / r + i
        c.move_to(wx + math.cos(sp) * r * 0.5 * kk, wy + math.sin(sp) * r * 0.5 * kk)
        c.line_to(wx + math.cos(sp) * r * kk, wy + math.sin(sp) * r * kk); c.stroke()
    kb = eout(seg(build, 0.65, 1.0))
    if kb > 0:
        glow(c, (x0 + x1) / 2, y - top_h + 6, (x1 - x0) * 0.6, col, 0.12 * a * kb)
        c.set_source_rgba(*col, a * kb); rr(c, x0, y - top_h, (x1 - x0) * kb, 14, 6); c.stroke()


def dollar_coin(c, x, y, r=17, a=1.0, spin=0.0):
    glow(c, x, y, r * 3, GOLD, 0.35 * a)
    coin(c, x, y, r, a, spin)
    sx = max(0.15, abs(math.cos(spin)))
    if sx > 0.6:
        text(c, "$", x, y + r * 0.42, int(r * 1.15), (0.45, 0.28, 0.02), a, "bold")


def rope(c, p0, p1, sag, a=1.0, col=(0.86, 0.86, 0.9)):
    mx, my = (p0[0] + p1[0]) / 2, max(p0[1], p1[1]) + sag
    c.set_source_rgba(*col, a); c.set_line_width(3)
    c.move_to(*p0); c.curve_to(mx, my, mx, my, *p1); c.stroke()


def ticks(c, off):
    c.set_line_width(3)
    o = off % 110
    for i in range(-2, 14):
        x = i * 110 - o
        c.set_source_rgba(1, 1, 1, 0.13); c.move_to(x, FY + 14); c.line_to(x + 30, FY + 14); c.stroke()


def world(c, t):
    stopped = ease(seg(t, 6.45, 7.0))
    # distance travelled: floor ticks scroll while running
    run_s = min(t, 6.45) + (0.5 * (seg(t, 6.45, 7.0)) * 0.55 if t > 6.45 else 0)
    off = run_s * 330
    ticks(c, off)
    # floor line: blue under the boss, red under YOU
    lg = cairo.LinearGradient(0, 0, 1080, 0)
    lg.add_color_stop_rgba(0.0, *BLUE, 0.9); lg.add_color_stop_rgba(0.40, *BLUE, 0.9)
    lg.add_color_stop_rgba(0.5, *RED, 0.9); lg.add_color_stop_rgba(1.0, *RED, 0.9)
    c.set_source(lg); c.set_line_width(3); c.move_to(-200, FY); c.line_to(1300, FY); c.stroke()
    # cart + boss
    cart(c, *CART, off, BLUE, 1.0, 52, 4)
    bh, bsh, tip = boss(c, t, stopped)
    text(c, "YOUR BOSS", 372, FY - 52 - 250 + 2 * math.sin(t * 10.5) * (1 - stopped), 27, BLUE, 1, "bold")
    # YOU
    p, face = you_pose(t)
    hipx, hipy = p["hip"]
    glow(c, hipx + 10, hipy - 60, 150, RED, 0.18)
    J = draw_pose(c, p, face, 1.0, RED)
    hd = J["head"]
    text(c, "YOU", hd[0], hd[1] - 42, 30, RED, 1, "bold")
    # rope cart -> YOU's waist
    front = (CART[1] + 2, FY - 44)
    waist = (hipx - 6, hipy - 8)
    if t < SNAP:
        if t < 7.0:
            rope(c, front, waist, 10 + 4 * math.sin(t * 10.5))
        else:
            mid = (YX - 42, FY - 72)
            k = seg(t, 7.0, 7.25)
            rope(c, front, (lerp(waist[0], mid[0], 0) , waist[1]), lerp(14, 4, k))
    else:
        k = eout(seg(t, SNAP, SNAP + 0.5))
        fa = 1 - seg(t, 8.6, 9.2)
        end_a = (lerp(YX - 60, 520, k), lerp(FY - 100, FY - 2, k))
        rope(c, front, end_a, lerp(8, 30, k), fa)
        if t < 8.4:
            end_b = (lerp(YX - 40, waist[0] - 18, k), lerp(FY - 110, waist[1] + 58, k))
            rope(c, waist, end_b, 4, 1 - seg(t, 8.0, 8.4))
        if t < SNAP + 0.35:   # snap sparks
            s = seg(t, SNAP, SNAP + 0.35)
            for i in range(8):
                an = i * 0.785 + 0.3
                c.set_source_rgba(1, 0.9, 0.6, 1 - s); c.set_line_width(3)
                cx_, cy_ = YX - 46, FY - 110
                c.move_to(cx_ + math.cos(an) * 14 * (1 + s * 2), cy_ + math.sin(an) * 14 * (1 + s * 2))
                c.line_to(cx_ + math.cos(an) * 30 * (1 + s * 2), cy_ + math.sin(an) * 30 * (1 + s * 2)); c.stroke()
    # fishing line and the coin
    swing = 0.16 * math.sin(t * 3.2) * (1 - stopped) + 0.05 * math.sin(t * 2.1)
    L = lerp(118, 26, ease(seg(t, 7.9, 8.5)))
    hang = (tip[0] + math.sin(swing) * L, tip[1] + math.cos(swing) * L)
    c.set_source_rgba(0.85, 0.88, 1.0, 0.8); c.set_line_width(2)
    c.move_to(*tip); c.line_to(*hang); c.stroke()
    if t < 7.7:
        jolt = math.sin(math.pi * seg(t, SNAP, SNAP + 0.25)) * 12
        dollar_coin(c, hang[0], hang[1] + 18 - jolt, 19, 1, 0.4 * math.sin(t * 4))
    elif t < 8.35:
        # falls off the hook, bounces, rolls to x 720
        k = seg(t, 7.7, 8.05)
        y = lerp(hang[1] + 18, FY - 16, k * k)
        if t > 8.05:
            y = FY - 16 - math.sin(math.pi * seg(t, 8.05, 8.25)) * 22
        x = lerp(hang[0], 666, ease(seg(t, 7.7, 8.25)))
        dollar_coin(c, x, y, 17, 1, t * 9)
    elif t < 9.45:
        h = J["hands"][1]
        dollar_coin(c, h[0], h[1] - 14, 18 + 4 * math.sin(math.pi * seg(t, 8.45, 8.85)), 1, 0.3 * math.sin(t * 5))
    # SIDE INCOME cart builds itself, the first coin goes on it, more land
    if t > 8.6:
        b = seg(t, 8.6, 9.3)
        cart(c, 676, 776, 0, GOLD, 1.0, 40, 3, b)
        ka = eout(seg(t, 9.0, 9.4))
        text(c, "SIDE INCOME", 740, FY - 162, 19, GOLD, ka, "bold")
    if t >= 9.45:
        slots = [(698, FY - 58), (726, FY - 58), (754, FY - 58), (712, FY - 84), (740, FY - 84), (726, FY - 110)]
        dollar_coin(c, *slots[0], 13, 1, 0)
        for i, d in enumerate(DROPS):
            if t < d - 0.45:
                continue
            k = seg(t, d - 0.45, d)
            sx, sy = slots[i + 1]
            y = lerp(sy - 280, sy, k * k)
            if t > d:
                y = sy - math.sin(math.pi * seg(t, d, d + 0.18)) * 10
            dollar_coin(c, sx, y, 13, 1, 0 if t > d else t * 12)
    return stopped


def hud(c, t):
    dist = 12.4 * clamp(t / 6.6) if t < 7.0 else 12.4
    text(c, "BOSS DISTANCE", 300, 300, 28, (0.6, 0.66, 0.8), 1, "bold")
    text(c, f"{dist:4.1f} km", 300, 360, 50, BLUE, 1 - 0.45 * seg(t, 7.6, 8.0), "bold")
    own = 0 if t < 8.3 else (1 + sum(1 for d in DROPS if t >= d))
    lab = "YOU CAUGHT" if t < 8.3 else "YOU OWN"
    col = RED if t < 8.3 else GOLD
    last = max([d for d in DROPS + [8.3] if d <= t], default=-9)
    pop = 1 + 0.25 * (1 - eout(seg(t, last, last + 0.3))) if last > 0 else 1
    text(c, lab, 760, 300, 28, (0.75, 0.62, 0.6) if t < 8.3 else (0.85, 0.75, 0.5), 1, "bold")
    c.save(); c.translate(760, 360); c.scale(pop, pop)
    text(c, str(own), 0, 0, 50, col, 1, "bold")
    c.restore()


def draw(c, t):
    z, cx = cam(t)
    c.push_group()
    c.save(); c.translate(540, SF); c.scale(z, z); c.translate(-cx, -FY)
    world(c, t)
    c.restore()
    pat = c.pop_group()
    c.set_source(pat); c.paint()
    # reflection on the glossy floor
    c.save()
    c.rectangle(0, SF + 2, 1080, 420); c.clip()
    c.translate(0, 2 * SF); c.scale(1, -1)
    c.set_source(pat)
    m = cairo.LinearGradient(0, SF, 0, SF - 330)
    m.add_color_stop_rgba(0, 0, 0, 0, 0.30); m.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    c.mask(m)
    c.restore()
    # floor glow line in screen space
    c.set_source_rgba(1, 1, 1, 0.06); c.set_line_width(18); c.move_to(0, SF); c.line_to(1080, SF); c.stroke()
    hud(c, t)


EP = {"seconds": T, "draw": draw, "music": "m08_deep_house_min.mp3", "music_vol": 0.45, "mark": "",
      "sfx": [(0.0, "pedal", 0.08), (3.2, "pedal", 0.06), (SNAP, "crack", 0.22), (8.05, "coin", 0.12), (8.6, "whoosh", 0.08)]
      + [(d, "coin", 0.08) for d in DROPS]}
