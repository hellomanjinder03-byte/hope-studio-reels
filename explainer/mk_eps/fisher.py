"""STORY: THE FISHERMAN AND THE BUSINESSMAN (STORIES row, mrstickman_1 Dfz4RVFqjMM). An old folk parable told in our own words with our own
characters, no real names, no quotes from real people. Our money twist (runbook): the fisherman has no savings, so one storm or one sick
month leaves him with nothing; the businessman's path also buys safety. Lesson: know your ENOUGH number and save enough to protect it.
No made up figures: "millions" stays a word, nothing is presented as fact."""
import math, random
from mk import *

LINES = ["A rich man tells a poor fisherman how to get rich. The fisherman wins with one question.",
         "Why stop after one catch? Catch more fish and sell them. And then what?",
         "Buy a boat. Then five boats. Then a whole fleet and a company. And then what?",
         "Sell the company for millions, retire, and fish on a quiet beach all day.",
         "The fisherman smiles. That's what I'm doing right now.",
         "But here's the part nobody tells you. One storm, one sick month, and he has nothing saved.",
         "The rich man's path doesn't just buy a beach. It buys safety.",
         "So know your enough number, and save enough to protect it. What's yours? Comment it below."]

FISHER = {"top": hexc("#6E5A3C"), "hoodie": False, "shirt": PAPER, "hair": "short", "hair_col": hexc("#6A6A6A")}
RICH = {"top": hexc("#22242E"), "hoodie": False, "lapels": True, "shirt": hexc("#3A3F4E"), "hair": "slick", "hair_col": hexc("#1A1416")}
SAND = 1250
STARS = [(random.Random(i).uniform(0, W), random.Random(i + 50).uniform(0, 700), random.Random(i + 9).uniform(0, 6)) for i in range(60)]


def cam(c, lt, d, z0=1.0, z1=1.07, cx=540, cy=900):
    k = ease(lt / max(d, 0.1)); z = lerp(z0, z1, k); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)


def beach(c, g, storm=0.0, dim=1.0):
    sky_top = lerp3(hexc("#0B1226"), hexc("#07080D"), storm); sky_bot = lerp3(lerp3(NAVY, BRONZE, 0.55), hexc("#1A1C28"), storm)
    vgrad(c, 0, 0, W, 840, sky_top, sky_bot)
    for x, y, p in STARS:
        c.set_source_rgba(*PAPER, (0.25 + 0.25 * math.sin(g * 2 + p)) * (1 - storm) * dim); c.arc(x, y, 1.8, 0, 6.2832); c.fill()
    glow(c, 760, 830, 420, GOLD, 0.35 * (1 - storm) * dim)
    c.save(); c.rectangle(0, 0, W, 830); c.clip()
    c.arc(760, 840, 90, 0, 6.2832); c.set_source_rgba(*lerp3(GOLD, PAPER, 0.3), (1 - storm) * dim); c.fill(); c.restore()
    city(c, -40, 720, 520, 110, g, 0.35 * dim * (1 - storm))
    vgrad(c, 0, 830, W, 260, lerp3(NAVY, BASE, 0.2 + 0.4 * storm), NIGHT)
    for k in range(14):   # moving wave lines
        y = 845 + k * 17 + (4 + 18 * storm) * math.sin(g * (1.2 + storm * 2) + k)
        c.set_source_rgba(*PAPER, (0.05 + 0.04 * (k % 3)) * dim); c.set_line_width(2)
        off = (g * 30 * (1 if k % 2 else -1)) % 160
        for x in range(-160, W + 160, 160): c.move_to(x + off, y); c.line_to(x + off + 90, y); c.stroke()
    if storm < 1:
        for k in range(9):   # sun reflection
            c.set_source_rgba(*GOLD, 0.35 * (1 - storm) * dim * (0.6 + 0.4 * math.sin(g * 3 + k)))
            ww = 160 - k * 12; c.rectangle(760 - ww / 2 + 10 * math.sin(g + k), 850 + k * 22, ww, 6); c.fill()
    vgrad(c, 0, 1080, W, H - 1080, lerp3(hexc("#5A4A36"), BASE, 0.35 + 0.3 * storm), BASE)
    c.set_source_rgba(*PAPER, 0.18 * dim); c.set_line_width(3)
    c.move_to(0, 1085 + 6 * math.sin(g)); c.curve_to(300, 1075, 700, 1095 + 6 * math.sin(g * 1.3), W, 1080); c.stroke()


