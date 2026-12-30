"""WHAT IF the world stopped wanting the US dollar. Facts checked 31 Dec 2026:
IMF COFER: dollar 56.70% of allocated reserves in 2026Q2 (IMF data brief, 30 Sep 2026); 56.33% in 2026Q3, about 71% in 2000 (coferdata.com).
Euro 20.60% (IMF 2026Q2), renminbi about 2% (2.11% IMF Q2, 2.06% Q3). BIS Triennial Survey April 2025: dollar on one side of 89.2% of all FX trades.
UAE dirham pegged at 3.6725 per dollar since 1997. Consequences are said with 'could'. No real people, no logos."""
import math, random
from mk import *

LINES = ["What if the whole world stopped wanting the US dollar... starting tomorrow?",
         "Today, about 56 percent of central bank savings are dollars. In 2000, it was 71.",
         "And the dollar sits on one side of 89 percent of all currency trades.",
         "That demand is a superpower. It lets America borrow cheaply.",
         "Lose it, and America could pay more to borrow, and imports like phones could cost more.",
         "Earn in dirhams? They're tied to the dollar. A weaker dollar means your salary buys less abroad.",
         "But change is slow. The euro is second, with 21 percent. China's yuan? About 2.",
         "Is the dollar's crown slipping, or safe? Comment SAFE or SLIPPING, and share this with a friend."]

GREEN, GREEN_D = hexc("#7FA86A"), hexc("#3E5E34")


def cam(c, lt, d, z0=1.0, z1=1.07, cx=540, cy=900):
    k = ease(lt / max(d, 0.1)); z = lerp(z0, z1, k); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)


def room(c, g, dim=1.0):
    vgrad(c, 0, 0, W, H, lerp3(NIGHT, NAVY, 0.25), BASE)
    window(c, 120, 330, 840, 760, g, dim)
    floor(c, 1290)
    c.set_source_rgba(*BRONZE, 0.25 * dim); c.rectangle(0, 1270, W, 6); c.fill()


def dark(c, g, a=0.6):
    room(c, g, 0.45); c.set_source_rgba(*BASE, a); c.paint()


