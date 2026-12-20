"""Crowd story reel: the fake breakout (studio run 20 Dec 2026). Copied from crowdreel.py, new choreography.
Price = gold coin head hero. Sellers red, buyers green, the big seller wears the top hat. Every line is acted out:
0 hook (climax first: everyone on top, the net drops), 1 the ceiling (hero bonks, sellers shove), 2 poke above and late
buyers jump on, 3 the big seller drops in and sells to each of them, 4 nobody left to buy, he sinks back under,
5 their stops sell (jackets flip red, they fall), 6 the rule (close above, retest holds), 7 where it fails (news rocket,
no retest), 8 save + share.
EN and HI are different builds of the scene (owner rule 18 Dec: no shared videos): HI is mirrored, has a warm night
palette, a bronze ceiling and its own camera moves.
python3 crowd_fakeout.py <en|hi> out.mp4   |   python3 crowd_fakeout.py <lang> still out.jpg t1 t2 ..."""
import math, os, random, subprocess, sys, tempfile, zlib
import numpy as np
import cairocffi as cairo
import crowd as C
import newsreel

FPS = 30
HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "crowd_fakeout"
HANDLE = {"en": "@xauexplained", "hi": "@xauexplainedhindi"}
L = {
    "en": dict(hook="FAKE BREAKOUT", trapped="TRAPPED", res="RESISTANCE", ceiling="THE CEILING", sellers="SELLERS",
               price="PRICE", late="LATE BUYERS", big="BIG SELLER", sold="SOLD TO", nobuy="NO BUYERS LEFT",
               stops="STOP LOSSES SELL", fake="FAKE BREAKOUT", rule="THE RULE", r1="1  CLOSE ABOVE",
               r2="2  RETEST HOLDS", rulecard="CLOSE ABOVE + RETEST", fails="WHERE IT FAILS", news="BIG NEWS",
               noretest="NO RETEST", okay="MISSING IT IS OKAY", save="SAVE + SHARE",
               note="Illustration, not live data. Education only."),
    "hi": dict(hook="FAKE BREAKOUT", trapped="SAB PHAS GAYE", res="RESISTANCE", ceiling="CEILING", sellers="SELLERS",
               price="PRICE", late="LATE BUYERS", big="BADA SELLER", sold="SELL KIYA", nobuy="KOI BUYER NAHI",
               stops="STOP LOSS SELL", fake="FAKE BREAKOUT", rule="RULE", r1="1  UPAR CLOSE",
               r2="2  RETEST HOLD", rulecard="CLOSE + RETEST", fails="KAB FAIL HOTA HAI", news="BADI NEWS",
               noretest="RETEST NAHI", okay="MISS HUA? KOI BAAT NAHI", save="SAVE + SHARE",
               note="Sirf illustration, live data nahi. Sirf education."),
}
BEAM, GROUND = 800, 1260
BX0, BX1 = 120, 660
ON = BEAM - 11                     # feet standing on the ceiling
HX = 450
LEVEL = 103.0
KPX = (GROUND - BEAM) / 3.0        # px per price unit (100 = ground, 103 = ceiling)
P = (0.05, 0.07, 0.1)
BUY_X = [190, 265, 340]
DX7 = [170]   # news rocket drift (negative in the mirrored Hindi build so it flies away from the labels)
MIRROR = 790


def E(x):
    return C.ease(x)


def seg(f, a, b):
    return max(0.0, min(1.0, (f - a) / max(1e-6, b - a)))


def arc_y(y0, y1, q, h=160):
    return C.lerp(y0, y1, q) - h * 4 * q * (1 - q)


