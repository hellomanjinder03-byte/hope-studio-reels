"""NEWS 22 Dec 2026: Congress passes a bill to keep advanced US chips out of China; chip stocks fall.
Facts, two sources published 22 Dec 2026:
- AP / Stan Choe closing bell (thenewpulsefm.com, 22 Dec 16:34): House approved a bill to "keep the most advanced U.S. chips and
  chipmaking equipment out of China", after the Senate over the weekend; Nvidia sank 4.6%, "the single heaviest weight on the S&P 500";
  AMD fell 5.8%, Broadcom 2.7%; S&P 500 fell 31.09 to 7,318.07; Nasdaq fell 271.30 to 24,745.98; could push China to retaliate.
- Vistap Global market wrap (22 Dec 22:24 UTC): "Congress passed the Export Controls Modernization Act" to limit China's access to
  advanced AI chips; Nvidia fell 4.62% to $134.91; AMD fell 5.80%; Broadcom about 3%; S&P 500 down 0.42%, Nasdaq down 1.08%;
  China "sharply rebuked the bill".
- Motley Fool midday (22 Dec 13:04 ET): Congress approved the Export Controls Modernization Act; Nvidia down about 4.4% to 4.8% midday.
Our maths: $1,000 x (1 - 0.0462) = $953.80, "about 954". No real people as characters, no logos (company names in plain type)."""
import math, random
from mk import *
from mk_eps.trillion import cam, room

LINES = ["One vote in Washington just knocked down chip stocks. Nvidia fell almost 5 percent in a day.",
         "Congress passed a bill to keep America's most advanced chips out of China.",
         "Chips are the brains of AI. Fewer places to sell them means less money coming in.",
         "So investors sold. Nvidia fell 4.6 percent. AMD, 5.8. Broadcom, 2.7.",
         "Nvidia was the biggest drag on the whole S&P 500. The Nasdaq fell over 1 percent.",
         "Own an index fund? You felt it too. 1,000 dollars in Nvidia on Monday was about 954 by Tuesday's close.",
         "And China already slammed the bill. If it hits back, chip stocks could fall further.",
         "Would you buy chips after this drop? Comment BUY or WAIT, and send this to a friend who owns tech."]


def chip(c, x, y, s, a=1.0, pulse=0.0, crack=0.0, col=GOLD, label="AI CHIP"):
    """our own plain microchip: dark square, gold pins, glowing traces"""
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, 0, 260, col, (0.18 + 0.12 * pulse) * a)
    for side in range(4):
        c.save(); c.rotate(side * math.pi / 2)
        for k in range(7):
            c.set_source_rgba(*BRONZE, a); c.rectangle(-96 + k * 30, -150, 14, 40); c.fill()
        c.restore()
    rrect(c, -120, -120, 240, 240, 22); c.set_source_rgba(*hexc("#1E2030"), a); c.fill_preserve()
    c.set_source_rgba(*col, 0.8 * a); c.set_line_width(3); c.stroke()
    rrect(c, -80, -80, 160, 160, 14); c.set_source_rgba(*hexc("#2A2D40"), a); c.fill()
    for k in range(5):     # glowing traces
        u = (pulse * 0.8 + k * 0.2) % 1
        c.set_source_rgba(*col, (0.35 + 0.5 * u) * a); c.set_line_width(4)
        c.move_to(-70 + k * 35, -70); c.line_to(-70 + k * 35, -20 - 10 * k); c.line_to(-30 + k * 20, 30); c.stroke()
    text(c, label, 0, 62, 26, PAPER, a, BODY, True, track=3)
    if crack > 0:
        c.set_source_rgba(*RED, a); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
        pts = [(-130, -40), (-60, -10), (-20, -60), (30, 10), (70, -20), (130, 40)]
        n = crack * (len(pts) - 1)
        c.move_to(*pts[0])
        for i in range(1, len(pts)):
            if i <= n: c.line_to(*pts[i])
            else:
                f = n - (i - 1)
                if f > 0: c.line_to(lerp(pts[i - 1][0], pts[i][0], f), lerp(pts[i - 1][1], pts[i][1], f))
                break
        c.stroke()
    c.restore()


