"""STORY: ONE INCOME VS FIVE INCOMES (owner sent 19 Dec: motionhabitsclub Dg43Gd9oTJZ). Our own two friends and staging, Liam narration,
never the original's song or lyrics. Story numbers are our own example: savings $5,000 used at $1,000 a month = gone in 5 months.
No real people, no logos."""
import math, random
from mk import *

LINES = ["He lost his job, and his whole life fell. His friend lost the same job, and didn't move.",
         "Two friends, same job, same pay. Each pillar under them is one income.",
         "The first has one pillar: his job. After work, he watches TV.",
         "The second builds more. A weekend skill. A flat he rents out. Investments. An online page.",
         "Then the company cuts jobs. Both lose their work.",
         "The first drops onto his savings. 5,000 dollars, gone in five months.",
         "The second still has four. He wobbles, but stays up.",
         "Then he climbs down and teaches his friend his skill.",
         "How many pillars do you have? Comment the number, and send this to a friend."]

SAM = {"top": HOOD}                                   # friend 1: navy hoodie
LEO = {"top": hexc("#3F5A48"), "hoodie": False, "shirt": PAPER, "hair": "slick", "hair_col": hexc("#3A2A22")}   # friend 2
GROUND = 1200
LX, RX = 290, 770
SLOTS = (-150, -75, 0, 75, 150)
NAMES = ("SKILL", "RENT", "WORK", "INVEST", "ONLINE")    # WORK sits in the middle slot


def stage(c, g, dim=0.45):
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 300, 900, 860, g, dim); c.set_source_rgba(*BASE, 0.55); c.paint()
    vgrad(c, 0, GROUND, W, H - GROUND, NIGHT, BASE)
    c.set_source_rgba(*PAPER, 0.08); c.rectangle(0, GROUND, W, 3); c.fill()


def stamp(c, s, x, y, lt, t0, col=RED, size=70, rot=-0.08):
    if lt < t0: return
    k = seg(lt, t0, t0 + 0.25); sc = lerp(2.2, 1.0, eout(k)); a = clamp(k * 2)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    font(c, HEAD, size); tw = c.text_extents(s)[4]
    rrect(c, -tw / 2 - 26, -size * 0.85, tw + 52, size * 1.15, 12); c.set_source_rgba(*col, a); c.set_line_width(7); c.stroke()
    text(c, s, 0, size * 0.18, size, col, a)
    c.restore()