# ------------------------------------------------------------------ hero (price)
def hero(b, f, t):
    """x, feet y, pose, mood, rot"""
    if b == 0:
        trapped = f > 0.62
        return HX, ON, (C.blend("cheer", "stand", 0.5 + 0.5 * math.sin(t * 5)) if not trapped else C.POSES["panic"]), \
            ("worried" if trapped else "calm"), 0
    if b == 1:  # two jumps, bonks the ceiling, a seller shoves him down
        top = BEAM + 330
        for a0, a1, a2 in ((0.05, 0.22, 0.40), (0.48, 0.65, 0.83)):
            if a0 <= f < a1:
                q = E(seg(f, a0, a1)); return HX, C.lerp(GROUND, top, q), C.blend("crouch", "jump", q), "angry", 0
            if a1 <= f < a2:
                q = E(seg(f, a1, a2)); return HX, C.lerp(top, GROUND, q), C.blend("fall", "stand", q), "worried", (1 - q) * -25
        return HX, GROUND, C.blend("stand", "crouch", 0.3 + 0.3 * math.sin(t * 4)), "angry", 0
    if b == 2:  # crouch, launch, spin up and land on top of the ceiling
        if f < 0.12:
            return HX, GROUND, C.blend("stand", "crouch", seg(f, 0, 0.12)), "calm", 0
        if f < 0.42:
            q = E(seg(f, 0.12, 0.42)); return HX, arc_y(GROUND, ON, q, 150), C.blend("jump", "crouch", q), "calm", 360 * q
        return HX, ON, C.blend("crouch", "cheer", E(seg(f, 0.42, 0.55))), "calm", 0
    if b == 3:
        return HX, ON, C.blend("cheer", "stand", 0.5 + 0.5 * math.sin(t * 4)), "calm", 0
    if b == 4:  # looks around, then sinks through the cracked ceiling
        if f < 0.5:
            return HX + 8 * math.sin(t * 6), ON, C.blend("stand", "shrug", 0.5 + 0.5 * math.sin(t * 3)), "worried", 0
        q = E(seg(f, 0.5, 0.92)); return HX, C.lerp(ON, BEAM + 260, q), C.POSES["fall"], "worried", -20 * q
    if b == 5:
        q = E(seg(f, 0.0, 0.35)); return HX, C.lerp(BEAM + 260, GROUND, q), C.POSES["fall"] if q < 1 else C.POSES["sad"], "worried", 0
    if b == 6:  # the right way: jump up and close above, dip to retest, bounce
        if f < 0.08:
            return HX, GROUND, C.blend("stand", "crouch", seg(f, 0, 0.08)), "calm", 0
        if f < 0.32:
            q = E(seg(f, 0.08, 0.32)); return HX, arc_y(GROUND, ON, q, 240), C.blend("jump", "stand", q), "calm", 0
        if f < 0.48:
            return HX, ON, C.POSES["stand"], "calm", 0
        if f < 0.66:
            q = seg(f, 0.48, 0.66); d = math.sin(q * math.pi)
            return HX, ON, C.blend("stand", "crouch", d), "calm", 0
        return HX, ON, C.blend("stand", "cheer", E(seg(f, 0.66, 0.8))), "calm", 0
    if b == 7:  # news: rockets away, no retest
        if f < 0.18:
            return HX, ON, C.blend("stand", "crouch", seg(f, 0.05, 0.18)), "calm", 0
        q = E(seg(f, 0.18, 0.5)); bob = 22 * math.sin(t * 3.2) * seg(f, 0.45, 0.6)
        return HX + DX7[0] * q + 0.2 * DX7[0] * seg(f, 0.5, 1.0), C.lerp(ON, 560, q) + bob, C.blend("jump", "cheer", 0.5 + 0.5 * math.sin(t * 5)) if f > 0.5 else C.POSES["jump"], "calm", 15 * math.sin(t * 2) * seg(f, 0.5, 0.6)
    return HX, ON, C.blend("cheer", "stand", 0.5 + 0.5 * math.sin(t * 4)), "calm", 0