def gavel(c, x, y, ang, a=1.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.set_source_rgba(*hexc("#6B4A2E"), a); rrect(c, -10, -10, 20, 240, 8); c.fill()
    rrect(c, -80, -60, 160, 70, 16); c.set_source_rgba(*hexc("#7B5636"), a); c.fill()
    c.set_source_rgba(*GOLD, a); c.rectangle(-60, -60, 12, 70); c.fill(); c.rectangle(48, -60, 12, 70); c.fill()
    c.restore()


def drop_line(c, x0, y0, w, h, k, a=1.0, col=RED, seed=3):
    """a price line drawn left to right that ends in a drop"""
    r = random.Random(seed); pts = []
    for i in range(41):
        u = i / 40; v = 0.25 + 0.1 * math.sin(u * 9) + 0.05 * r.uniform(-1, 1)
        if u > 0.72: v += (u - 0.72) / 0.28 * 0.6
        pts.append((x0 + u * w, y0 + v * h))
    n = max(2, int(k * 41))
    c.set_source_rgba(*col, a); c.set_line_width(6); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(*pts[0])
    for p in pts[1:n]: c.line_to(*p)
    c.stroke()
    glow(c, pts[n - 1][0], pts[n - 1][1], 40, col, 0.6 * a)


def stage(c, g, dim=0.4):
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 900, g, dim); c.set_source_rgba(*BASE, 0.6); c.paint()
    spotlight(c, 540, 0, 1240, 160, 700, g, 0.12)


def stamp(c, s, x, y, lt, t0, col=RED, size=70, rot=-0.08):
    if lt < t0: return
    k = seg(lt, t0, t0 + 0.25); sc = lerp(2.2, 1.0, eout(k)); a = clamp(k * 2)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    font(c, HEAD, size); tw = c.text_extents(s)[4]
    rrect(c, -tw / 2 - 26, -size * 0.85, tw + 52, size * 1.15, 12); c.set_source_rgba(*col, a); c.set_line_width(7); c.stroke()
    text(c, s, 0, size * 0.18, size, col, a)
    c.restore()


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: gavel slams (0.3) -> PASSED stamp (0.8) -> chip cracks (1.4) -> price line dives -> NVIDIA card slams on "Nvidia fell"
    tn = d * 0.55
    z = punch(lt, (0.3, 0.8, tn), 0.07); sx, sy = shake(lt, 0.3, 0.65, 14)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    stage(c, g, 0.45)
    # wooden block + gavel at the bottom left
    rrect(c, 90, 1150, 300, 60, 12); c.set_source_rgba(*hexc("#5A3E26"), 1); c.fill()
    ang = -0.9 + 0.9 * ease(seg(lt, -0.2, 0.3)) if lt < 0.3 else -0.25 * math.sin(math.pi * seg(lt, 0.3, 0.6))
    gavel(c, 330, 1060, ang + 0.9 * 0, 1.0)
    rings(c, 240, 1150, lt, 0.3, 0.9, GOLD)
    stamp(c, "BILL PASSED", 300, 1000, lt, 0.75, RED, 56)
    chip(c, 720, 760, 0.85, 1.0, g, ease(seg(lt, 1.3, 1.9)), GOLD if lt < 1.3 else lerp3(GOLD, RED, clamp(seg(lt, 1.3, 1.9))))
    if lt > 1.6:
        drop_line(c, 560, 920, 420, 200, ease(seg(lt, 1.6, tn)), 1.0)
    c.restore()
    headline(c, "CHIP STOCKS", "JUST DROPPED", RED, lt + 0.8, y=260)
    if lt > tn:
        k = back(seg(lt, tn, tn + 0.35)); a = clamp(seg(lt, tn, tn + 0.2))
        c.save(); c.translate(560, 560); c.rotate(-0.04); c.scale(max(k, 0.02) * 0.85, max(k, 0.02) * 0.85)
        card(c, -250, -95, 500, 190, "−4.6%", "NVIDIA  ·  ONE DAY", RED, a, 110); c.restore()
    flash(c, lt, 0.3, (1, 1, 1), 0.2); flash(c, lt, tn, RED, 0.25)


