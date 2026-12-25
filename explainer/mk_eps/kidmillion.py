"""WHAT IF you saved for your child from birth and stopped at 18? (STORIES row from deadliftdividends DeSGw2ey7jX, our own staging.)
MATHS (checked 26 Dec 2026): monthly rate r = 1.07^(1/12) - 1 = 0.5654%, 216 monthly deposits, value at 18 = m x ((1+r)^216 - 1) / r:
  $50 -> $21,046   $75 -> $31,569   $100 -> $42,092   (1.07^18 = 3.380)
Then nothing added for 47 years (18 to 65): x 1.07^47 = x 24.046:
  $50 -> $506,064 ("about 506 thousand")   $75 -> $759,096 ("about 760 thousand")   $100 -> $1,012,127 ("over one million")
Put in: $100 x 216 = $21,600. 7% a year AFTER inflation, so values are in today's money. Example return, not a promise. No real people."""
import math, random
from mk import *

LINES = ["What if you saved 100 dollars a month for your child from birth... and stopped at 18?",
         "Three parents. One puts in 50 dollars a month, one puts in 75, one puts in 100.",
         "It all goes into the stock market, growing 7 percent a year after rising prices.",
         "At 18, they stop. About 21 thousand, 32 thousand and 42 thousand dollars.",
         "Then nobody adds a single dollar. For 47 years.",
         "At 65, the 50 dollar kid has about 506 thousand. The 75 dollar kid, about 760 thousand.",
         "And the 100 dollar kid? Over one million dollars, in today's money. From just 21,600 dollars put in.",
         "Seven percent is an example, not a promise. Send this to a parent you know."]

R = 1.07 ** (1 / 12) - 1
AT18 = [m * ((1 + R) ** 216 - 1) / R for m in (50, 75, 100)]
AT65 = [v * 1.07 ** 47 for v in AT18]
JX = [220, 540, 840]
COLS = [SAGE, BRONZE, GOLD]
P1 = {"top": hexc("#3B4A6B"), "hair": "messy"}
P2 = {"top": hexc("#5A3A4A"), "hoodie": False, "shirt": PAPER, "hair": "short", "hair_col": hexc("#3A2A20"), "glasses": True}
P3 = {"top": hexc("#2E4A3A"), "hoodie": False, "shirt": hexc("#DCE3EC"), "hair": "slick"}
PARENTS = [P1, P2, P3]


def cam(c, lt, d, z0=1.0, z1=1.07, cx=540, cy=900):
    k = ease(lt / max(d, 0.1)); z = lerp(z0, z1, k); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)


def room(c, g, dim=1.0):
    vgrad(c, 0, 0, W, H, lerp3(NIGHT, NAVY, 0.25), BASE)
    window(c, 140, 330, 800, 640, g, dim)
    floor(c, 1290)
    c.set_source_rgba(*BRONZE, 0.22 * dim); c.rectangle(0, 1270, W, 6); c.fill()