def camera(b, f, lang):
    """(zoom, world focus x, world focus y); the focus lands at screen (380, 900), left of the chart strip"""
    if lang == "en":
        if b == 0:
            return (C.lerp(1.4, 1.28, f), 340, 640)
        if b == 1:
            q = E(seg(f, 0, 0.1)); return (C.lerp(1.28, 1.0, q), C.lerp(340, 370, q), C.lerp(640, 900, q))
        if b == 3:
            q = E(seg(f, 0, 0.25)); return (C.lerp(1.0, 1.12, q), C.lerp(370, 400, q), C.lerp(900, 780, q))
        if b == 4:
            q = E(seg(f, 0.0, 0.3)) - E(seg(f, 0.85, 1.0)); return (C.lerp(1.0, 1.22, q), C.lerp(370, HX, q), C.lerp(900, 840, q))
        if b == 7:
            q = E(seg(f, 0.2, 0.6)); return (C.lerp(1.0, 0.92, q) - 0.06 * seg(f, 0.6, 1.0), 370, C.lerp(900, 810, q) + 40 * seg(f, 0.6, 1.0))
        return (1.0, 370, 900)
    # hindi: its own moves (push in on the hook, swing to the buyers, tilt up on the news)
    if b == 0:
        return (C.lerp(1.2, 1.36, E(f)), 385, 620)
    if b == 1:
        q = E(seg(f, 0, 0.1)); return (C.lerp(1.36, 1.04, q), C.lerp(385, 375, q), C.lerp(620, 920, q))
    if b == 2:
        q = E(seg(f, 0.5, 0.9)); return (C.lerp(1.04, 1.15, q), C.lerp(375, 320, q), C.lerp(920, 830, q))
    if b == 3:
        return (1.15, C.lerp(340, 420, E(seg(f, 0, 0.4))), 800)
    if b == 4:
        q = E(seg(f, 0.0, 0.4)); return (C.lerp(1.15, 1.04, q), C.lerp(400, 375, q), C.lerp(800, 920, q))
    if b == 7:
        q = E(seg(f, 0.15, 0.6)); return (C.lerp(1.04, 0.95, q) - 0.06 * seg(f, 0.6, 1.0), 375, C.lerp(920, 820, q) + 40 * seg(f, 0.6, 1.0))
    if b == 8:
        return (1.0, 375, 900)
    return (1.04, 375, 920)


def sparks(c, x, y, q, col=C.GOLD):
    if 0 < q < 1:
        c.set_source_rgba(*col, 1 - q); c.set_line_width(6)
        for a_ in range(0, 360, 30):
            r0, r1 = 20 + q * 50, 60 + q * 90
            c.move_to(x + math.cos(math.radians(a_)) * r0, y + math.sin(math.radians(a_)) * r0)
            c.line_to(x + math.cos(math.radians(a_)) * r1, y + math.sin(math.radians(a_)) * r1); c.stroke()


def slip(c, x, y, a=1.0):
    c.save(); c.translate(x, y); c.rotate(-0.25)
    C._rr(c, -22, -15, 44, 30, 4); c.set_source_rgba(1, 1, 1, a); c.fill()
    c.set_source_rgba(*C.RED, a); c.rectangle(-14, -6, 28, 4); c.fill(); c.rectangle(-14, 2, 18, 4); c.fill()
    c.restore()


def net(c, q, t):
    if q <= 0:
        return
    x0, x1 = 130, 540
    yb = C.lerp(ON - 900, ON + 4, E(q))
    yt = yb - 380
    c.set_source_rgba(*C.RED, 0.9); c.set_line_width(5)
    for x in range(x0, x1 + 1, 46):
        c.move_to(x, yt); c.line_to(x + 18 * math.sin(t * 3 + x), yb); c.stroke()
    for y in np.arange(yt, yb + 1, 46):
        c.move_to(x0, y); c.line_to(x1, y); c.stroke()
    c.set_line_width(8); c.move_to(x0, yt); c.line_to(x1, yt); c.stroke()


def bolt(c, x, y, q):
    if q <= 0:
        return
    c.save(); c.translate(x, y); s = C.eob(min(1, q)); c.scale(s, s)
    c.move_to(-10, -90); c.line_to(30, -90); c.line_to(8, -20); c.line_to(40, -20); c.line_to(-26, 90); c.line_to(-6, 10)
    c.line_to(-36, 10); c.close_path(); c.set_source_rgba(1.0, 0.86, 0.2, min(1, q)); c.fill(); c.restore()