def bigbill(c, x, y, s, rot=0.0, a=1.0, sym="$"):
    """a large banknote: our own simple design, no real portrait"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    glow(c, 0, 0, 260, GOLD, 0.10 * a)
    rrect(c, -230, -100, 460, 200, 14); c.set_source_rgba(*GREEN, a); c.fill_preserve()
    c.set_source_rgba(*GREEN_D, a); c.set_line_width(5); c.stroke()
    rrect(c, -205, -78, 410, 156, 10); c.set_source_rgba(*GREEN_D, 0.7 * a); c.set_line_width(3); c.stroke()
    c.arc(0, 0, 58, 0, 6.2832); c.set_source_rgba(*hexc("#5C8450"), a); c.fill()
    c.arc(0, 0, 58, 0, 6.2832); c.set_source_rgba(*GREEN_D, a); c.set_line_width(3); c.stroke()
    text(c, sym, 0, 30, 84, hexc("#E9F2DC"), a)
    for sx in (-1, 1):
        text(c, "100", sx * 160, -40, 34, hexc("#E9F2DC"), a)
        text(c, "100", sx * 160, 66, 34, hexc("#E9F2DC"), a)
    c.restore()


def crown(c, x, y, s, rot=0.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    glow(c, 0, -20, 150, GOLD, 0.25 * a)
    c.move_to(-90, 40); c.line_to(-100, -50); c.line_to(-50, -5); c.line_to(0, -75); c.line_to(50, -5); c.line_to(100, -50); c.line_to(90, 40); c.close_path()
    c.set_source_rgba(*GOLD, a); c.fill_preserve(); c.set_source_rgba(*BRONZE, a); c.set_line_width(4); c.stroke()
    rrect(c, -92, 22, 184, 30, 6); c.set_source_rgba(*BRONZE, a); c.fill()
    for k, col in ((-50, RED), (0, LIME), (50, RED)):
        c.arc(k, 37, 8, 0, 6.2832); c.set_source_rgba(*col, a); c.fill()
    for px, py in ((-100, -50), (0, -75), (100, -50)):
        c.arc(px, py, 10, 0, 6.2832); c.set_source_rgba(*PAPER, a); c.fill()
    c.restore()


def pedestal(c, x, y, a=1.0):
    rrect(c, x - 170, y, 340, 40, 8); c.set_source_rgba(*BRONZE, a); c.fill()
    vgrad(c, x - 140, y + 40, 280, 1290 - y - 40, hexc("#3A3040"), hexc("#1B1822"), a, a)
    c.set_source_rgba(*GOLD, 0.35 * a); c.rectangle(x - 140, y + 40, 280, 4); c.fill()


def pop(c, lt, t0, x, y, s=1.0):
    """scale-in helper: returns (k, a) and translates/scales the context; caller restores"""
    k = back(seg(lt, t0, t0 + 0.45)); a = clamp(seg(lt, t0, t0 + 0.3))
    c.save(); c.translate(x, y); c.scale(max(k, 0.02) * s, max(k, 0.02) * s)
    return a


def pill(c, s, x, y, col, a=1.0, w=None, fg=BASE, size=56):
    font(c, HEAD, size); tw = c.text_extents(s)[4]; w = w or tw + 90
    glow(c, x, y, w * 0.6, col, 0.15 * a)
    rrect(c, x - w / 2, y - 60, w, 120, 60); c.set_source_rgba(*col, a); c.fill()
    text(c, s, x, y + 22, size, fg, a)


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: crown wobbles -> knocked off (punch + shake) -> demand meter crashes -> bills burst and rain
    tK = 0.75
    z = punch(lt, (tK, tK + 0.9, tK + 1.8), 0.07); sx, sy = shake(lt, tK, tK + 0.5, 14)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.08, 540, 1000)
    room(c, g)
    spotlight(c, 540, 0, 1290, 160, 600, g, 0.22)
    pedestal(c, 540, 1040)
    tilt = 0.05 * math.sin(lt * 14) * (1 - seg(lt, 0, tK)) + lerp(0, -0.22, ease(seg(lt, tK, tK + 0.5)))
    bigbill(c, 540, 900, 1.0, tilt)
    # crown: wobbles on top, then flies off and tumbles to the floor
    if lt < tK:
        crown(c, 540, 760 + 6 * math.sin(lt * 20), 0.9, 0.12 * math.sin(lt * 18))
    else:
        u = lt - tK
        cx_ = 540 + 380 * u; cy_ = 760 - 700 * u + 1100 * u * u
        if cy_ > 1250: cy_ = 1250 - 30 * abs(math.sin((u - 1.2) * 8)) * clamp(2 - u)
        crown(c, min(cx_, 860), cy_, 0.9, u * 7 if cy_ < 1240 else 2.6)
    # our guy reacts on the left
    shock = ease(seg(lt, tK, tK + 0.3))
    person(c, 200, 1290, 1.0, {"arm_r": lerp(-0.2, 2.2, shock), "fore_r": lerp(0.4, 0.9, shock), "arm_l": lerp(0.15, -2.2, shock), "fore_l": lerp(-0.2, -0.9, shock),
                                "look": 0.6, "smile": lerp(0.3, -0.6, shock), "blink": 1.0 if (g % 2.3) < 0.1 else 0})
    c.restore()
    burst(c, lt, tK + 0.05, 540, 900, 20, 5, "bill", spread=900, up=1200)
    rain(c, lt, tK + 1.0, 18, 9, "bill")
    c.restore()
    headline(c, "WHAT IF THE WORLD", "DUMPED THE DOLLAR?", RED, lt)
    # live demand meter crashing
    if lt > 0.3:
        a = pop(c, lt, 0.3, 700, 560, 0.8)
        v = 100 - 100 * ease(seg(lt, tK, d - 0.4))
        card(c, -230, -90, 460, 180, f"{v:.0f}%", "WORLD DEMAND FOR $", RED if v < 99 else LIME, a, 96)
        c.restore()
    flash(c, lt, tK, RED, 0.25)


def s1(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 900)
    dark(c, g, 0.55)
    c.restore()
    headline(c, "CENTRAL BANK", "SAVINGS", GOLD, lt, y=250)
    tag(c, "SHARE HELD IN DOLLARS", 540, 520, SAGE, eout(seg(lt, 0.2, 0.6)))
    tB = d * 0.5
    if lt < tB: pct = 56.0 * ease(seg(lt, 0.3, 1.5)); lab = "TODAY"
    else: pct = lerp(56.0, 71.0, ease(seg(lt, tB, tB + 0.9))); lab = "IN 2000"
    n_on = int(round(pct))
    x0, y0, cw, ch = 190, 560, 70, 52
    k_in = eout(seg(lt, 0.0, 0.5))
    rrect(c, x0 - 30, y0 - 30, 10 * cw + 40, 10 * ch + 40, 24); c.set_source_rgba(*NIGHT, 0.95 * k_in); c.fill_preserve()
    c.set_source_rgba(*BRONZE, 0.8 * k_in); c.set_line_width(4); c.stroke()
    for i in range(100):
        r_, q = divmod(i, 10); bx, by = x0 + q * cw, y0 + (9 - r_) * ch
        on = i < n_on
        rrect(c, bx, by, cw - 10, ch - 12, 6)
        c.set_source_rgba(*(GREEN if on else lerp3(SAGE, BASE, 0.6)), (0.95 if on else 0.5) * k_in); c.fill()
        if on and q == 0: pass
    text(c, f"{pct:.0f}%", 380, 1220, 120, GOLD, k_in)
    tag(c, lab, 700, 1195, GOLD if lab == "TODAY" else PAPER, k_in)


def s2(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 900)
    dark(c, g, 0.6)
    c.restore()
    headline(c, "EVERY CURRENCY", "TRADE", PAPER, lt, y=250)
    n = int(round(89.2 * ease(seg(lt, 0.3, d * 0.55))))
    r = random.Random(3)
    order = list(range(100)); r.shuffle(order)
    lit = set(order[:n])
    for i in range(100):
        r_, q = divmod(i, 10); x = 180 + q * 72; y = 560 + r_ * 56
        a = clamp(seg(lt, 0.05 + i * 0.004, 0.3 + i * 0.004))
        on = i in lit
        coin(c, x, y, 0.4 * math.sin(g * 2 + i) if on else 0.0, 0.85, a * (1.0 if on else 0.15))
        if on: text(c, "$", x, y + 9, 26, BASE, a)
    k = eout(seg(lt, 0.4, 0.8))
    text(c, f"{n}%", 540, 1215, 120, GOLD, k)
    tag(c, "HAVE THE DOLLAR ON ONE SIDE", 540, 510, SAGE, k)


def s3(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.02, 1.08, 540, 950)
    room(c, g, 0.5); c.set_source_rgba(*BASE, 0.35); c.paint()
    spotlight(c, 540, 0, 1290, 160, 520, g, 0.2)
    # coins fly in from the world into the US vault
    rrect(c, 380, 830, 320, 400, 26); c.set_source_rgba(*hexc("#2A2C34"), 1); c.fill()
    rrect(c, 380, 830, 320, 400, 26); c.set_source_rgba(*GOLD, 0.6); c.set_line_width(4); c.stroke()
    c.arc(540, 1020, 90, 0, 6.2832); c.set_source_rgba(*BRONZE, 1); c.set_line_width(10); c.stroke()
    for k in range(6):
        an = g * 1.5 + k * 1.047; c.move_to(540, 1020); c.line_to(540 + 80 * math.cos(an), 1020 + 80 * math.sin(an)); c.stroke()
    text(c, "AMERICA", 540, 900, 40, PAPER, 1, BODY, True, track=3)
    for i in range(10):
        u = ((lt * 0.9 + i * 0.1) % 1)
        sx_ = -60 if i % 2 else 1140; sy_ = 600 + (i % 5) * 70
        x = lerp(sx_, 540, ease(u)); y = lerp(sy_, 1000, ease(u)) - 160 * math.sin(math.pi * u)
        coin(c, x, y, u * 9, 0.9, clamp((1 - u) * 4))
    c.restore()
    headline(c, "DEMAND IS A", "SUPERPOWER", GOLD, lt, y=250)
    if lt > d * 0.45:
        a = pop(c, lt, d * 0.45, 540, 560, 0.85)
        rate = lerp(9.0, 4.0, ease(seg(lt, d * 0.45, d - 0.2)))
        card(c, -250, -90, 500, 180, "CHEAP", "COST TO BORROW", LIME, a, 100)
        c.restore()


def phonebox(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -110, -170, 220, 340, 20); c.set_source_rgba(*PAPER, 0.92 * a); c.fill()
    rrect(c, -70, -130, 140, 250, 18); c.set_source_rgba(*BASE, a); c.fill()
    rrect(c, -62, -122, 124, 234, 14); c.set_source_rgba(*NAVY, a); c.fill()
    glow(c, 0, -10, 90, GOLD, 0.3 * a)
    c.restore()


def s4(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 950)
    dark(c, g, 0.5)
    c.restore()
    headline(c, "LOSE IT, AND", "COSTS GO UP", RED, lt, y=250)
    # left: borrowing cost gauge climbing; right: an imported phone with a price tag climbing (example)
    k = eout(seg(lt, 0.2, 0.6))
    gx, gy, R = 300, 840, 170
    c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_sub_path(); c.arc(gx, gy, R, math.pi, 2 * math.pi); c.set_source_rgba(*SAGE, 0.25 * k); c.stroke()
    u = ease(seg(lt, 0.5, d * 0.55)) + 0.03 * math.sin(g * 9) * seg(lt, 0.5, 1.0)
    c.new_sub_path(); c.arc(gx, gy, R, math.pi, math.pi + math.pi * clamp(0.2 + 0.7 * u)); c.set_source_rgba(*lerp3(LIME, RED, clamp(u)), k); c.stroke()
    an = math.pi + math.pi * clamp(0.2 + 0.7 * u)
    c.set_source_rgba(*PAPER, k); c.set_line_width(8); c.move_to(gx, gy); c.line_to(gx + (R - 40) * math.cos(an), gy + (R - 40) * math.sin(an)); c.stroke()
    c.arc(gx, gy, 16, 0, 6.2832); c.fill()
    text(c, "COST TO BORROW", gx, gy + 70, 30, SAGE, k, BODY, True, track=2)
    text(c, "HIGHER" if u > 0.5 else "CHEAP", gx, gy + 140, 64, RED if u > 0.5 else LIME, k)
    # phone price tag
    ka = clamp(seg(lt, d * 0.45, d * 0.45 + 0.3))
    if ka > 0:
        bob = 8 * math.sin(g * 3)
        phonebox(c, 780, 860 + bob, 0.9, ka)
        price = 999 + 100 * ease(seg(lt, d * 0.55, d - 0.3))
        c.save(); c.translate(780, 1080 + bob); c.rotate(-0.08 + 0.04 * math.sin(g * 4))
        rrect(c, -120, -45, 240, 90, 14); c.set_source_rgba(*NIGHT, 0.95 * ka); c.fill_preserve(); c.set_source_rgba(*RED, ka); c.set_line_width(3); c.stroke()
        text(c, f"${price:,.0f}", 0, 22, 62, RED if price > 1000 else PAPER, ka)
        c.restore()
        text(c, "IMPORTED PHONE · EXAMPLE", 780, 1185, 24, SAGE, ka, BODY, True, track=1.5)


def s5(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 900)
    dark(c, g, 0.55)
    c.restore()
    headline(c, "EARN IN", "DIRHAMS?", GOLD, lt, y=250)
    k = eout(seg(lt, 0.1, 0.5))
    # two coins chained together: AED and USD move as one
    sway = 18 * math.sin(g * 2.2)
    for x, lab in ((330, "AED"), (750, "USD")):
        c.save(); c.translate(x, 700 + sway); c.scale(max(k, 0.02), max(k, 0.02))
        glow(c, 0, 0, 170, GOLD, 0.2)
        c.arc(0, 0, 120, 0, 6.2832); c.set_source_rgba(*BRONZE, 1); c.fill(); c.arc(0, -4, 112, 0, 6.2832); c.set_source_rgba(*GOLD, 1); c.fill()
        text(c, lab, 0, 22, 70, BASE, 1)
        c.restore()
    if k > 0:
        c.set_source_rgba(*PAPER, 0.8 * k); c.set_line_width(6)
        for i in range(5):
            cx_ = 470 + i * 35; c.save(); c.translate(cx_, 700 + sway); c.scale(1, 0.6); c.new_sub_path(); c.arc(0, 0, 20, 0, 6.2832); c.restore(); c.stroke()
    tag(c, "PEGGED: AED 3.6725 = $1", 540, 900, PAPER, clamp(seg(lt, 0.8, 1.2)))
    # shopping bag abroad shrinks as the dollar weakens
    t0 = d * 0.5
    ka = clamp(seg(lt, t0, t0 + 0.3))
    if ka > 0:
        s_ = lerp(1.0, 0.68, ease(seg(lt, t0 + 0.4, d - 0.3)))
        c.save(); c.translate(540, 1150); c.scale(s_, s_)
        rrect(c, -110, -120, 220, 220, 18); c.set_source_rgba(*BRONZE, ka); c.fill()
        c.set_source_rgba(*BRONZE, ka); c.set_line_width(12); c.new_sub_path(); c.arc(0, -120, 60, math.pi, 2 * math.pi); c.stroke()
        text(c, "ABROAD", 0, 10, 44, BASE, ka)
        c.restore()
        text(c, "SALARY BUYS LESS", 250, 1160, 30, RED, ka * clamp(seg(lt, t0 + 0.6, t0 + 0.9)), BODY, True)


def s6(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 900)
    dark(c, g, 0.6)
    c.restore()
    headline(c, "CHANGE IS", "SLOW", PAPER, lt, y=250)
    rows = [("DOLLAR", 56.3, GREEN, 0.3), ("EURO", 20.6, GOLD, d * 0.35), ("YUAN", 2.1, RED, d * 0.62)]
    for i, (nm, v, col, t0) in enumerate(rows):
        y = 620 + i * 200; a = clamp(seg(lt, t0, t0 + 0.3))
        if a <= 0: continue
        text(c, nm, 130, y, 52, PAPER, a, align="l")
        u = ease(seg(lt, t0 + 0.1, t0 + 1.1))
        L = 760 * v / 60 * u + 4 * math.sin(g * 3 + i)
        rrect(c, 130, y + 30, 760, 64, 32); c.set_source_rgba(*SAGE, 0.18 * a); c.fill()
        rrect(c, 130, y + 30, max(20, L), 64, 32); c.set_source_rgba(*col, a); c.fill()
        text(c, f"{round(v * u):.0f}%", min(130 + max(20, L) + 20, 860), y + 82, 50, col, a, align="l")
    tag(c, "SHARE OF CENTRAL BANK SAVINGS", 540, 520, SAGE, eout(seg(lt, 0.2, 0.6)))


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    room(c, g)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.2)
    pedestal(c, 540, 1040)
    bigbill(c, 540, 900, 1.0, 0.03 * math.sin(g * 2))
    crown(c, 540 + 30 * math.sin(g * 1.7), 760 + 8 * math.sin(g * 3.3), 0.9, 0.18 * math.sin(g * 1.7))
    c.restore()
    headline(c, "IS THE CROWN", "SLIPPING?", GOLD, lt)
    if lt > 0.9:
        a = pop(c, lt, 0.9, 310, 560, 0.75); pill(c, "SAFE", 0, 0, LIME, a, 300); c.restore()
    if lt > 1.3:
        a = pop(c, lt, 1.3, 770, 560, 0.75); pill(c, "SLIPPING", 0, 0, RED, a, 380); c.restore()
    if lt > 2.2:
        a = pop(c, lt, 2.2, 540, 1160, 1.0); pill(c, "COMMENT + SHARE", 0, 0, GOLD, a, 600, size=58); c.restore()


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    return out


EP = {"voice": "dollarcrown", "lines": LINES, "tempo": 1.05, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m06_news_pulse.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("dollar", "dollars", "superpower", "cheaply", "dirhams", "slow", "euro", "yuan", "crown", "safe", "slipping")}