def crate(c, x, y, a=1.0, col=GOLD):
    rrect(c, x - 60, y - 50, 120, 100, 10); c.set_source_rgba(*hexc("#3A2C20"), a); c.fill()
    c.set_source_rgba(*BRONZE, a); c.set_line_width(4); c.rectangle(x - 60, y - 50, 120, 100); c.stroke()
    c.move_to(x - 60, y - 50); c.line_to(x + 60, y + 50); c.stroke()
    rrect(c, x - 26, y - 26, 52, 52, 6); c.set_source_rgba(*col, 0.9 * a); c.fill()


def s1(c, lt, d, g):
    stage(c, g, 0.35)
    # a belt of chip crates rolls right toward a gate labelled CHINA; the gate slams shut, crates bump and stop
    tg = d * 0.55
    shut = back(seg(lt, tg, tg + 0.3))
    belt_y = 1000
    c.set_source_rgba(*NIGHT, 1); rrect(c, 40, belt_y + 50, 680, 30, 10); c.fill()
    for k in range(14):
        xx = 40 + ((k * 60 + (lt if lt < tg + 0.2 else tg + 0.2) * 220) % 680)
        c.set_source_rgba(*PAPER, 0.12); c.rectangle(xx, belt_y + 56, 6, 18); c.fill()
    speed = 220; stopx = 640
    for i in range(5):
        x = stopx - (4 - i) * 140 - 300 * (1 - seg(lt, 0, tg))
        if lt > tg: x += 12 * math.sin((lt - tg) * 20) * math.exp(-(lt - tg) * 5) * (i == 4)
        crate(c, x, belt_y, 1.0)
    # the gate
    gx = 740
    c.set_source_rgba(*SAGE, 0.6); c.rectangle(gx - 10, 620, 20, 460); c.fill(); c.rectangle(gx + 150, 620, 20, 460); c.fill()
    hgt = 420 * shut
    rrect(c, gx + 10, 640, 140, max(4, hgt), 6); c.set_source_rgba(*RED, 0.85); c.fill()
    for k in range(int(hgt // 40)):
        c.set_source_rgba(*WINE, 1); c.rectangle(gx + 10, 650 + k * 40, 140, 8); c.fill()
    text(c, "CHINA", gx + 80, 600, 44, PAPER, 1)
    if lt > tg + 0.2: stamp(c, "BLOCKED", 520, 840, lt, tg + 0.2, RED, 64)
    k = eout(seg(lt, 0.0, 0.4))
    tag(c, "ADVANCED AI CHIPS + CHIP MACHINES", 540, 420, GOLD, k)
    k2 = eout(seg(lt, 0.6, 1.0))
    tag(c, "PASSED: HOUSE + SENATE", 540, 490, PAPER, k2)
    flash(c, lt, tg, RED, 0.15)


def s2(c, lt, d, g):
    stage(c, g, 0.3)
    th = d * 0.42
    chip(c, 540, 640, 0.95 - 0.25 * ease(seg(lt, th, th + 0.5)), 1.0, g * 1.5, 0, GOLD, "AI CHIP")
    if lt < th:
        k = eout(seg(lt, 0.2, 0.6)); tag(c, "THE BRAINS OF AI", 540, 380, GOLD, k)
    # money flowing back from buyers: coins stream into a revenue bar; the CHINA buyer goes dark and its stream stops
    if lt > th:
        k = eout(seg(lt, th, th + 0.4))
        buyers = [("USA", 230), ("EUROPE", 430), ("ASIA", 650), ("CHINA", 850)]
        off = ease(seg(lt, th + 0.8, th + 1.3))
        for i, (nm, x) in enumerate(buyers):
            dark = off if nm == "CHINA" else 0
            rrect(c, x - 85, 950, 170, 80, 16); c.set_source_rgba(*NIGHT, 0.95 * k); c.fill_preserve()
            c.set_source_rgba(*(RED if dark > 0.5 else SAGE), 0.8 * k); c.set_line_width(3); c.stroke()
            text(c, nm, x, 1002, 30, PAPER, k * (1 - 0.6 * dark), BODY, True, track=2)
            if dark < 0.9:
                for j in range(3):
                    u = ((lt * 1.2 + j / 3 + i * 0.13) % 1)
                    coin(c, lerp(x, 540, u), lerp(940, 800, u) - 60 * math.sin(math.pi * u), lt * 5 + j, 0.7, k * (1 - dark))
        # revenue meter on the right shrinks
        rv = 1 - 0.3 * off
        rrect(c, 120, 400, 400, 40, 20); c.set_source_rgba(*PAPER, 0.1 * k); c.fill()
        rrect(c, 120, 400, 400 * rv, 40, 20); c.set_source_rgba(*(lerp3(LIME, RED, off)), k); c.fill()
        text(c, "MONEY COMING IN", 120, 385, 26, SAGE, k, BODY, True, align="l", track=2)
        if off > 0: text(c, "LESS", 560, 432, 40, RED, off, align="l")


def s3(c, lt, d, g):
    stage(c, g, 0.35)
    # SELL orders cascade on a phone (left), then the three cards land on their words
    def scr(c, x, y, w, h, a):
        vgrad(c, x, y, w, h, hexc("#10121C"), hexc("#090A10"))
        text(c, "ORDERS", x + w / 2, y + 90, 28, SAGE, a, BODY, True, track=3)
        n = int(clamp(lt / 0.18, 0, 6))
        for j in range(n):
            yy = y + 130 + j * 62
            rrect(c, x + 24, yy, w - 48, 50, 14); c.set_source_rgba(*RED, (0.3 + 0.5 * (j == n - 1)) * a); c.fill()
            text(c, "SELL", x + w / 2, yy + 35, 28, PAPER, a, BODY, True, track=2)
    k = eout(seg(lt, 0, 0.3))
    phone(c, 230, 840, 260, k, scr, -0.06)
    tags = [("NVIDIA", "−4.6%", d * 0.2), ("AMD", "−5.8%", d * 0.55), ("BROADCOM", "−2.7%", d * 0.8)]
    for i, (nm, pc, t0) in enumerate(tags):
        if lt < t0: continue
        kk = back(seg(lt, t0, t0 + 0.35)); a = clamp(seg(lt, t0, t0 + 0.2))
        c.save(); c.translate(690, 560 + i * 230); c.scale(max(kk, 0.02), max(kk, 0.02))
        card(c, -200, -95, 400, 190, pc, nm, RED, a, 96, PAPER); c.restore()
    tag(c, "TUESDAY  ·  AT THE CLOSE", 540, 380, SAGE, k)


def s4(c, lt, d, g):
    stage(c, g, 0.35)
    # the S&P 500 is a long platform of company blocks; the NVIDIA block is the heavy one that tips it down
    tilt = 0.1 * ease(seg(lt, 0.4, 1.4)) + 0.008 * math.sin(g * 3)
    c.save(); c.translate(540, 860); c.rotate(tilt)
    rrect(c, -420, 0, 840, 26, 10); c.set_source_rgba(*SAGE, 0.7); c.fill()
    r = random.Random(2)
    for i in range(14):
        x = -400 + i * 58; h = r.uniform(40, 110)
        if i == 11: continue
        rrect(c, x, -h, 50, h, 6); c.set_source_rgba(*PAPER, 0.35); c.fill()
    rrect(c, -400 + 11 * 58 - 40, -230, 140, 230, 10); c.set_source_rgba(*RED, 0.9); c.fill()
    text(c, "NVIDIA", -400 + 11 * 58 + 30, -110, 30, PAPER, 1, BODY, True)
    c.restore()
    c.set_source_rgba(*BRONZE, 1); c.move_to(540, 890); c.line_to(500, 990); c.line_to(580, 990); c.close_path(); c.fill()
    text(c, "S&P 500", 540, 1060, 54, PAPER, 1)
    k = eout(seg(lt, 0.4, 0.8)); tag(c, "BIGGEST DRAG", 790, 560, RED, k)
    tn = d * 0.55
    if lt > tn:
        kk = back(seg(lt, tn, tn + 0.35)); a = clamp(seg(lt, tn, tn + 0.2))
        c.save(); c.translate(540, 450); c.scale(max(kk, 0.02) * 0.8, max(kk, 0.02) * 0.8)
        card(c, -240, -90, 480, 180, "−1.1%", "NASDAQ  ·  TUESDAY", RED, a, 100); c.restore()
    else:
        k2 = eout(seg(lt, 0.1, 0.5))
        c.save(); c.translate(540, 450); c.scale(0.8, 0.8); card(c, -240, -90, 480, 180, "−0.4%", "S&P 500  ·  TUESDAY", RED, k2, 100); c.restore()


def s5(c, lt, d, g):
    stage(c, g, 0.3)
    tn = d * 0.42
    def scr(c, x0, y0, w0, h0, a):
        sc = w0 / 470; c.save(); c.translate(x0, y0); c.scale(sc, sc); w = 470
        vgrad(c, 0, 0, w, h0 / sc, hexc("#10121C"), hexc("#090A10"))
        text(c, "MY PORTFOLIO", 40, 100, 28, SAGE, a, BODY, True, align="l", track=2)
        rows = [("INDEX FUND", "−0.4%", 0.0), ("NVIDIA", "", tn)]
        k1 = eout(seg(lt, 0.2, 0.6))
        rrect(c, 24, 150, w - 48, 120, 22); c.set_source_rgba(*PAPER, 0.07 * a * k1); c.fill()
        text(c, "S&P 500 FUND", 50, 200, 30, PAPER, a * k1, BODY, True, align="l")
        text(c, "−0.4%", w - 50, 200, 34, RED, a * k1, BODY, True, align="r")
        fv = 1000 - 4.2 * ease(seg(lt, 0.5, 1.6))
        text(c, f"$1,000 TO ${fv:,.0f}", 50, 250, 30, SAGE if fv > 999 else RED, a * k1, BODY, True, align="l")
        if lt > tn:
            k2 = eout(seg(lt, tn, tn + 0.4))
            v = 1000 - 46.2 * ease(seg(lt, tn + 0.6, tn + 2.4))
            rrect(c, 24, 300, w - 48, 380, 22); c.set_source_rgba(*PAPER, 0.07 * a * k2); c.fill()
            text(c, "NVIDIA", 50, 370, 32, PAPER, a * k2, BODY, True, align="l")
            text(c, "MONDAY  $1,000", 50, 420, 26, SAGE, a * k2, BODY, True, align="l")
            text(c, f"${v:,.0f}", w / 2, 560, 120, RED if v < 999 else PAPER, a * k2)
            text(c, "TUESDAY CLOSE", w / 2, 620, 26, SAGE, a * k2, BODY, True, track=2)
            drop_line(c, 50, 680, w - 100, 120, ease(seg(lt, tn + 0.4, tn + 2.4)), a * k2, RED, 8)
        c.restore()
    k = eout(seg(lt, 0, 0.4))
    phone(c, 540, 820 + 60 * (1 - k), 420, k, scr, 0.02 * math.sin(g * 2))
    if lt < tn:
        tag(c, "YOU FELT IT TOO", 540, 300, GOLD, eout(seg(lt, 0.3, 0.7)))


def s6(c, lt, d, g):
    stage(c, g, 0.3)
    # the gate again; from behind it a big red hand pushes back, the price line wobbles with a dashed path further down
    gx = 640
    c.set_source_rgba(*SAGE, 0.6); c.rectangle(gx - 10, 560, 20, 500); c.fill(); c.rectangle(gx + 250, 560, 20, 500); c.fill()
    rrect(c, gx + 10, 580, 240, 460, 6); c.set_source_rgba(*RED, 0.7); c.fill()
    for k in range(11): c.set_source_rgba(*WINE, 1); c.rectangle(gx + 10, 590 + k * 40, 240, 8); c.fill()
    text(c, "CHINA", gx + 130, 540, 44, PAPER, 1)
    _push = math.sin(math.pi * seg(lt, 0.3, 0.9)) * 30 + (12 * math.sin(lt * 14) if lt > 0.9 else 0) * clamp(seg(lt, 0.9, 1.2))
    stamp(c, "SLAMMED THE BILL", 560, 470, lt, 0.4, RED, 50)
    # chart on the left with a dashed 'what if' path
    x0, y0, w, h = 80, 820, 540, 300
    drop_line(c, x0, y0, w * 0.6, h * 0.6, 1.0, 1.0, RED, 3)
    tq = d * 0.45
    if lt > tq:
        k = ease(seg(lt, tq, d - 0.5))
        c.set_dash([14, 10]); c.set_source_rgba(*RED, 0.85); c.set_line_width(5)
        sx_, sy_ = x0 + w * 0.6, y0 + h * 0.6 * 0.95
        c.move_to(sx_, sy_); c.line_to(sx_ + w * 0.4 * k, sy_ + 160 * k); c.stroke(); c.set_dash([])
        kk = back(seg(lt, tq + 0.3, tq + 0.7)); tag(c, "IF CHINA HITS BACK?", 360, 1180, RED, clamp(kk))
    q = 0.5 + 0.5 * math.sin(g * 4)
    text(c, "?", gx + 130, 860, 220, PAPER, 0.25 + 0.2 * q)


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    room(c, g)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.2)
    person(c, 540, 1290, 1.2, {"phone": True, "arm_r": -0.35, "fore_r": 1.9, "arm_l": 0.12, "fore_l": -0.1,
                                "look": 0.5 * math.sin(g * 1.4), "blink": 1.0 if (g % 2.7) < 0.12 else 0, "smile": 0.3})
    c.restore()
    headline(c, "BUY THE DROP", "OR WAIT?", GOLD, lt)
    sel = int(g * 1.6) % 2
    for i, (nm, col) in enumerate((("BUY", LIME), ("WAIT", GOLD))):
        k = back(seg(lt, 0.4 + i * 0.25, 0.8 + i * 0.25)); a = clamp(seg(lt, 0.4 + i * 0.25, 0.6 + i * 0.25))
        if a <= 0: continue
        x = 300 + i * 480; on = (sel == i)
        c.save(); c.translate(x, 640); s_ = max(0.02, k) * (1.08 if on else 1.0); c.scale(s_, s_)
        glow(c, 0, 0, 220, col, (0.25 if on else 0.08) * a)
        rrect(c, -150, -60, 300, 120, 60); c.set_source_rgba(*col, (0.95 if on else 0.35) * a); c.fill()
        text(c, nm, 0, 24, 66, BASE if on else PAPER, a)
        c.restore()
    if lt > d - 2.6:
        k = back(seg(lt, d - 2.6, d - 2.1)); a = clamp(seg(lt, d - 2.6, d - 2.3))
        c.save(); c.translate(540, 1110); c.scale(max(k, 0.02), max(k, 0.02))
        glow(c, 0, 0, 360, GOLD, 0.15 * a)
        rrect(c, -300, -64, 600, 128, 64); c.set_source_rgba(*GOLD, a); c.fill()
        text(c, "COMMENT + SHARE", 0, 22, 60, BASE, a)
        c.restore()


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    out.append((starts[1] + durs[1] * 0.55, "stomp", -18))
    out.append((starts[3] + durs[3] * 0.2, "crash", -22))
    return out


EP = {"voice": "chipban2", "lines": LINES, "tempo": 1.1, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("vote", "nvidia", "china", "brains", "sold", "drag", "index", "slammed", "buy", "wait")}