def draw_stage(c, b, f, t, lang):
    hi = lang == "hi"
    C.background(c)
    if hi:   # warm night palette for the Hindi build
        c.set_source_rgba(0.35, 0.12, 0.30, 0.28); c.paint()
    # ground
    C.ledge(c, -400, 1500, GROUND, depth=900)
    beam_col = (0.80, 0.58, 0.36) if hi else C.STEEL
    retest_ok = b == 6 and f > 0.55
    crack = 0.0
    if b == 4:
        crack = seg(f, 0.4, 0.5)
    if b == 5:
        crack = 1.0
    hx, hy, hpose, hmood, hrot = hero(b, f, t)
    big_on = b in (3, 4, 5)
    sinking = b in (4, 5)

    def draw_beam():
        bend = 14 * math.sin(seg(f, 0.48, 0.66) * math.pi) if b == 6 else 0.0
        col = C.GREEN if (retest_ok or b == 8) else beam_col
        if b == 7:
            col = C.GREEN
        if crack > 0 and b == 5:
            mid = HX
            for side in (-1, 1):
                c.save(); c.translate(mid, BEAM); c.rotate(math.radians(side * 22))
                x0, x1 = (BX0 - mid, -6) if side < 0 else (6, BX1 - mid)
                C.beam(c, x0, x1, 0, col=col); c.restore()
        else:
            c.save(); c.translate(0, bend)
            C.beam(c, BX0, BX1, BEAM, col=col, crack=crack, glow=1.0 if col == C.GREEN else 0.0)
            c.restore()
        # posts holding the ceiling
        c.set_source_rgba(0.08, 0.09, 0.13, 1)
        for px in (BX0 + 10, BX1 - 26):
            c.rectangle(px, BEAM + 11, 16, GROUND - BEAM - 11); c.fill()

    if not sinking:
        draw_beam()
    if b == 1:
        sparks(c, HX, BEAM + 14, seg(f, 0.2, 0.36)); sparks(c, HX, BEAM + 14, seg(f, 0.63, 0.79))
    if b == 3:
        sparks(c, 600, ON, seg(f, 0.2, 0.42), C.RED)
    # small sellers: on the ceiling in b1 (shoving), walk off in b2
    if b in (1, 2):
        for j, x in enumerate([390, 520]):
            pose, mood = C.blend("ticket", "point", 0.5 + 0.5 * math.sin(t * 4 + j)), "angry"
            if b == 1:
                push = max(seg(f, 0.2, 0.26) - seg(f, 0.32, 0.38), seg(f, 0.63, 0.69) - seg(f, 0.75, 0.81))
                pose = C.blend(pose, "pushdn", push)
                x = C.lerp(x, HX - 50 + j * 100, push)
            else:
                q = E(seg(f, 0.15, 0.6)); x = C.lerp(x, 860 + j * 80, q)
                pose = C.walk_pose(t * 10 + j) if 0 < q < 1 else pose
                mood = "worried"
            C.draw_fig(c, C.Fig(x, ON, 1.25, C.RED, 1, mood=mood, ticket=True), pose)
    # the big seller
    if big_on or b == 0:
        if b == 3:
            q = E(seg(f, 0.0, 0.2)); y = C.lerp(-200, ON, q)
            pose = C.POSES["jump"] if q < 1 else C.blend("ticket", "point", seg(f, 0.4, 0.5))
        else:
            y = ON; pose = C.blend("cheer", "stand", 0.5 + 0.5 * math.sin(t * 3)) if b in (4, 5) else C.POSES["ticket"]
        alpha = 1.0 if b != 0 else 0.0 + 0.85 * seg(f, 0.6, 0.75)
        C.draw_fig(c, C.Fig(600, y, 1.85, C.RED, -1, mood="calm", ticket=True, hat=True, alpha=alpha), pose)
    # tickets fly from the big seller to each late buyer
    if b == 3:
        for j, bx in enumerate(BUY_X):
            q = seg(f, 0.42 + j * 0.14, 0.56 + j * 0.14)
            if 0 < q < 1:
                slip(c, C.lerp(560, bx + 20, E(q)), arc_y(ON - 300, ON - 190, E(q), 120))
    # late buyers
    if b == 0 or b >= 2:
        for j, bx in enumerate(BUY_X):
            jac, mood, pose, x, y, rot, tick = C.GREEN, "calm", C.blend("cheer", "stand", 0.5 + 0.5 * math.sin(t * 5 + j)), bx, ON, 0, False
            if b == 0 and f > 0.62:
                pose, mood = C.POSES["panic"], "worried"
            if b == 2:
                qr = E(seg(f, 0.35 + j * 0.04, 0.62 + j * 0.04))
                qj = E(seg(f, 0.64 + j * 0.04, 0.82 + j * 0.04))
                if qr < 1:
                    x = C.lerp(-140 - j * 110, bx, qr); y = GROUND; pose = C.run_pose(t * 13 + j)
                elif qj < 1:
                    y = arc_y(GROUND, ON, qj, 200); pose = C.blend("crouch", "jump", qj)
            if b == 3:
                tick = f > 0.56 + j * 0.14
                pose = C.POSES["ticket"] if tick else C.blend("cheer", "stand", 0.5 + 0.5 * math.sin(t * 5 + j))
                jac = C.GREEN
            if b == 4:
                tick = True
                pose = C.blend("stand", "shrug", 0.5 + 0.5 * math.sin(t * 3 + j)); mood = "worried"
                x = bx + 10 * math.sin(t * 2 + j)
            if b == 5:
                qf = seg(f, 0.0, 0.3)
                jac = tuple(C.lerp(C.GREEN[k], C.RED[k], min(1, qf * 1.5)) for k in range(3))
                qd = E(seg(f, 0.25 + j * 0.06, 0.55 + j * 0.06))
                y = C.lerp(ON, GROUND, qd); pose = C.POSES["fall"] if qd < 1 else C.POSES["sad"]; rot = -35 * qd * (1 if j % 2 else -1) if qd < 1 else 0
                mood = "worried"; tick = qd < 1
            if b in (6, 8):
                x, y = 120 + j * 75, GROUND
                pose = C.blend("stand", "cheer", 0.5 + 0.5 * math.sin(t * 4 + j)) if b == 8 or f > 0.6 else C.POSES["point"]
            if b == 7:
                x, y = 120 + j * 75, GROUND
                pose = C.blend("stand", "shrug", seg(f, 0.4, 0.55) * (0.6 + 0.4 * math.sin(t * 4 + j))); x += 12 * math.sin(t * 2.5 + j) * seg(f, 0.5, 0.6); mood = "worried" if f > 0.4 else "calm"
            C.draw_fig(c, C.Fig(x, y, 1.25, jac, 1, mood=mood, rot=rot, ticket=tick), pose)
    # hero
    C.draw_fig(c, C.Fig(hx, hy, 1.4, face=-1, hero=True, mood=hmood, rot=hrot), hpose, glow=0.5)
    if sinking:
        draw_beam()
    if b == 0:
        net(c, seg(f, 0.58, 0.72), t)
    if b == 7:
        bolt(c, HX + (1.6 if DX7[0] > 0 else 1.1) * DX7[0], ON - 250, seg(f, 0.1, 0.22) * (1 - seg(f, 0.32, 0.45)))