def pillar(c, x, top, bot, label, fill=1.0, a=1.0, col=LIME, crack=0.0, g=0.0):
    """glass pillar full of stacked cash; fill = how full (0..1)"""
    w = 56; h = bot - top
    if h < 4 or a <= 0: return
    c.save()
    rrect(c, x - w / 2, top, w, h, 10); c.set_source_rgba(*PAPER, 0.08 * a); c.fill_preserve()
    c.set_source_rgba(*PAPER, 0.35 * a); c.set_line_width(2.5); c.stroke()
    fh = (h - 8) * clamp(fill)
    if fh > 2:
        c.save(); rrect(c, x - w / 2 + 5, bot - 4 - fh, w - 10, fh, 6); c.clip()
        n = int(fh // 12) + 1
        for k in range(n):
            yy = bot - 4 - (k + 1) * 12
            c.set_source_rgba(*lerp3(hexc("#7FA86A"), hexc("#5C8450"), (k % 2) * 0.6), a); c.rectangle(x - w / 2 + 5, yy, w - 10, 11); c.fill()
        c.restore()
        glow(c, x, bot - fh, 50, col, 0.25 * a)
    c.set_source_rgba(1, 1, 1, 0.18 * a); c.rectangle(x - w / 2 + 8, top + 8, 6, max(0, h - 16)); c.fill()
    if crack > 0:
        c.set_source_rgba(*RED, a); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
        pts = [(x - 20, top + h * 0.2), (x + 10, top + h * 0.35), (x - 14, top + h * 0.5), (x + 16, top + h * 0.68), (x - 8, top + h * 0.85)]
        n = max(1, int(crack * (len(pts) - 1)) + 1); c.move_to(*pts[0])
        for p in pts[1:n]: c.line_to(*p)
        c.stroke()
    c.save(); c.translate(x, bot - 26); c.rotate(-math.pi / 2)
    if label: text(c, label, h / 2 - 26, 9, 24, PAPER, a, BODY, True, track=2)
    c.restore()
    c.restore()


def platform(c, cx, y, a=1.0, col=BRONZE):
    rrect(c, cx - 200, y, 400, 26, 8); c.set_source_rgba(*col, a); c.fill()
    c.set_source_rgba(*GOLD, 0.5 * a); c.rectangle(cx - 196, y + 2, 392, 3); c.fill()


def pyfor(n): return 960 - 40 * (n - 1)


def side(c, cx, y, cols, who, P, g, a=1.0, scale=0.62):
    """cols: list of (slot, grow 0..1, slide px, fill, crack, alpha) pillars from the ground up to the platform"""
    for slot, grow, slide, fill, crack, pa in cols:
        x = cx + SLOTS[slot] + slide
        top = lerp(GROUND, y + 26, grow)
        pillar(c, x, top, GROUND + (0 if slide == 0 else 0), NAMES[slot], fill, pa * a, LIME, crack, g)
    platform(c, cx, y, a)
    if who is not None:
        person(c, cx, y + 2, scale, dict(who, **P), a)


def counter(c, x, n, lt=1.0, col=None, a=1.0):
    s = f"{n} INCOME" + ("" if n == 1 else "S")
    tag(c, s, x, 440, col or (RED if n == 0 else (GOLD if n >= 4 else PAPER)), a)


def blink(g, o=0): return 1.0 if ((g + o) % 2.6) < 0.1 else 0


def tv(c, x, y, g, a=1.0):
    rrect(c, x - 60, y - 80, 120, 80, 8); c.set_source_rgba(*hexc("#22242E"), a); c.fill()
    f = 0.5 + 0.5 * math.sin(g * 11) * math.sin(g * 3.7)
    rrect(c, x - 52, y - 72, 104, 64, 6); c.set_source_rgba(*lerp3(hexc("#5D7BC0"), hexc("#B8C8F0"), f), a); c.fill()
    glow(c, x, y - 40, 120, hexc("#8FA6D8"), 0.25 * a * (0.6 + 0.4 * f))
    c.set_source_rgba(*SAGE, a); c.rectangle(x - 4, y, 8, 0); c.fill()


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: rope yanks the left WORK pillar (0.3) -> platform crashes (0.9) -> cash bursts -> 0 INCOMES slams -> right WORK pulled (2.7) -> wobble, STILL UP
    t1, t2 = 0.3, 2.7
    pull1 = ease(seg(lt, t1, t1 + 0.45)); fall = eout(seg(lt, t1 + 0.4, t1 + 0.7)); pull2 = ease(seg(lt, t2, t2 + 0.45))
    z = punch(lt, (t1 + 0.65, t2 + 0.45, d - 0.6), 0.07); sx, sy = shake(lt, t1 + 0.6, t1 + 1.1, 16)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    stage(c, g)
    ly = lerp(pyfor(1), GROUND - 30, fall)
    side(c, LX, ly, [(2, 1, -420 * pull1, 1, 0, 1 - pull1)], SAM,
         {"arm_r": lerp(-0.2, 2.6, fall), "fore_r": 0.5, "arm_l": lerp(0.2, -2.6, fall), "fore_l": -0.5, "smile": lerp(0.3, -0.8, fall), "blink": blink(g), "lean": 0.25 * fall}, g)
    wob = 0.05 * math.sin((lt - t2) * 14) * math.exp(-max(0, lt - t2 - 0.4) * 2) if lt > t2 + 0.3 else 0
    ry = pyfor(5) + 40 * ease(seg(lt, t2 + 0.3, t2 + 0.6))
    c.save(); c.translate(RX, ry); c.rotate(wob); c.translate(-RX, -ry)
    cols = [(s, 1, 0, 1, 0, 1) for s in (0, 1, 3, 4)] + [(2, 1, 420 * pull2, 1, 0, 1 - pull2)]
    side(c, RX, ry, cols, LEO, {"arm_r": -0.3 + 0.4 * math.sin(g * 4) * (lt > t2), "fore_r": 0.6, "arm_l": 0.4, "fore_l": -0.6, "smile": 0.5, "blink": blink(g, 1)}, g)
    c.restore()
    burst(c, lt, t1 + 0.7, LX, GROUND - 60, 18, 5, "bill", spread=500, up=900)
    c.restore()
    headline(c, "SAME JOB LOST", "ONLY ONE FELL", GOLD, lt, y=270)
    counter(c, LX, 1 if lt < t1 + 0.6 else 0)
    counter(c, RX, 5 if lt < t2 + 0.4 else 4)
    if lt > t2 + 0.8: stamp(c, "STILL UP", 540, 640, lt, t2 + 0.8, LIME, 50, 0.06)
    flash(c, lt, t1 + 0.65, RED, 0.25)


def s1(c, lt, d, g):
    stage(c, g)
    fill = 0.4 + 0.6 * ease(seg(lt, 0.2, 1.6))
    for cx, who, o in ((LX, SAM, 0), (RX, LEO, 1)):
        k = back(seg(lt, 0.1 + o * 0.35, 0.6 + o * 0.35))
        side(c, cx, pyfor(1) + 60 * (1 - clamp(k)), [(2, clamp(k), 0, fill, 0, 1)], who,
             {"arm_r": -0.3, "fore_r": 0.5 + 0.3 * math.sin(g * 3 + o), "arm_l": 0.3, "fore_l": -0.5, "smile": 0.5, "blink": blink(g, o), "look": 0.6 * (1 - 2 * o)}, g, clamp(k * 2))
    tag(c, "SAME JOB  ·  SAME PAY", 540, 330, PAPER, eout(seg(lt, 0.4, 0.8)))
    tp = d * 0.5
    if lt > tp:
        k = back(seg(lt, tp, tp + 0.4)); a = clamp(seg(lt, tp, tp + 0.25))
        c.save(); c.translate(540, 560); c.scale(max(0.02, k) * 0.8, max(0.02, k) * 0.8)
        card(c, -270, -95, 540, 190, "1 PILLAR", "= ONE INCOME", LIME, a, 100); c.restore()
        for cx in (LX, RX):
            u = (lt * 1.3) % 1; c.set_source_rgba(*LIME, a * (1 - u)); c.set_line_width(4)
            c.new_sub_path(); c.arc(cx, 1080, 40 + 40 * u, 0, 2 * math.pi); c.stroke()


def s2(c, lt, d, g):
    stage(c, g)
    side(c, RX, pyfor(1), [(2, 1, 0, 1, 0, 1)], LEO, {"arm_r": -0.3, "fore_r": 0.5, "arm_l": 0.3, "fore_l": -0.5, "smile": 0.3, "blink": blink(g, 1)}, g, 0.3)
    tvk = back(seg(lt, d * 0.5, d * 0.5 + 0.4))
    night = ease(seg(lt, d * 0.45, d * 0.6))
    side(c, LX, pyfor(1), [(2, 1, 0, 1, 0, 1)], SAM, {"arm_r": -0.1 + 0.6 * night, "fore_r": 1.2 * night + 0.3, "arm_l": 0.2, "fore_l": -0.3, "look": -0.8 * night,
                                                    "smile": 0.6 * night, "blink": blink(g), "lean": -0.08 * night}, g)
    if tvk > 0.02:
        c.save(); c.translate(LX - 150, pyfor(1)); c.scale(max(0.02, tvk), max(0.02, tvk)); tv(c, 0, 0, g); c.restore()
        for k in range(3):   # couch potato snack crumbs flying
            u = ((lt * 1.5 + k / 3) % 1); coin(c, LX - 40 + 20 * k, pyfor(1) - 150 - 60 * math.sin(math.pi * u), lt * 4, 0.35, 0.6 * (1 - u) * night)
    counter(c, LX, 1)
    k = eout(seg(lt, 0.3, 0.7)); tag(c, "ONE PILLAR: HIS JOB", LX, 360, PAPER, k)
    if lt > d * 0.5: stamp(c, "AFTER WORK: TV", 540, 560, lt, d * 0.55, SAGE, 44, -0.05)


def s3(c, lt, d, g):
    stage(c, g)
    side(c, LX, pyfor(1), [(2, 1, 0, 1, 0, 1)], SAM, {"arm_r": 0.6, "fore_r": 1.5, "look": -0.8, "smile": 0.6, "blink": blink(g)}, g, 0.35)
    tv(c, LX - 150, pyfor(1), g, 0.35)
    times = {0: d * 0.22, 1: d * 0.4, 3: d * 0.6, 4: d * 0.78}
    n = 1 + sum(1 for t in times.values() if lt > t + 0.2)
    cols = [(2, 1, 0, 1, 0, 1)]
    for s_, t0 in times.items():
        gr = back(seg(lt, t0, t0 + 0.5))
        if gr > 0: cols.append((s_, clamp(gr), 0, ease(seg(lt, t0 + 0.2, t0 + 0.9)), 0, 1))
    ny = pyfor(1) - sum(40 * ease(seg(lt, t0, t0 + 0.5)) for t0 in times.values())
    hammer = math.sin(g * 12)
    side(c, RX, ny, cols, LEO, {"arm_r": -1.6 + 0.6 * hammer, "fore_r": 0.8, "arm_l": 0.3, "fore_l": -0.4, "smile": 0.7, "blink": blink(g, 1), "look": 0.4 * math.sin(g)}, g)
    for s_, t0 in times.items():
        if t0 < lt < t0 + 0.6:
            u = (lt - t0) / 0.6; c.set_source_rgba(*GOLD, 1 - u); c.set_line_width(4); c.new_sub_path(); c.arc(RX + SLOTS[s_], GROUND - 10, 20 + 70 * u, 0, 2 * math.pi); c.stroke()
    counter(c, LX, 1, a=0.5)
    counter(c, RX, n)


def s4(c, lt, d, g):
    stage(c, g)
    cr = ease(seg(lt, d * 0.45, d * 0.9)); red = clamp(seg(lt, d * 0.4, d * 0.6))
    side(c, LX, pyfor(1), [(2, 1, 0, 1, cr, 1)], SAM, {"arm_r": 0.2, "fore_r": 0.6 + 0.5 * cr, "smile": 0.3 - 1.0 * cr, "blink": blink(g), "look": 0.3}, g)
    side(c, RX, pyfor(5), [(s, 1, 0, 1, 0, 1) for s in (0, 1, 3, 4)] + [(2, 1, 0, 1, cr, 1)], LEO,
         {"arm_r": 0.2, "fore_r": 0.6, "smile": 0.4 - 0.7 * cr, "blink": blink(g, 1), "look": -0.3}, g)
    stamp(c, "JOB CUTS", 540, 330, lt, 0.25, RED, 80)
    for cx in (LX, RX):
        glow(c, cx, 1060, 120, RED, 0.3 * red * (0.6 + 0.4 * math.sin(lt * 10)))
    counter(c, LX, 1); counter(c, RX, 5)
    flash(c, lt, 0.25, RED, 0.2)


def s5(c, lt, d, g):
    stage(c, g)
    # left: WORK pillar gone, platform sits on a short SAVINGS pillar that drains month by month
    m = clamp((lt - 0.8) / (d - 1.4)) * 5
    mi = min(5, int(m)); sav = 5000 if mi == 0 else max(0, 5000 - 1000 * (mi - 1 + (ease(clamp((m - mi) / 0.3)) if mi < 5 else 1)))
    drop = eout(seg(lt, 0.0, 0.5))
    py = lerp(pyfor(1), 1000, drop) + 6 * math.sin(lt * 20) * (1 - drop)
    x = LX
    pillar(c, x, py + 26, GROUND, "", sav / 5000 if lt > 0.8 else 1.0, 1.0, GOLD)
    c.save(); c.translate(x + 5, GROUND - 20); c.rotate(-math.pi / 2); text(c, "SAVINGS", (GROUND - py) / 2 - 20, 9, 22, PAPER, 1, BODY, True, track=2, align="c"); c.restore()
    platform(c, x, py)
    person(c, x, py + 2, 0.62, dict(SAM, arm_r=0.5, fore_r=-1.6, arm_l=-0.5, fore_l=1.6, smile=-0.7, blink=blink(g), look=0.2 * math.sin(g * 2)))
    for k in range(3):   # coins leaking out the bottom
        u = ((lt * 1.4 + k / 3) % 1)
        if sav > 0 and lt > 0.8: coin(c, x + 40 + 60 * u, GROUND - 10 + 30 * u * u, lt * 6 + k, 0.5, 1 - u)
    side(c, RX, pyfor(4), [(s, 1, 0, 1, 0, 1) for s in (0, 1, 3, 4)], LEO, {"smile": 0.4, "blink": blink(g, 1)}, g, 0.35)
    k = back(seg(lt, 0.3, 0.7))
    c.save(); c.translate(LX + 230, 600); c.scale(max(0.02, k) * 0.7, max(0.02, k) * 0.7)
    card(c, -230, -95, 460, 190, f"${sav:,.0f}", (f"AFTER {mi} MONTH" + ("S" if mi > 1 else "")) if mi >= 1 else "SAVINGS", RED if sav < 2000 else GOLD, clamp(k), 100)
    c.restore()
    counter(c, LX, 0)
    if sav <= 0: stamp(c, "GONE", 540, 820, lt, 0.8 + (d - 1.4), RED, 60)


def s6(c, lt, d, g):
    stage(c, g)
    pillar(c, LX, 1026, GROUND, "", 0, 0.5, GOLD); platform(c, LX, 1000, 0.5)
    person(c, LX, 1002, 0.62, dict(SAM, arm_r=0.5, fore_r=-1.6, arm_l=-0.5, fore_l=1.6, smile=-0.7, blink=blink(g)), 0.5)
    wob = 0.06 * math.sin(lt * 9) * math.exp(-lt * 0.9)
    ry = pyfor(4)
    c.save(); c.translate(RX, ry); c.rotate(wob); c.translate(-RX, -ry)
    side(c, RX, ry, [(s, 1, 0, 1, 0, 1) for s in (0, 1, 3, 4)], LEO,
         {"arm_r": 1.4 + 0.3 * math.sin(lt * 9), "fore_r": 0.3, "arm_l": -1.4 - 0.3 * math.sin(lt * 9), "fore_l": -0.3, "smile": 0.5, "blink": blink(g, 1), "lean": -wob * 2}, g)
    c.restore()
    c.set_source_rgba(*RED, 0.6); c.set_line_width(4); c.set_dash([10, 8]); rrect(c, RX - 28, ry + 30, 56, GROUND - ry - 30, 10); c.stroke(); c.set_dash([])
    counter(c, LX, 0, a=0.6); counter(c, RX, 4)
    if lt > d * 0.55: stamp(c, "STILL UP", 480, 560, lt, d * 0.55, LIME, 52, 0.05)


def s7(c, lt, d, g):
    stage(c, g)
    # ladder from right platform; LEO climbs down and walks to SAM; a SKILL pillar grows under SAM
    ry = pyfor(4)
    c.set_source_rgba(*BRONZE, 1); c.set_line_width(7)
    lx0 = RX - 230
    c.move_to(lx0, ry + 10); c.line_to(lx0 - 50, GROUND); c.move_to(lx0 + 50, ry + 10); c.line_to(lx0, GROUND); c.stroke()
    for k in range(7):
        u = k / 7; c.move_to(lerp(lx0, lx0 - 50, u), lerp(ry + 10, GROUND, u)); c.line_to(lerp(lx0 + 50, lx0, u), lerp(ry + 10, GROUND, u)); c.stroke()
    side(c, RX, ry, [(s, 1, 0, 1, 0, 1) for s in (0, 1, 3, 4)], None, {}, g)
    down = ease(seg(lt, 0.0, 0.9)); walk = ease(seg(lt, 0.9, 1.5))
    px = lerp(lerp(RX - 60, lx0 - 20, down), LX + 250, walk); py = lerp(ry, GROUND, down)
    step = math.sin(lt * 14) * (0.3 if 0 < down < 1 or 0 < walk < 1 else 0)
    gr = back(seg(lt, 1.4, 2.2)); sy = lerp(1000, pyfor(1) + 0, clamp(gr))
    pillar(c, LX, 1026, GROUND, "", 0, 0.4, GOLD)
    cols = [(0, clamp(gr) * 0.98, 0, ease(seg(lt, 1.6, 2.4)), 0, 1)] if gr > 0 else []
    for slot, grow, slide, fill, crack, pa in cols:
        top = lerp(GROUND, sy + 26, grow); pillar(c, LX + SLOTS[slot], top, GROUND, "SKILL", fill, pa, LIME)
    platform(c, LX, sy)
    person(c, LX, sy + 2, 0.62, dict(SAM, arm_r=-0.4, fore_r=1.0, smile=lerp(-0.6, 0.8, clamp(gr)), blink=blink(g), look=0.7))
    person(c, px, py + 2, 0.62, dict(LEO, arm_r=-1.2 if walk >= 1 else 0.3 * step, fore_r=0.6 if walk >= 1 else 0.2, arm_l=-0.3 * step, smile=0.7, blink=blink(g, 1), look=-0.7))
    counter(c, LX, 1 if gr > 0.5 else 0); counter(c, RX, 4)
    if gr > 0.5: tag(c, "HE TEACHES HIS SKILL", 540, 340, GOLD, clamp((gr - 0.5) * 2))


def s8(c, lt, d, g):
    stage(c, g, 0.5)
    side(c, LX, pyfor(1), [(0, 1, 0, 1, 0, 1)], SAM, {"arm_r": -0.3, "fore_r": 0.6, "smile": 0.7, "blink": blink(g), "look": 0.6}, g, 0.5)
    side(c, RX, pyfor(4), [(s, 1, 0, 1, 0, 1) for s in (0, 1, 3, 4)], LEO, {"smile": 0.7, "blink": blink(g, 1), "look": -0.4}, g, 0.5)
    c.set_source_rgba(*BASE, 0.35); c.paint()
    headline(c, "HOW MANY PILLARS", "DO YOU HAVE?", GOLD, lt, y=300)
    sel = int(g * 2) % 5
    for i in range(5):
        k = back(seg(lt, 0.3 + i * 0.15, 0.7 + i * 0.15)); a = clamp(seg(lt, 0.3 + i * 0.15, 0.5 + i * 0.15))
        if a <= 0: continue
        on = sel == i; x = 220 + i * 160
        c.save(); c.translate(x, 560); s_ = max(0.02, k) * (1.12 if on else 1.0); c.scale(s_, s_)
        glow(c, 0, 0, 120, GOLD, (0.3 if on else 0.08) * a)
        c.arc(0, 0, 60, 0, 2 * math.pi); c.set_source_rgba(*GOLD, (0.95 if on else 0.3) * a); c.fill()
        text(c, str(i + 1), 0, 26, 72, BASE if on else PAPER, a)
        c.restore()
    if lt > d - 2.6:
        k = back(seg(lt, d - 2.6, d - 2.1)); a = clamp(seg(lt, d - 2.6, d - 2.3))
        c.save(); c.translate(540, 760); c.scale(max(k, 0.02), max(k, 0.02))
        glow(c, 0, 0, 360, GOLD, 0.15 * a)
        rrect(c, -300, -64, 600, 128, 64); c.set_source_rgba(*GOLD, a); c.fill()
        text(c, "COMMENT + SHARE", 0, 22, 60, BASE, a)
        c.restore()


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    out.append((starts[4] + 0.25, "stomp", -18))
    out.append((starts[5] + 0.4, "crash", -22))
    out.append((starts[7] + 1.5, "coin", -22))
    return out


EP = {"voice": "pillars", "lines": LINES, "tempo": 1.05, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7, s8], "music": "m05_ambient_piano.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("job", "fell", "pillar", "income", "tv", "skill", "rents", "investments", "online", "savings", "gone", "four", "teaches", "pillars")}