def hat(c, x, y, s, a=1.0):
    hx, hy = x, y - 492 * s
    c.save(); c.translate(hx, hy - 38 * s); c.scale(s, s)
    c.save(); c.scale(1, 0.22); c.arc(0, 0, 86, 0, 6.2832); c.set_source_rgba(*hexc("#B89A5E"), a); c.fill(); c.restore()
    rrect(c, -44, -46, 88, 46, 18); c.set_source_rgba(*hexc("#C9AB6C"), a); c.fill()
    c.set_source_rgba(*WINE, a); c.rectangle(-44, -14, 88, 9); c.fill()
    c.restore()


def fisher(c, x, y, s, g, P=None, a=1.0, rod=True, bobx=None):
    P = dict(FISHER, **(P or {}))
    ar, fr = P.setdefault("arm_r", -0.9), P.setdefault("fore_r", -0.6)
    person(c, x, y, s, P, a)
    hat(c, x, y, s, a)
    if rod:
        x1, y1 = 58 + math.sin(ar) * 92, -390 + math.cos(ar) * 92
        hx, hy = x + (x1 + math.sin(ar + fr) * 86) * s, y + (y1 + math.cos(ar + fr) * 86) * s
        tx, ty = hx + 330 * s, hy - 380 * s + 8 * math.sin(g * 1.7)
        c.set_source_rgba(*hexc("#4A3828"), a); c.set_line_width(7 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(hx, hy); c.line_to(tx, ty); c.stroke()
        bx = bobx if bobx is not None else tx + 140 * s; by = 930 + 6 * math.sin(g * 2.4)
        c.set_source_rgba(*PAPER, 0.5 * a); c.set_line_width(1.6); c.move_to(tx, ty); c.curve_to(tx + 40, ty + 80, bx, by - 200, bx, by); c.stroke()
        c.arc(bx, by, 8, 0, 6.2832); c.set_source_rgba(*RED, a); c.fill()


def rich(c, x, y, s, g, P=None, a=1.0):
    person(c, x, y, s, dict(RICH, **(P or {})), a)


def car(c, x, y, s=1.0, a=1.0, g=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.scale(1, 0.15); glow(c, 0, 0, 300, (0, 0, 0), 0.6 * a); c.restore()
    c.move_to(-260, -30); c.curve_to(-262, -90, -230, -100, -170, -104); c.line_to(-110, -170); c.curve_to(-60, -186, 70, -186, 120, -168)
    c.line_to(190, -108); c.curve_to(250, -100, 268, -80, 266, -30); c.close_path(); c.set_source_rgba(*hexc("#15161C"), a); c.fill()
    c.move_to(-96, -110); c.line_to(-60, -160); c.line_to(20, -162); c.line_to(20, -110); c.close_path(); c.set_source_rgba(*hexc("#3A4256"), a); c.fill()
    c.move_to(34, -110); c.line_to(34, -162); c.line_to(104, -158); c.line_to(150, -110); c.close_path(); c.fill()
    c.set_source_rgba(*PAPER, 0.25 * a); c.set_line_width(2); c.move_to(-250, -70); c.line_to(250, -70); c.stroke()
    glow(c, 258, -64, 90, hexc("#FFF2CC"), 0.6 * a); glow(c, -258, -64, 50, RED, 0.6 * a)
    for wx in (-160, 160):
        c.arc(wx, -28, 42, 0, 6.2832); c.set_source_rgba(*hexc("#0A0A0E"), a); c.fill(); c.arc(wx, -28, 18, 0, 6.2832); c.set_source_rgba(*SAGE, a); c.fill()
    c.restore()


def boat(c, x, y, s, g, a=1.0, seed=0, col=PAPER):
    c.save(); c.translate(x, y + 5 * math.sin(g * 2 + seed)); c.rotate(0.04 * math.sin(g * 1.6 + seed)); c.scale(s, s)
    c.move_to(-120, -20); c.line_to(120, -20); c.line_to(90, 30); c.line_to(-100, 30); c.close_path(); c.set_source_rgba(*col, a); c.fill()
    c.set_source_rgba(*WINE, a); c.rectangle(-104, 14, 200, 10); c.fill()
    rrect(c, -40, -70, 80, 52, 6); c.set_source_rgba(*lerp3(col, SAGE, 0.3), a); c.fill()
    c.set_source_rgba(*GOLD, 0.9 * a); c.rectangle(-28, -58, 18, 16); c.rectangle(6, -58, 18, 16); c.fill()
    c.set_source_rgba(*BRONZE, a); c.set_line_width(5); c.move_to(60, -20); c.line_to(60, -130); c.stroke()
    c.restore()


def fish(c, x, y, s, rot=0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(-40, 0); c.curve_to(-20, -24, 20, -24, 36, 0); c.curve_to(20, 24, -20, 24, -40, 0); c.close_path(); c.set_source_rgba(*hexc("#9FB6C8"), a); c.fill()
    c.move_to(30, 0); c.line_to(56, -18); c.line_to(56, 18); c.close_path(); c.fill()
    c.arc(-24, -4, 4, 0, 6.2832); c.set_source_rgba(*BASE, a); c.fill()
    c.restore()


def stamp(c, s, lt, t0, x, y, col=GOLD, size=80, rot=-0.08):
    if lt < t0: return
    k = back(seg(lt, t0, t0 + 0.35)); a = clamp(seg(lt, t0, t0 + 0.2))
    c.save(); c.translate(x, y); c.rotate(rot); sc = max(0.02, lerp(1.8, 1.0, k)); c.scale(sc, sc)
    font(c, HEAD, size); tw = c.text_extents(s)[4]
    rrect(c, -tw / 2 - 30, -size * 0.95, tw + 60, size * 1.35, 16); c.set_source_rgba(*NIGHT, 0.9 * a); c.fill_preserve()
    c.set_source_rgba(*col, a); c.set_line_width(6); c.stroke()
    text(c, s, 0, size * 0.25, size, col, a)
    c.restore()


def bigpill(c, s, lt, t0, y=1110, w=600):
    if lt < t0: return
    k = back(seg(lt, t0, t0 + 0.5)); a = clamp(seg(lt, t0, t0 + 0.3))
    c.save(); c.translate(540, y); c.scale(max(k, 0.02), max(k, 0.02))
    glow(c, 0, 0, 360, GOLD, 0.15 * a)
    rrect(c, -w / 2, -64, w, 128, 64); c.set_source_rgba(*GOLD, a); c.fill()
    text(c, s, 0, 22, 60, BASE, a)
    c.restore()


def sand(c, lt, t0, x, y, n=40):
    if lt < t0 or lt > t0 + 1.2: return
    r = random.Random(2); u = lt - t0
    for i in range(n):
        vx = r.uniform(-500, 200); vy = r.uniform(-700, -250)
        xx, yy = x + vx * u, y + vy * u + 1400 * u * u
        if yy > y + 20: continue
        c.arc(xx, yy, r.uniform(2, 5), 0, 6.2832); c.set_source_rgba(*hexc("#C9AB6C"), 0.8 * clamp((1.2 - u) / 0.4)); c.fill()


def blink(g, p=2.6, o=0): return 1.0 if (g + o) % p < 0.1 else 0


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    tb = 0.55; tq = 0.78 * d
    z = punch(lt, (tb, 1.3, tq), 0.06); sx, sy = shake(lt, tb, tb + 0.35, 12)
    c.save(); apply_punch(c, z, 540, 1000, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.07, 540, 1050)
    beach(c, g)
    cx = lerp(-420, 250, eout(seg(lt, 0.0, tb)))
    car(c, cx, SAND - 10, 0.9, 1.0, g)
    sand(c, lt, tb, cx + 220, SAND - 20)
    if lt > 0.9:
        k = eout(seg(lt, 0.9, 1.5))
        rich(c, lerp(250, 380, k), SAND + 20, 0.95, g, {"arm_r": lerp(-0.1, 1.9, seg(lt, 1.6, 2.0)), "fore_r": 0.2, "look": 0.6, "blink": blink(g), "smile": 0.5}, k)
    fisher(c, 780, SAND + 20, 0.95, g, {"look": -0.4 if lt > 1.5 else 0.3, "blink": blink(g, 3.1, 1), "smile": 0.4 + 0.5 * seg(lt, tq, tq + 0.3)})
    c.restore(); c.restore()
    headline(c, "HOW TO GET RICH?", "ONE QUESTION WON", GOLD, lt, y=280)
    if lt > tq:
        k = back(seg(lt, tq, tq + 0.35)); a = clamp(seg(lt, tq, tq + 0.2))
        c.save(); c.translate(780, 560 + 8 * math.sin(lt * 6)); c.scale(max(0.02, k), max(0.02, k))
        glow(c, 0, -40, 170, GOLD, 0.3 * a); text(c, "?", 0, 40, 220, GOLD, a); c.restore()
    flash(c, lt, tb, PAPER, 0.18)


def s1(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 1000)
    beach(c, g)
    rich(c, 300, SAND + 20, 0.95, g, {"arm_r": 2.0 + 0.15 * math.sin(g * 4), "fore_r": 0.3, "arm_l": -0.3, "look": 0.6, "blink": blink(g), "smile": 0.7})
    fisher(c, 780, SAND + 20, 0.95, g, {"look": -0.5, "blink": blink(g, 3.1, 1), "smile": 0.3})
    # fish pile grows into a crate, coins pop out
    n = 1 + int(23 * ease(seg(lt, 0.35 * d, 0.7 * d)))
    r = random.Random(5)
    for i in range(n):
        fx = 560 + (i % 6) * 34 - 85 + r.uniform(-6, 6); fy = SAND - 30 - (i // 6) * 22
        fish(c, fx, fy, 0.7, r.uniform(-0.3, 0.3) + 0.05 * math.sin(g * 6 + i))
    c.restore()
    tag(c, "STEP 1: SELL MORE FISH", 540, 300, PAPER, eout(seg(lt, 0.25 * d, 0.25 * d + 0.3)))
    if n > 4: text(c, f"{n} FISH", 560, 700, 70, GOLD, 1)
    burst(c, lt, 0.6 * d, 560, 1180, 10, 3, "coin", 500, 1.4, 700)
    if lt > 0.78 * d: stamp(c, "AND THEN WHAT?", lt, 0.78 * d, 600, 520, GOLD, 70)


def tower(c, x, base, h, g, a=1.0):
    if h < 5: return
    w = 220
    vgrad(c, x - w / 2, base - h, w, h, lerp3(NAVY, NIGHT, 0.3), BASE, a, a)
    c.set_source_rgba(*GOLD, 0.5 * a); c.set_line_width(2); c.rectangle(x - w / 2, base - h, w, h); c.stroke()
    for r_ in range(int((h - 60) // 34)):
        for q in range(5):
            on = math.sin(r_ * 3.1 + q * 1.7 + g * 0.8) > -0.3
            c.set_source_rgba(*(GOLD if on else NAVY), 0.7 * a); c.rectangle(x - w / 2 + 18 + q * 40, base - 40 - r_ * 34 - 16, 26, 16); c.fill()
    if h > 120: text(c, "FISH CO.", x, base - h + 44, 34, PAPER, a, BODY, True, track=2)


def s2(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 900)
    beach(c, g)
    stages = [0.05 * d, 0.22 * d, 0.40 * d, 0.58 * d]
    n = 0
    if lt > stages[0]: n = 1
    if lt > stages[1]: n = 1 + int(4 * ease(seg(lt, stages[1], stages[1] + 0.5)))
    if lt > stages[2]: n = 5 + int(15 * ease(seg(lt, stages[2], stages[2] + 0.8)))
    r = random.Random(8)
    for i in range(n):
        row = i // 7; x = 80 + (i % 7) * 150 + (row % 2) * 70 + r.uniform(-10, 10); y = 880 + row * 70
        sc = 0.35 + row * 0.12
        if i == 0 and n == 1: x, y, sc = 540, 960, 0.8
        k = back(seg(lt, stages[min(3, 0 if i == 0 else (1 if i < 5 else 2))], stages[min(3, 0 if i == 0 else (1 if i < 5 else 2))] + 0.4))
        boat(c, x, y, sc * max(0.02, min(1.2, k)), g, 1.0, i)
    th = 560 * ease(seg(lt, stages[3], stages[3] + 1.2))
    tower(c, 820, SAND - 40, th, g)
    c.restore()
    labels = ["STEP 2: A BOAT", "STEP 3: FIVE BOATS", "STEP 4: A FLEET", "STEP 5: A COMPANY"]
    cur = max([i for i, s in enumerate(stages) if lt >= s] or [0])
    tag(c, labels[cur], 540, 300, PAPER, 1)
    text(c, f"{n} BOAT" + ("S" if n != 1 else ""), 540, 470, 90, GOLD, eout(seg(lt, stages[0], stages[0] + 0.3)))
    if lt > 0.84 * d: stamp(c, "AND THEN WHAT?", lt, 0.84 * d, 400, 640, GOLD, 70)


def chair(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*BRONZE, a); c.set_line_width(8)
    c.move_to(-80, 0); c.line_to(40, -90); c.stroke(); c.move_to(80, 0); c.line_to(-30, -70); c.stroke()
    c.move_to(-60, -60); c.line_to(60, -60); c.line_to(90, -160); c.line_to(-30, -160); c.close_path(); c.set_source_rgba(*RED, a); c.fill()
    c.set_source_rgba(*PAPER, a); c.rectangle(-50, -110, 120, 12); c.fill()
    c.restore()


def s3(c, lt, d, g):
    ts = 0.08 * d; tp = 0.42 * d
    z = punch(lt, (ts + 0.1,), 0.06); sx, sy = shake(lt, ts + 0.1, ts + 0.4, 10)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    pull = ease(seg(lt, tp, tp + 1.0))
    c.save(); cam(c, lt, d, 1.08, 1.0, 540, 900)
    beach(c, g)
    tower(c, 820, SAND - 40, 560, g, 1 - pull)
    if lt < tp + 0.6: stamp(c, "SOLD", lt, ts, 820, 900, RED, 110)
    burst(c, lt, ts + 0.15, 820, 900, 18, 2, "bill", 800, 1.6, 900)
    if pull > 0:
        chair(c, 600, SAND + 10, 1.4, pull)
        fisher(c, 820, SAND + 20, 0.9, g, {"look": -0.3, "blink": blink(g), "smile": 0.9}, pull)
    c.restore(); c.restore()
    tag(c, "SOLD FOR MILLIONS" if lt < tp else "RETIRE: A QUIET BEACH", 540, 300, GOLD if lt < tp else PAPER, 1)
    flash(c, lt, ts + 0.1, GOLD, 0.25)


def s4(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.1, 640, 900)
    beach(c, g)
    rich(c, 230, SAND + 20, 0.85, g, {"arm_r": -0.2, "fore_r": 0.1, "arm_l": 0.1, "look": 0.6, "blink": 0, "smile": -0.4})
    fisher(c, 700, SAND + 80, 1.25, g, {"look": -0.2, "blink": blink(g, 2.2), "smile": 0.3 + 0.7 * ease(seg(lt, 0.1, 0.5)), "lean": 0.02 * math.sin(g)})
    jt = (lt * 0.8) % 1   # a fish jumps
    fish(c, 360 + 240 * jt, 900 - 160 * math.sin(math.pi * jt), 0.7, -1.2 + 2.4 * jt, 0.9)
    c.restore()
    headline(c, "THAT'S WHAT I'M", "DOING RIGHT NOW", GOLD, lt, y=280)


def bar(c, x, y, w, h, fill, col, label, val, a=1.0):
    rrect(c, x, y, w, h, 20); c.set_source_rgba(*NIGHT, 0.94 * a); c.fill_preserve(); c.set_source_rgba(*col, 0.8 * a); c.set_line_width(3); c.stroke()
    if fill > 0.01:
        rrect(c, x + 8, y + 8, (w - 16) * clamp(fill), h - 16, 14); c.set_source_rgba(*col, 0.85 * a); c.fill()
    text(c, label, x + 24, y - 16, 28, SAGE, a, BODY, True, align="l", track=2)
    text(c, val, x + w - 20, y - 14, 44, col, a, align="r")


def s5(c, lt, d, g):
    storm = ease(seg(lt, 0.0, 0.18 * d))
    tl = 0.3 * d
    sx, sy = shake(lt, tl, tl + 0.5, 8)
    c.save(); c.translate(sx, sy); cam(c, lt, d, 1.0, 1.06, 540, 900)
    beach(c, g, storm)
    boat(c, 520, 930, 0.7, g * 3, 1.0, 1, hexc("#8A7A5E"))
    fisher(c, 300, SAND + 20, 0.9, g, {"look": 0.3, "blink": 0, "smile": -0.6, "arm_r": 0.1, "fore_r": 0.2}, 1.0, rod=False)
    c.restore()
    if storm > 0:
        r = random.Random(1)
        c.set_source_rgba(*SAGE, 0.35 * storm); c.set_line_width(2.5)
        for i in range(90):
            x = (r.uniform(0, W) + g * 260) % W; y = (r.uniform(0, H) + g * 1500 * r.uniform(0.8, 1.2)) % 1400
            c.move_to(x, y); c.line_to(x - 14, y + 44); c.stroke()
    flash(c, lt, tl, PAPER, 0.45, 0.25)
    headline(c, "THE PART", "NOBODY TELLS YOU", RED, lt, y=280)
    tc = 0.5 * d
    if lt > tc:
        k = back(seg(lt, tc, tc + 0.4)); a = clamp(seg(lt, tc, tc + 0.25))
        days = int(30 * ease(seg(lt, tc, tc + 1.4)))
        c.save(); c.translate(760, 620); c.scale(max(0.02, k), max(0.02, k))
        rrect(c, -170, -140, 340, 280, 22); c.set_source_rgba(*PAPER, 0.95 * a); c.fill()
        rrect(c, -170, -140, 340, 64, 22); c.set_source_rgba(*RED, a); c.fill()
        text(c, "SICK MONTH", 0, -92, 32, PAPER, a, BODY, True, track=3)
        for i in range(30):
            xx, yy = -140 + (i % 6) * 56, -50 + (i // 6) * 38
            if i < days:
                c.set_source_rgba(*RED, a); c.set_line_width(4); c.move_to(xx + 8, yy - 12); c.line_to(xx + 32, yy + 12); c.move_to(xx + 32, yy - 12); c.line_to(xx + 8, yy + 12); c.stroke()
            else:
                c.set_source_rgba(*BASE, 0.25 * a); c.rectangle(xx + 10, yy - 10, 20, 20); c.fill()
        c.restore()
    tb = 0.78 * d
    if lt > tb:
        a = clamp(seg(lt, tb, tb + 0.25)) * (0.75 + 0.25 * math.sin(lt * 14))
        bar(c, 140, 1040, 800, 80, 0.0, RED, "SAVINGS", "$0", a)


def shield(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, 0, 260, LIME, 0.2 * a)
    c.move_to(0, -150); c.curve_to(80, -110, 120, -110, 130, -100); c.curve_to(130, 20, 90, 110, 0, 160)
    c.curve_to(-90, 110, -130, 20, -130, -100); c.curve_to(-120, -110, -80, -110, 0, -150); c.close_path()
    c.set_source_rgba(*LIME, 0.18 * a); c.fill_preserve(); c.set_source_rgba(*LIME, a); c.set_line_width(8); c.stroke()
    c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(-50, 0); c.line_to(-10, 45); c.line_to(60, -45); c.stroke()
    c.restore()


def s6(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 950)
    beach(c, g, 0.7, 0.8)
    r = random.Random(1)
    c.set_source_rgba(*SAGE, 0.25); c.set_line_width(2.5)
    for i in range(60):
        x = (r.uniform(0, W) + g * 260) % W; y = (r.uniform(0, H) + g * 1500 * r.uniform(0.8, 1.2)) % 1400
        c.move_to(x, y); c.line_to(x - 14, y + 44); c.stroke()
    spotlight(c, 540, 0, SAND, 140, 560, g, 0.22)
    rich(c, 540, SAND + 20, 1.0, g, {"arm_r": 0.4, "fore_r": -0.8, "arm_l": -0.4, "fore_l": 0.8, "look": 0.0, "blink": blink(g), "smile": 0.7})
    c.restore()
    headline(c, "NOT JUST A BEACH", "IT BUYS SAFETY", LIME, lt, y=280)
    k = back(seg(lt, 0.45 * d, 0.45 * d + 0.45))
    if lt > 0.45 * d: shield(c, 540, 560, max(0.02, k) * 0.6)
    fill = ease(seg(lt, 0.1, 0.8 * d))
    bar(c, 140, 1040, 800, 80, fill, GOLD, "SAVINGS", "FULL" if fill > 0.98 else "FILLING", 1)


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    beach(c, g)
    rich(c, 200, SAND + 20, 0.7, g, {"arm_r": -0.3, "fore_r": 0.2, "look": 0.4, "blink": blink(g), "smile": 0.7})
    fisher(c, 840, SAND + 20, 0.7, g, {"look": -0.3, "blink": blink(g, 3.0, 1), "smile": 0.8})
    c.restore()
    headline(c, "WHAT IS YOUR", "ENOUGH NUMBER?", GOLD, lt, y=280)
    k = eout(seg(lt, 0.15 * d, 0.15 * d + 0.4))
    if k > 0:
        vals = ["$2,000", "$3,500", "$5,000", "$8,000", "$12,000"]; v = vals[int(g * 2.5) % len(vals)]
        rrect(c, 270, 460, 540, 200, 26); c.set_source_rgba(*NIGHT, 0.94 * k); c.fill_preserve(); c.set_source_rgba(*GOLD, 0.8 * k); c.set_line_width(3); c.stroke()
        text(c, v, 540, 570, 100, GOLD, k)
        text(c, "A MONTH", 540, 628, 28, SAGE, k, BODY, True, track=3)
    if lt > 0.4 * d: bar(c, 140, 740, 800, 70, ease(seg(lt, 0.4 * d, 0.7 * d)), LIME, "SAVINGS TO PROTECT IT", "", 1)
    bigpill(c, "COMMENT + SHARE", lt, 0.7 * d, 910, 560)


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    out += [(starts[0] + 0.5, "stomp", -26), (starts[3] + 0.08 * durs[3] + 0.1, "stomp", -22), (starts[5] - 0.2, "thunder", -26)]
    return out


EP = {"voice": "fisher", "lines": LINES, "tempo": 1.05, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m05_ambient_piano.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("rich", "fisherman", "question", "sell", "boat", "company", "millions", "beach", "storm", "nothing", "safety", "enough")}