# ------------------------------------------------------------------ chart strip (screen space)
def _rng_candles(spec, seed):
    rnd = random.Random(seed); out = []
    for o, h, l, cl in spec:
        out.append((o, h + rnd.uniform(0, 0.05), l - rnd.uniform(0, 0.05), cl))
    return out


BASE = _rng_candles([(100.2, 100.9, 100.0, 100.8), (100.8, 101.9, 100.6, 101.7), (101.7, 102.95, 101.5, 102.4),
                     (102.4, 102.5, 101.6, 101.8), (101.8, 102.4, 101.5, 102.3), (102.3, 102.97, 102.1, 102.5)], 7)


def strip_candles(b, f):
    """list of (o, h, l, c) for this moment"""
    poke = lambda cl, hh: (102.5, hh, 102.4, cl)
    if b == 0:
        q = E(seg(f, 0.0, 0.35)); cl = C.lerp(102.5, 103.6, q)
        if f > 0.62:
            cl = C.lerp(103.6, 102.8, E(seg(f, 0.62, 0.8)))
        return BASE + [poke(cl, max(cl, 102.5 + 1.3 * q))]
    if b == 1:
        n = 3 + int(3 * seg(f, 0.0, 0.9) + 0.999)
        return BASE[:max(3, min(6, n))]
    if b == 2:
        q = E(seg(f, 0.15, 0.45)); cl = C.lerp(102.5, 103.6, q)
        return BASE + [poke(cl, max(cl, 102.5 + 1.3 * q))]
    if b == 3:
        return BASE + [poke(103.6 + 0.05 * math.sin(f * 12), 103.8)]
    if b == 4:
        cl = C.lerp(103.6, 102.8, E(seg(f, 0.45, 0.75)))
        out = BASE + [poke(cl, 103.8)]
        if f > 0.75:
            out.append((102.8, 102.85, 102.8 - 0.6 * E(seg(f, 0.75, 1)), 102.8 - 0.55 * E(seg(f, 0.75, 1))))
        return out
    if b == 5:
        out = BASE + [poke(102.8, 103.8), (102.8, 102.85, 102.15, 102.25)]
        q = E(seg(f, 0.0, 0.6))
        out.append((102.25, 102.3, 102.25 - 1.3 * q, 102.25 - 1.2 * q))
        return out
    if b in (6, 8):
        out = list(BASE)
        q1 = E(seg(f, 0.08, 0.32)) if b == 6 else 1
        out.append((102.5, 102.5 + 1.35 * q1, 102.4, 102.5 + 1.2 * q1))
        if b == 8 or f > 0.45:
            q2 = E(seg(f, 0.45, 0.66)) if b == 6 else 1
            out.append((103.7, 103.85, 103.7 - 0.62 * q2, 103.7 - 0.1 * q2))
        if b == 8 or f > 0.68:
            q3 = E(seg(f, 0.68, 0.95)) if b == 6 else 1
            out.append((103.6, 103.6 + 0.8 * q3, 103.5, 103.6 + 0.7 * q3))
        return out
    if b == 7:
        out = BASE + [(102.5, 103.85, 102.4, 103.7)]
        for k in range(3):
            q = E(seg(f, 0.2 + k * 0.12, 0.32 + k * 0.12))
            if q > 0:
                o = 103.7 + k * 0.9
                out.append((o, o + 0.95 * q, o - 0.05, o + 0.9 * q))
        return out
    return BASE