def jar(c, x, base, w, h, fill, col=GOLD, a=1.0, g=0):
    """glass jar on the floor; fill 0..1 of gold coins"""
    top = base - h
    glow(c, x, base - h * 0.4, w * 0.9, col, 0.10 * a * (0.3 + fill))
    rrect(c, x - w / 2, top, w, h, 28); c.set_source_rgba(*NIGHT, 0.92 * a); c.fill()
    rrect(c, x - w / 2, top, w, h, 28); c.set_source_rgba(*PAPER, 0.06 * a); c.fill()
    if fill > 0:
        fh = (h - 20) * clamp(fill)
        c.save(); rrect(c, x - w / 2 + 8, top + 10, w - 16, h - 18, 22); c.clip()
        vgrad(c, x - w / 2, base - 8 - fh, w, fh, col, lerp3(col, BASE, 0.45), a, a)
        c.set_source_rgba(*BASE, 0.25 * a); c.set_line_width(2)
        for k in range(int(fh // 16)):
            yy = base - 14 - k * 16; c.move_to(x - w / 2, yy); c.line_to(x + w / 2, yy + 3 * math.sin(k)); c.stroke()
        c.set_source_rgba(*PAPER, 0.5 * a); c.rectangle(x - w / 2, base - 8 - fh, w, 3); c.fill()
        c.restore()
    rrect(c, x - w / 2, top, w, h, 28); c.set_source_rgba(*PAPER, 0.45 * a); c.set_line_width(4); c.stroke()
    c.set_source_rgba(*PAPER, 0.25 * a); c.set_line_width(8); c.move_to(x - w / 2 + 22, top + 40); c.line_to(x - w / 2 + 22, top + h * 0.6); c.stroke()
    rrect(c, x - w / 2 - 8, top - 26, w + 16, 30, 8); c.set_source_rgba(*BRONZE, a); c.fill()


def padlock(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, 0, 120, RED, 0.25 * a)
    c.set_source_rgba(*RED, a); c.set_line_width(14); c.arc(0, -30, 34, math.pi, 0); c.stroke()
    rrect(c, -55, -30, 110, 86, 14); c.fill()
    c.set_source_rgba(*BASE, a); c.arc(0, 4, 11, 0, 6.2832); c.fill(); c.rectangle(-4, 6, 8, 26); c.fill()
    c.restore()


def crib(c, x, base, g, a=1.0, kick=0.0):
    c.set_source_rgba(*BRONZE, a); c.rectangle(x - 170, base - 230, 16, 230); c.fill(); c.rectangle(x + 154, base - 230, 16, 230); c.fill()
    rrect(c, x - 160, base - 120, 320, 30, 10); c.set_source_rgba(*PAPER, 0.9 * a); c.fill()
    # baby: head + blanket, wiggles
    wig = 4 * math.sin(g * 5) + kick
    c.save(); c.translate(x - 60, base - 150 + wig * 0.3)
    c.arc(0, 0, 40, 0, 6.2832); c.set_source_rgba(*SKIN, a); c.fill()
    c.arc(-6, -30, 16, math.pi, 0); c.set_source_rgba(*HAIR, a); c.fill()
    c.set_source_rgba(*BASE, a); c.set_line_width(4)
    for sx in (-14, 14): c.arc(sx, 2, 6, 0.2, math.pi - 0.2); c.stroke()
    c.restore()
    rrect(c, x - 40, base - 180 + wig * 0.2, 180, 70, 30); c.set_source_rgba(*hexc("#7F9CC8"), a); c.fill()
    c.set_source_rgba(*BRONZE, a); c.rectangle(x - 170, base - 250, 340, 16); c.fill()
    for k in range(9):
        c.rectangle(x - 150 + k * 37, base - 236, 7, 116); c.fill()


def tree(c, x, base, h, g, col=GOLD, a=1.0, seed=1):
    """money tree: trunk grows to height h, canopy of coins scales with it"""
    if h < 4: return
    sw = 0.02 * math.sin(g * 1.3 + seed)
    c.save(); c.translate(x, base); c.rotate(sw)
    tw = 14 + h * 0.05
    c.move_to(-tw, 0); c.curve_to(-tw * 0.7, -h * 0.5, -tw * 0.4, -h * 0.8, -4, -h); c.line_to(4, -h); c.curve_to(tw * 0.4, -h * 0.8, tw * 0.7, -h * 0.5, tw, 0)
    c.close_path(); c.set_source_rgba(*hexc("#5A4330"), a); c.fill()
    r = random.Random(seed); rad = 40 + h * 0.32
    glow(c, 0, -h, rad * 1.6, col, 0.18 * a)
    n = int(10 + h / 7)
    for i in range(n):
        ang = r.uniform(0, 6.2832); d_ = math.sqrt(r.random()) * rad
        px, py = math.cos(ang) * d_, -h + math.sin(ang) * d_ * 0.75
        rr = r.uniform(11, 20) * (0.8 + 0.2 * math.sin(g * 2 + i))
        c.arc(px, py, rr, 0, 6.2832); c.set_source_rgba(*lerp3(col, BRONZE, r.random() * 0.5), a * 0.95); c.fill()
        c.arc(px - rr * 0.3, py - rr * 0.3, rr * 0.35, 0, 6.2832); c.set_source_rgba(*PAPER, 0.35 * a); c.fill()
    c.restore()


def drops(c, lt, x, top, every, t0=0, t1=99, a=1.0, size=0.8):
    """a coin falls into a jar every `every` seconds"""
    if lt < t0: return
    k0 = int((min(lt, t1) - t0) / every)
    for k in range(max(0, k0 - 3), k0 + 1):
        u = lt - t0 - k * every
        if u < 0 or u > 0.45: continue
        yy = top - 260 + 260 * (u / 0.45) ** 2
        coin(c, x + 12 * math.sin(k * 2.1), yy, u * 14, size, a * clamp((0.45 - u) / 0.1 + 0.3))


def bigpill(c, s, lt, t0, y=1110, w=560):
    if lt < t0: return
    k = back(seg(lt, t0, t0 + 0.5)); a = clamp(seg(lt, t0, t0 + 0.3))
    c.save(); c.translate(540, y); c.scale(max(k, 0.02), max(k, 0.02))
    glow(c, 0, 0, 360, GOLD, 0.15 * a)
    rrect(c, -w / 2, -64, w, 128, 64); c.set_source_rgba(*GOLD, a); c.fill()
    text(c, s, 0, 22, 60, BASE, a)
    c.restore()


def short_k(v): return f"${v / 1000:,.0f}K"


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: coin every 0.3 s into the jar, month + balance roll, padlock slams on "stopped at 18"
    tl = d - 1.0
    z = punch(lt, (0.3, tl, tl + 0.5), 0.06); sx, sy = shake(lt, tl, tl + 0.4, 12)
    c.save(); apply_punch(c, z, 540, 1000, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.08, 540, 1050)
    room(c, g)
    spotlight(c, 680, 0, 1290, 140, 520, g, 0.22)
    crib(c, 330, 1290, g, 1.0, 6 * math.sin(lt * 14) if lt < 0.6 else 0)
    months = min(216, int(216 * seg(lt, 0.15, tl) ** 1.3))
    bal = 100 * ((1 + R) ** months - 1) / R if months else 0
    jar(c, 720, 1290, 230, 360, 0.08 + 0.8 * months / 216, GOLD, 1.0, g)
    drops(c, lt, 720, 930, 0.3, 0.0, tl)
    if lt > tl:
        k = back(seg(lt, tl, tl + 0.35)); padlock(c, 720, 1080, max(0.02, k) * 1.1)
    c.restore(); c.restore()
    headline(c, "$100 A MONTH FROM BIRTH", "= $1 MILLION?", GOLD, lt, y=280)
    k = eout(seg(lt, 0.2, 0.5))
    age = 18 * months / 216
    tag(c, f"AGE {int(age)}  ·  MONTH {months}", 540, 560, PAPER, k)
    text(c, money(bal), 720, 860, 64, GOLD, k)
    flash(c, lt, tl, RED, 0.22)


def s1(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 1050)
    room(c, g, 0.5)
    c.restore()
    c.set_source_rgba(*BASE, 0.35); c.paint()
    headline(c, "THREE PARENTS", "THREE AMOUNTS", GOLD, lt, y=280)
    hits = [0.24 * d, 0.62 * d, 0.86 * d]
    for i in range(3):
        a = clamp(seg(lt, hits[i] - 0.4, hits[i]))
        if a <= 0: continue
        k = back(seg(lt, hits[i] - 0.4, hits[i] + 0.05))
        bob = 6 * math.sin(g * 2 + i)
        person(c, JX[i], 1250 + 40 * (1 - k), 0.62, dict(PARENTS[i], arm_r=-0.6, fore_r=-1.2, blink=1.0 if (g + i) % 2.6 < 0.1 else 0, smile=0.6, look=0.1 * math.sin(g + i)), a)
        jar(c, JX[i], 1290, 190, 200, 0.06 + 0.04 * i, COLS[i], a, g)
        drops(c, lt, JX[i], 1090, [0.9, 0.6, 0.45][i], hits[i], 99, a, 0.7)
        c.save(); c.translate(JX[i], 600 + bob); s_ = max(0.02, k); c.scale(s_, s_)
        card(c, -130, -70, 260, 140, f"${[50, 75, 100][i]}", "A MONTH", COLS[i], a, 78); c.restore()


def s2(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 800)
    vgrad(c, 0, 0, W, H, lerp3(NIGHT, NAVY, 0.3), BASE)
    city(c, 0, 900, W, 330, g, 0.45)
    floor(c, 1230)
    c.restore()
    tag(c, "THE WHOLE STOCK MARKET", 540, 300, PAPER, eout(seg(lt, 0.0, 0.4)))
    # chart card with a line that keeps drawing up
    k = eout(seg(lt, 0.1, 0.5))
    x0, y0, w, h = 120, 380, 840, 520
    glow(c, 540, 640, 520, LIME, 0.08 * k)
    rrect(c, x0, y0, w, h, 26); c.set_source_rgba(*NIGHT, 0.94 * k); c.fill_preserve(); c.set_source_rgba(*LIME, 0.8 * k); c.set_line_width(3); c.stroke()
    c.set_source_rgba(*PAPER, 0.06 * k); c.set_line_width(2)
    for j in range(1, 5): c.move_to(x0 + 30, y0 + j * h / 5); c.line_to(x0 + w - 30, y0 + j * h / 5); c.stroke()
    r = random.Random(3); pts = []
    for i in range(61):
        u = i / 60; v = (1.07 ** (u * 47) - 1) / (1.07 ** 47 - 1)
        pts.append((x0 + 40 + u * (w - 80), y0 + h - 40 - v * (h - 140) + r.uniform(-14, 14) * (0.3 + u)))
    n = int(1 + 60 * ease(seg(lt, 0.3, d - 0.2)))
    c.set_source_rgba(*LIME, k); c.set_line_width(7); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(*pts[0])
    for p in pts[1:n]: c.line_to(*p)
    c.stroke()
    px, py = pts[n - 1]; glow(c, px, py, 50, LIME, 0.6 * k); c.arc(px, py, 10, 0, 6.2832); c.set_source_rgba(*PAPER, k); c.fill()
    ka = back(seg(lt, 0.25 * d, 0.25 * d + 0.4)); aa = clamp(seg(lt, 0.25 * d, 0.25 * d + 0.25))
    if aa > 0:
        c.save(); c.translate(400, 520); c.scale(max(0.02, ka), max(0.02, ka)); text(c, "+7% A YEAR", 0, 30, 110, GOLD, aa); c.restore()
    kb = eout(seg(lt, 0.62 * d, 0.62 * d + 0.4))
    if kb > 0: tag(c, "AFTER RISING PRICES", 540, 990 + 20 * (1 - kb), GOLD, kb)
    for i in range(3):
        ki = eout(seg(lt, 0.4 + i * 0.2, 0.8 + i * 0.2))
        xx = 230 + i * 310
        rrect(c, xx - 130, 1060, 260, 120, 20); c.set_source_rgba(*NIGHT, 0.94 * ki); c.fill_preserve(); c.set_source_rgba(*COLS[i], 0.8 * ki); c.set_line_width(2.5); c.stroke()
        text(c, f"${[50, 75, 100][i]}/MO", xx, 1112, 40, PAPER, ki)
        text(c, "+7%", xx, 1160, 34, LIME, ki * (0.75 + 0.25 * math.sin(g * 4 + i)), BODY, True)


def s3(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 1050)
    room(c, g, 0.45)
    c.restore()
    c.set_source_rgba(*BASE, 0.3); c.paint()
    up = ease(seg(lt, 0.0, 0.6))
    age = int(18 * up)
    text(c, f"AGE {age}", 540, 400, 150, PAPER, eout(seg(lt, 0, 0.3)))
    hits = [0.40 * d, 0.60 * d, 0.80 * d]
    for i in range(3):
        f = (AT18[i] / AT18[2]) * 0.85 * up
        jar(c, JX[i], 1290, 210, 260, max(0.03, f), COLS[i], 1.0, g)
        drops(c, lt, JX[i], 1030, [0.3, 0.2, 0.15][i], 0, 0.6, 1.0, 0.7)
        if lt > 0.65:
            k = back(seg(lt, 0.65 + i * 0.12, 1.0 + i * 0.12)); padlock(c, JX[i], 1150, max(0.02, k) * 0.7)
        if lt > hits[i]:
            k = back(seg(lt, hits[i], hits[i] + 0.4)); a = clamp(seg(lt, hits[i], hits[i] + 0.25))
            v = AT18[i] * ease(seg(lt, hits[i], hits[i] + 0.5))
            c.save(); c.translate(JX[i], 780); c.scale(max(0.02, k), max(0.02, k))
            card(c, -140, -70, 280, 140, money(v), f"${[50, 75, 100][i]}/MO", COLS[i], a, 54); c.restore()
    if lt > 0.65: tag(c, "AGE 18: THEY STOP", 540, 560, RED, eout(seg(lt, 0.65, 1.0)))
    flash(c, lt, 0.65, RED, 0.15)


def s4(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 1000)
    room(c, g, 0.35)
    c.restore()
    c.set_source_rgba(*BASE, 0.4); c.paint()
    age = 18 + int(47 * ease(seg(lt, 0.2, d - 0.3)))
    text(c, f"AGE {age}", 540, 420, 150, PAPER, 1)
    # calendar page flipping each 0.15 s
    flip = (lt / 0.15) % 1
    c.save(); c.translate(540, 640)
    rrect(c, -150, -110, 300, 220, 18); c.set_source_rgba(*PAPER, 0.95); c.fill()
    c.set_source_rgba(*RED, 1); rrect(c, -150, -110, 300, 60, 18); c.fill()
    text(c, "YEAR", 0, -66, 34, PAPER, 1, BODY, True, track=3)
    text(c, f"{age - 17}", 0, 70, 110, BASE, 1)
    c.save(); c.scale(1, max(0.02, 1 - flip)); rrect(c, -150, -110, 300, 110, 18); c.set_source_rgba(*PAPER, 0.6 * (1 - flip)); c.fill(); c.restore()
    c.restore()
    tag(c, "$0 ADDED", 540, 850, RED, eout(seg(lt, 0.2, 0.5)))
    for i in range(3):
        jar(c, JX[i], 1290, 210, 260, (AT18[i] / AT18[2]) * 0.85, COLS[i], 0.8, g)
        padlock(c, JX[i], 1150, 0.7, 0.8)
        tree(c, JX[i], 1030, 60 * ease(seg(lt, 0.4, d)), g, COLS[i], 0.9, i + 1)
    text(c, "47 YEARS", 540, 960, 70, GOLD, eout(seg(lt, d * 0.55, d * 0.55 + 0.35)))


def s5(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.04, 540, 1000)
    room(c, g, 0.35)
    c.restore()
    c.set_source_rgba(*BASE, 0.4); c.paint()
    tag(c, "AGE 65", 540, 300, PAPER, 1)
    hmax = 470
    grow = [ease(seg(lt, 0.0, 0.42 * d)), ease(seg(lt, 0.25 * d, 0.75 * d)), 0.42 * ease(seg(lt, 0.2 * d, d))]
    for i in range(3):
        jar(c, JX[i], 1290, 210, 260, (AT18[i] / AT18[2]) * 0.85, COLS[i], 0.8, g)
        h = 60 + hmax * (AT65[i] / AT65[2]) * grow[i] if i < 2 else 60 + hmax * grow[i]
        tree(c, JX[i], 1030, h, g, COLS[i], 1.0, i + 1)
        if i < 2:
            t0 = [0.25 * d, 0.70 * d][i]
            if lt > t0:
                k = back(seg(lt, t0, t0 + 0.4)); a = clamp(seg(lt, t0, t0 + 0.25))
                c.save(); c.translate(JX[i], 1030 - h - 100); c.scale(max(0.02, k), max(0.02, k))
                card(c, -135, -62, 270, 124, ["$506K", "$760K"][i], "ABOUT", COLS[i], a, 64); c.restore()
        else:
            text(c, "?", JX[i], 1030 - h - 80, 110, GOLD, 0.5 + 0.5 * math.sin(g * 5))


def s6(c, lt, d, g):
    tb = 0.35
    z = punch(lt, (tb + 1.0, 0.68 * d), 0.06); sx, sy = shake(lt, tb + 1.0, tb + 1.4, 10)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 1000)
    room(c, g, 0.35)
    c.restore()
    c.set_source_rgba(*BASE, 0.4); c.paint()
    spotlight(c, 840, 0, 1290, 120, 520, g, 0.18 + 0.1 * clamp(seg(lt, tb + 1.0, tb + 1.3)))
    hmax = 470; up = ease(seg(lt, tb, tb + 1.0))
    for i in range(3):
        jar(c, JX[i], 1290, 210, 260, (AT18[i] / AT18[2]) * 0.85, COLS[i], 0.8 if i < 2 else 1.0, g)
        h = 60 + hmax * (AT65[i] / AT65[2]) if i < 2 else 60 + hmax * lerp(0.42, 0.9, up)
        tree(c, JX[i], 1030, h, g, COLS[i], 0.55 if i < 2 else 1.0, i + 1)
    c.restore()
    rain(c, lt, tb + 1.0, 22, 6, "coin", dur=2.2, y_end=1250)
    v = AT65[2] * up
    k = eout(seg(lt, tb, tb + 0.3))
    text(c, money(v), 540, 300, 104, GOLD, k)
    tag(c, "IN TODAY'S MONEY", 540, 380, PAPER, eout(seg(lt, 0.4 * d, 0.4 * d + 0.4)))
    flash(c, lt, tb + 1.0, GOLD, 0.28)
    t1 = 0.68 * d
    if lt > t1:
        kk = back(seg(lt, t1, t1 + 0.45)); a = clamp(seg(lt, t1, t1 + 0.3))
        c.save(); c.translate(420, 640); c.rotate(-0.05); c.scale(max(0.02, kk), max(0.02, kk))
        card(c, -210, -90, 420, 180, "$21,600", "YOU PUT IN", PAPER, a, 92, PAPER); c.restore()


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1050)
    room(c, g)
    spotlight(c, 700, 0, 1290, 140, 560, g, 0.2)
    crib(c, 300, 1290, g)
    jar(c, 740, 1290, 210, 260, 0.85, GOLD, 1.0, g)
    tree(c, 740, 1030, 220, g, GOLD, 1.0, 3)
    c.restore()
    headline(c, "SEND THIS TO", "A PARENT", GOLD, lt, y=280)
    tag(c, "7% IS AN EXAMPLE, NOT A PROMISE", 540, 470, SAGE, eout(seg(lt, 0.2, 0.6)))
    bigpill(c, "SAVE + SHARE", lt, d * 0.45, 620)


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    out += [(starts[3] + 0.65, "stomp", -22), (starts[6] + 1.35, "coins_pour", -24)]
    return out


EP = {"voice": "kidmillion2", "lines": LINES, "tempo": 1.08, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m05_ambient_piano.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("child", "birth", "parents", "stock", "market", "stop", "nobody", "million", "promise", "parent")}