def draw_strip(cx, b, f, z, fy, lang):
    cds = strip_candles(b, f)
    cx.save(); cx.rectangle(0, 0, C.W, 1395); cx.clip()
    wy = lambda p: BEAM - (p - LEVEL) * KPX
    sy = lambda p: 900 + (wy(p) - fy) * z
    st = C.Strip(cds, x0=780, x1=925, y0=0, y1=0, lo=99.0, hi=108.0)
    st.win = 10
    st.y = sy
    st.draw(cx, len(cds) - 1 + 0.999)
    sup = (b == 6 and f > 0.55) or b in (7, 8)
    lc = C.GREEN if sup else C.RED
    cx.set_source_rgba(*lc, 0.95); cx.set_line_width(4)
    cx.move_to(768, sy(LEVEL)); cx.line_to(935, sy(LEVEL)); cx.stroke()
    cx.restore()
    return sy


def voice_durs(lang):
    fs, ds = [], []
    i = 0
    while True:
        p = os.path.join(HERE, "media", "gold_voice", f"{NAME}_{lang}_{i}.mp3")
        if not os.path.exists(p):
            break
        out = subprocess.run([newsreel.ffmpeg(), "-i", p], capture_output=True, text=True).stderr
        hms = out.split("Duration: ")[1].split(",")[0].split(":")
        fs.append(p); ds.append(float(hms[0]) * 3600 + float(hms[1]) * 60 + float(hms[2])); i += 1
    return fs, ds


def render(lang, out, still=None):
    fs, ds = voice_durs(lang)
    assert len(ds) == 9, ds
    gap = 0.33
    starts, tt = [], 0.25
    for d in ds:
        starts.append(tt); tt += d + gap
    total = tt + 0.6
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, C.W, C.H)
    cx = cairo.Context(surf)
    L_ = L[lang]
    mirror = lang == "hi"
    DX7[0] = -220 if mirror else 150

    def to_screen(wx, wy_, z, fx, fy):
        if mirror:
            wx = MIRROR - wx
        return 380 + (wx - fx) * z, 900 + (wy_ - fy) * z

    def draw_at(T):
        b = max(0, sum(1 for s in starts if s <= T) - 1)
        D = ds[b] + gap
        f = max(0.0, min(1.0, (T - starts[b]) / D))
        z, fx, fy = camera(b, f, lang)
        cx.save(); cx.translate(380, 900); cx.scale(z, z); cx.translate(-fx, -fy)
        if mirror:
            cx.translate(MIRROR, 0); cx.scale(-1, 1)
        draw_stage(cx, b, f, T, lang)
        cx.restore()
        if b == 7:  # grey "what if" world (labels stay in colour)
            surf.flush()
            arr = np.ndarray((C.H, C.W, 4), np.uint8, buffer=surf.get_data())
            g = arr[..., :3].mean(axis=2)
            for ch in range(3):
                arr[..., ch] = (arr[..., ch] * 0.35 + g * 0.65).astype(np.uint8)
            surf.mark_dirty()
        sy = draw_strip(cx, b, f, z, fy, lang)
        a = min(1.0, f * D / 0.3)
        lab = lambda s, y, col, size=44, al=a, bg=P: C.label(cx, s, 60, y, col, size, al, bg=bg)
        if b == 0:
            lab(L_["hook"], 290, C.GOLD, 60, 1.0)
            if f > 0.6:
                lab(L_["trapped"], 380, C.RED, 46, min(1, (f - 0.6) * 6))
        if b == 1:
            lab(L_["ceiling"] if f < 0.55 else L_["res"], 300, C.RED, 46, 1.0)
            lab(L_["price"] + " = COIN", 380, C.GOLD, 36, 1.0) if lang == "en" else lab(L_["price"] + " = COIN", 380, C.GOLD, 36, 1.0)
        if b == 2:
            if f >= 0.4:
                lab(L_["late"], 300, C.GREEN, 46, min(1, (f - 0.4) * 6))
        if b == 3:
            lab(L_["big"], 300, C.RED, 46)
            n = sum(1 for j in range(3) if f > 0.56 + j * 0.14)
            if n:
                lab(f"{L_['sold']}  {n} / 3", 380, C.WHITE, 38, 1.0)
        if b == 4:
            lab(L_["nobuy"], 300, C.WHITE, 46)
        if b == 5:
            lab(L_["stops"], 300, C.RED, 44)
            if f > 0.55:
                lab(L_["fake"], 400, C.RED, 62, min(1, (f - 0.55) * 6))
        if b == 6:
            lab(L_["rule"], 290, C.GOLD, 40)
            if f > 0.22:
                lab(L_["r1"], 370, C.GREEN, 42, min(1, (f - 0.22) * 6))
            if f > 0.5:
                lab(L_["r2"], 450, C.GREEN, 42, min(1, (f - 0.5) * 6))
        if b == 7:
            lab(L_["fails"], 290, C.WHITE, 44)
            if f > 0.12:
                lab(L_["news"], 370, (1.0, 0.86, 0.2), 40, min(1, (f - 0.12) * 6))
            if f > 0.45:
                lab(L_["noretest"], 450, C.RED, 40, min(1, (f - 0.45) * 6))
            if f > 0.7:
                lab(L_["okay"], 530, C.GREEN, 36, min(1, (f - 0.7) * 6))
        if b == 8:
            k = C.eob(min(1.0, f * D / 0.45))
            cx.save(); cx.translate(380, 280); cx.scale(k, k)
            C._rr(cx, -300, -80, 600, 150, 26); cx.set_source_rgba(0.02, 0.02, 0.05, 0.95); cx.fill_preserve()
            cx.set_source_rgba(*C.GOLD, 0.9); cx.set_line_width(4); cx.stroke()
            cx.restore()
            if k > 0.05:
                cx.save(); cx.translate(380, 280); cx.scale(k, k)
                C.label(cx, L_["save"], 0, 28, C.GOLD, 76, 1.0, anchor="c", font="Anton", bold=False)
                cx.restore()
            C.label(cx, L_["rulecard"], 380, 400, C.GREEN, 38, min(1, (f * D - 0.5) / 0.3), anchor="c", bg=P)
        C.label(cx, L_["note"], 380, 1345, (0.7, 0.72, 0.78), 22, 1.0, anchor="c", font="DejaVu Sans", bold=False)
        C.label(cx, HANDLE[lang], 380, 1382, (0.85, 0.86, 0.9), 24, 1.0, anchor="c", font="DejaVu Sans")
        surf.flush()
        return np.ndarray((C.H, C.W, 4), np.uint8, buffer=surf.get_data())

    if still is not None:
        return [(draw_at(T).copy()) for T in still], starts, ds
    tmp = tempfile.mkdtemp()
    vid = f"{tmp}/v.mp4"
    FF = newsreel.ffmpeg()
    pr = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{C.W}x{C.H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                           "-pix_fmt", "yuv420p", vid], stdin=subprocess.PIPE)
    for fi in range(int(total * FPS)):
        pr.stdin.write(draw_at(fi / FPS).tobytes())
    pr.stdin.close(); pr.wait()
    import soundfile as sf
    sr = 44100
    mix = np.zeros(int(total * sr) + sr)
    for s0, fpath in zip(starts, fs):
        w = f"{tmp}/a.wav"
        subprocess.run([FF, "-y", "-loglevel", "error", "-i", fpath, "-ar", str(sr), "-ac", "1", w])
        a, _ = sf.read(w, dtype="float32")
        i0 = int(s0 * sr); mix[i0:i0 + len(a)] += a[: len(mix) - i0]
    vp = f"{tmp}/voice.wav"; sf.write(vp, mix[: int(total * sr)] / max(1e-6, np.abs(mix).max()) * 0.95, sr)
    mdir = os.path.join(HERE, "media", "music")
    lib = sorted(x for x in os.listdir(mdir) if x.endswith(".mp3"))
    trk = os.path.join(mdir, lib[zlib.crc32((NAME + lang).encode()) % len(lib)])
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", vid, "-i", vp, "-stream_loop", "-1", "-i", trk, "-filter_complex",
                    f"[1:a]aresample=44100,asplit=2[v][sc];[2:a]aresample=44100,volume=0.16,afade=t=out:st={total - 1:.2f}:d=1[m0];"
                    f"[m0][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[m];"
                    f"[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}",
                    "-movflags", "+faststart", out], check=True)
    print("REEL", out, round(total, 1), "s, music", os.path.basename(trk))
    import teaser
    print(teaser.make_teaser(out, lang))


if __name__ == "__main__":
    lang = sys.argv[1]
    if sys.argv[2] == "still":
        import cv2
        Ts = [float(v) for v in sys.argv[4:]]
        ims, starts, ds = render(lang, None, still=Ts)
        cv2.imwrite(sys.argv[3], np.vstack([np.hstack([cv2.resize(i[..., :3], (360, 640)) for i in ims[r:r + 6]])
                                            for r in range(0, len(ims), 6)]))
        print([round(s, 2) for s in starts], [round(d, 2) for d in ds])
    else:
        render(lang, sys.argv[2])
