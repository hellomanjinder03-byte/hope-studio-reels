"""Remake of @pathlightvisuals DfOxfoKAFpC (8.7M views) "Same $10K. Two moves.": two stacked panels. Top: a man throws
his $10K at a car (CAR VALUE $10,000, he cheers), then every beat the car loses $500 (gas, insurance, repair...) and
fades, scratched, down to $5,000 while his head droops. Bottom: a man throws his $10K at a house (ASSET), its window
lights up and every beat it pays him +$1,000; coins stack beside him. At +$10,000 he throws the stack and the same car
appears parked next to his house; he cheers and the house keeps paying. End: BUY WHAT PAYS YOU / THEN BUY WHAT YOU WANT.
Our differences: no flag, teal for the asset, gold coins, our own cost list, closing words "THE CAR CAN WAIT."."""
import math
import numpy as np
import cairocffi as cairo
from ms import person, coin, glow, label, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text
import arena as A

T = 12.0
PX0, PX1 = 90, 930            # panels stay left of Instagram's right buttons
PCX = (PX0 + PX1) / 2
TOP = (420, 840)               # panel y ranges
BOT = (880, 1300)
TEAL = (0.3, 0.85, 0.78)
RED = (0.95, 0.32, 0.3)
THROW = (0.2, 1.4)
TICK0, DT, NT = 2.3, 0.6, 10   # value ticks
BUY = TICK0 + DT * NT + 0.2    # 8.5: he buys the car from the asset
COSTS = ["GAS", "INSURANCE", "REPAIR", "TIRES", "PARKING", "GAS", "INSURANCE", "REPAIR", "FINES", "TIRES"]
rnd = np.random.RandomState(4)
STARS = [(rnd.uniform(PX0 + 20, PX1 - 20), rnd.uniform(0, 1), rnd.uniform(1, 2.2), rnd.uniform(0, 6)) for _ in range(40)]


def ticks(t):
    return int(clamp((t - TICK0) / DT, 0, NT)) if t >= TICK0 else 0


def panel(c, y0, y1, tag, tagcol, t):
    A.rr(c, PX0, y0, PX1 - PX0, y1 - y0, 22); c.set_source_rgb(0.045, 0.05, 0.065); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, 0.1); c.set_line_width(2); c.stroke()
    for x, v, r, ph in STARS:
        c.set_source_rgba(1, 1, 1, 0.12 + 0.1 * math.sin(t * 1.5 + ph)); c.arc(x, y0 + 70 + v * (y1 - y0 - 170), r, 0, 2 * math.pi); c.fill()
    fy = y1 - 60
    c.set_source_rgba(1, 1, 1, 0.12); c.rectangle(PX0 + 20, fy, PX1 - PX0 - 40, 2); c.fill()
    font = A.font; font(c, 20, "bold"); e = c.text_extents(tag)
    A.rr(c, PX0 + 24, y0 + 22, e[4] + 36, 40, 20); c.set_source_rgba(*tagcol, 1); c.set_line_width(2.5); c.stroke()
    c.move_to(PX0 + 42, y0 + 49); c.set_source_rgba(*tagcol, 1); c.show_text(tag); c.new_path()
    return fy


def car(c, x, fy, s=1.0, a=1.0, dim=0.0, dmg=0, sparkle=0.0):
    col = (lerp(0.85, 0.5, dim), lerp(0.87, 0.5, dim), lerp(0.92, 0.55, dim))
    c.save(); c.translate(x, fy); c.scale(s, s)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    # body
    c.move_to(-130, -26); c.line_to(-128, -58); c.line_to(-70, -66); c.line_to(-40, -100); c.line_to(45, -100)
    c.line_to(80, -66); c.line_to(126, -60); c.line_to(132, -26); c.close_path()
    c.set_source_rgba(0.1, 0.11, 0.14, a); c.fill_preserve(); c.set_source_rgba(*col, a); c.set_line_width(4); c.stroke()
    # windows
    c.move_to(-58, -66); c.line_to(-36, -92); c.line_to(-2, -92); c.line_to(-2, -66); c.close_path()
    c.move_to(8, -66); c.line_to(8, -92); c.line_to(40, -92); c.line_to(66, -66); c.close_path()
    c.set_source_rgba(*col, 0.25 * a * (1 - dim)); c.fill_preserve(); c.set_source_rgba(*col, a); c.set_line_width(3); c.stroke()
    c.move_to(4, -62); c.line_to(4, -30); c.stroke()
    for wx in (-78, 82):
        c.arc(wx, -22, 24, 0, 2 * math.pi); c.set_source_rgba(0.06, 0.06, 0.08, a); c.fill_preserve()
        c.set_source_rgba(*col, a); c.set_line_width(4); c.stroke()
        c.arc(wx, -22, 9, 0, 2 * math.pi); c.stroke()
    c.set_source_rgba(1, 0.9, 0.55, a * (1 - dim)); A.rr(c, 118, -54, 12, 10, 3); c.fill()
    # scratches and dents
    c.set_source_rgba(*col, a * 0.9); c.set_line_width(3)
    marks = [(-30, -78, 10), (50, -46, 12), (-100, -44, 9), (20, -40, 8), (95, -46, 7)]
    for i, (mx, my, r) in enumerate(marks[:dmg]):
        c.move_to(mx - r, my - r * 0.7); c.line_to(mx + r, my + r * 0.7); c.move_to(mx + r, my - r * 0.7); c.line_to(mx - r, my + r * 0.7); c.stroke()
    c.restore()
    if sparkle > 0:
        for i in range(14):
            k = (sparkle * 1.4 + i / 14) % 1
            ang = i * 2.4
            px, py = x + math.cos(ang) * (40 + 110 * k) * s, fy - 50 * s + math.sin(ang) * (30 + 60 * k) * s
            c.set_source_rgba(*GOLD, (1 - k) * min(1, sparkle * 3) * (1 - clamp(sparkle - 0.6) * 2.5)); c.arc(px, py, 4, 0, 2 * math.pi); c.fill()


def exhaust(c, x, fy, t, a):
    for i in range(3):
        k = (t * 0.7 + i / 3) % 1
        c.set_source_rgba(0.6, 0.6, 0.65, a * 0.35 * (1 - k)); c.arc(x + 150 + 60 * k, fy - 26 - 20 * k, 10 + 18 * k, 0, 2 * math.pi); c.fill()


def house(c, x, fy, lit, t):
    w, h = 210, 150
    col = (0.62, 0.66, 0.75)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.rectangle(x - w / 2, fy - h, w, h); c.set_source_rgb(0.12, 0.14, 0.19); c.fill_preserve()
    c.set_source_rgb(*col); c.set_line_width(4); c.stroke()
    for i in range(1, 7):   # siding
        c.set_source_rgba(1, 1, 1, 0.05); c.rectangle(x - w / 2 + 3, fy - h + i * 21, w - 6, 2); c.fill()
    c.move_to(x - w / 2 - 22, fy - h + 4); c.line_to(x, fy - h - 105); c.line_to(x + w / 2 + 22, fy - h + 4); c.close_path()
    c.set_source_rgb(0.1, 0.12, 0.16); c.fill_preserve(); c.set_source_rgb(*col); c.set_line_width(4); c.stroke()
    c.rectangle(x + 48, fy - h - 82, 24, 44); c.set_source_rgb(0.1, 0.12, 0.16); c.fill_preserve(); c.set_source_rgb(*col); c.stroke()
    # door
    c.rectangle(x - 70, fy - 92, 44, 92); c.set_source_rgb(0.08, 0.09, 0.12); c.fill_preserve(); c.set_source_rgb(*col); c.set_line_width(3); c.stroke()
    c.arc(x - 34, fy - 46, 3, 0, 2 * math.pi); c.fill()
    # window
    wl = clamp(lit)
    if wl > 0:
        glow(c, x + 45, fy - 75, 120, (1, 0.8, 0.4), 0.35 * wl)
    c.rectangle(x + 10, fy - 108, 70, 62)
    c.set_source_rgb(lerp(0.08, 1.0, wl), lerp(0.09, 0.82, wl), lerp(0.12, 0.42, wl)); c.fill_preserve(); c.set_source_rgb(*col); c.set_line_width(3); c.stroke()
    c.move_to(x + 45, fy - 108); c.line_to(x + 45, fy - 46); c.move_to(x + 10, fy - 77); c.line_to(x + 80, fy - 77); c.stroke()


def stack(c, x, fy, n, a=1.0):
    for i in range(n):
        c.save(); c.translate(x, fy - 7 - i * 9); c.scale(1, 0.38)
        c.arc(0, 0, 22, 0, 2 * math.pi); c.set_source_rgba(0.62, 0.43, 0.06, a); c.fill()
        c.restore()
        c.save(); c.translate(x, fy - 10 - i * 9); c.scale(1, 0.38)
        c.arc(0, 0, 22, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.fill(); c.restore()


def throw_coins(c, x0, y0, x1, y1, t, t0, t1, left):
    for i in range(9):
        a = t0 + i * (t1 - t0 - 0.35) / 9; k = seg(t, a, a + 0.35)
        if 0 < k < 1:
            coin(c, lerp(x0, x1, k), lerp(y0, y1, k) - 90 * math.sin(math.pi * k), 11, 1, t * 9 + i)
    if t < t1:
        rest = int(10 * (1 - seg(t, t0, t1 - 0.3)) + 0.999)
        label(c, f"${rest}K", x0 + 58, y0 + 30, 24, GOLD)


def value_text(c, x, y, cap, val, col, a=1.0):
    label(c, cap, x, y, 18, GREY, a)
    text(c, val, x, y + 52, 50, col, a, "anton")


def draw(c, t):
    z = 1 + 0.025 * ease(seg(t, 0, T)) + 0.015 * ease(seg(t, BUY + 1.0, T))
    c.save(); c.translate(PCX, 860); c.scale(z, z); c.translate(-PCX, -860)
    _draw(c, t)
    c.restore()


def _draw(c, t):
    # headline
    fin = ease(seg(t, BUY + 1.2, BUY + 1.6))
    if fin < 1:
        a = 1 - fin
        A.font(c, 62, "anton"); w1 = c.text_extents("SAME $10K. ")[4]; w2 = c.text_extents("TWO CHOICES.")[4]
        x0 = PCX - (w1 + w2) / 2
        c.move_to(x0, 340); c.set_source_rgba(*WHITE, a); c.show_text("SAME $10K. ")
        k2 = ease(seg(t, 0.4, 0.9))
        c.move_to(x0 + w1, 340); c.set_source_rgba(*TEAL, a * k2); c.show_text("TWO CHOICES."); c.new_path()
    if fin > 0:
        text(c, "BUY WHAT PAYS YOU.", PCX, 318, 58, WHITE, fin, "anton")
        text(c, "THE CAR CAN WAIT.", PCX, 380, 40, TEAL, ease(seg(t, BUY + 1.5, BUY + 1.9)), "anton")
    n = ticks(t)
    # ---------------- top: buys the car
    fy = panel(c, *TOP, "BUYS THE CAR", WHITE, t)
    mx, cx = 250, 640
    hip = fy - 84 * 1.35
    arrived = ease(seg(t, 1.0, 1.4))
    dim = 0.65 * n / NT
    if t > 0.7:
        car(c, cx, fy, 1.15, a=lerp(0.25, 1, arrived), dim=dim, dmg=min(5, n // 2), sparkle=seg(t, 1.0, 2.0) if t < 2.0 else 0)
        exhaust(c, cx + 20, fy, t, 1 - dim)
    throw_coins(c, mx + 50, hip - 60, cx, fy - 60, t, *THROW, True)
    if t < THROW[1]:
        sw = math.sin(t * 16)
        P = {"armR": (1.5 + 0.25 * sw, -0.2), "armL": (-0.3, 0.3), "lean": 0.08}
    elif t < TICK0 + 0.3:
        b = math.sin((t - THROW[1]) * 9) * 0.15
        P = {"armL": (-2.35 + b, 0.35), "armR": (2.35 - b, -0.35), "legL": (0.2, 0), "legR": (-0.2, 0)}
    else:
        d = ease(seg(t, TICK0, BUY)); dd = d + 0.25 * ease(seg(t, BUY + 0.5, BUY + 1.5))
        P = {"armL": (-0.08, 0.05), "armR": (0.08, 0.05), "head": lerp(0.0, 0.75, dd) + 0.04 * math.sin(t * 2), "lean": lerp(0, 0.16, dd)}
    person(c, mx, hip, 1.35, P, WHITE, None, 1)
    if t > 1.2:
        k = eob(seg(t, 1.2, 1.5))
        val = 10000 - 500 * n
        col = WHITE if n == 0 else (lerp(1, RED[0], min(1, n / 3)), lerp(1, RED[1], min(1, n / 3)), lerp(1, RED[2], min(1, n / 3)))
        c.save(); c.translate(790, TOP[0] + 80); c.scale(k, k)
        value_text(c, 0, 0, "CAR VALUE", f"${val:,}", col)
        c.restore()
        if n > 0 and t < BUY:
            tk = seg(t, TICK0 + n * DT, TICK0 + n * DT + DT * 0.95)
            a = 1 - clamp((tk - 0.6) / 0.4)
            text(c, "-$500", 790, TOP[0] + 182 - 8 * eout(tk), 34, RED, a, "anton")
            label(c, COSTS[n - 1], 790, TOP[0] + 210 - 8 * eout(tk), 17, RED, a * 0.85)
    # ---------------- bottom: buys an asset
    fy = panel(c, *BOT, "BUYS AN ASSET", TEAL, t)
    c.save(); A.rr(c, PX0, BOT[0], PX1 - PX0, BOT[1] - BOT[0], 22); c.clip()
    hx = 520
    hip = fy - 84 * 1.35
    lit = seg(t, 1.1, 1.5)
    house(c, hx, fy, lit, t)
    if lit > 0:
        glow(c, hx, fy - 120, 260, TEAL, 0.10 * lit)
    throw_coins(c, mx + 50, hip - 60, hx - 40, fy - 120, t, *THROW, False)
    # income coins from the door to his stack
    sx = mx + 95
    late = int((t - BUY - 0.9) / 0.6) + 1 if t > BUY + 0.9 else 0
    inc = n + late
    held = n if t < BUY else 0
    for i in range(1, NT + 7):
        a0 = TICK0 + (i - 1) * DT if i <= NT else BUY + 0.9 + (i - NT - 1) * 0.6
        k = seg(t, a0 - 0.35, a0)
        if 0 < k < 1:
            coin(c, lerp(hx - 48, sx, k), lerp(fy - 60, fy - 30, k) - 70 * math.sin(math.pi * k), 12, 1, t * 8 + i)
    stack(c, sx, fy, held * 2)
    if t > BUY + 0.9:
        stack(c, sx, fy, late * 2)
    # he spends the pile on the car
    bk = seg(t, BUY, BUY + 0.5)
    if 0 < bk < 1:
        for i in range(10):
            k = clamp(bk * 1.6 - i * 0.06)
            if 0 < k < 1:
                coin(c, lerp(sx, 790, k), lerp(fy - 40 - i * 9, fy - 50, k) - 120 * math.sin(math.pi * k), 11, 1, t * 9 + i)
    if t > BUY + 0.3:
        car(c, 790, fy, 0.68, a=ease(seg(t, BUY + 0.3, BUY + 0.7)), sparkle=seg(t, BUY + 0.3, BUY + 1.6))
    if t < THROW[1]:
        sw = math.sin(t * 16 + 1)
        P = {"armR": (1.5 + 0.25 * sw, -0.2), "armL": (-0.3, 0.3), "lean": 0.08}
    elif t < BUY:
        P = {"armL": (-0.1, 0.1), "armR": (0.35 + 0.25 * math.sin(t * 3) ** 2, 0.4), "head": 0.08 * math.sin(t * 2)}
    elif t < BUY + 0.5:
        P = {"armR": (1.7, -0.2), "armL": (-0.3, 0.3), "lean": 0.1}
    else:
        b = math.sin((t - BUY) * 7) * 0.18
        P = {"armL": (-2.35 + b, 0.35), "armR": (2.35 - b, -0.35), "legL": (0.2, 0), "legR": (-0.2, 0), "head": -0.1}
        for i in range(6):
            k = ((t - BUY) * 0.9 + i / 6) % 1
            c.set_source_rgba(*TEAL, 0.8 * (1 - k)); c.arc(mx + math.cos(i * 1.05) * (60 + 40 * k), hip - 150 + math.sin(i * 1.05) * (40 + 30 * k), 4, 0, 2 * math.pi); c.fill()
    person(c, mx, hip, 1.35, P, WHITE, None, 1, glow=TEAL if t > BUY + 0.5 else None)
    if t > 1.3:
        k = eob(seg(t, 1.3, 1.6))
        c.save(); c.translate(790, BOT[0] + 80); c.scale(k, k)
        value_text(c, 0, 0, "IT PAYS YOU", f"+${inc * 1000:,}", TEAL)
        c.restore()
        A.rr(c, 740, BOT[0] + 150, 100, 36, 18); c.set_source_rgba(*TEAL, 0.9 * k); c.set_line_width(2.5); c.stroke()
        label(c, "ASSET", 790, BOT[0] + 175, 18, TEAL, k)
    c.restore()


EP = {"seconds": T, "draw": draw, "music": "m02_lofi_focus.mp3", "music_vol": 0.5, "mark": "",
      "sfx": [(0.25 + i * 0.12, "coin", 0.12) for i in range(9)] + [(1.05, "register", 0.35), (1.2, "whoosh", 0.25)]
             + [(TICK0 + i * DT, "coin", 0.2) for i in range(NT)]
             + [(BUY, "coins_pour", 0.35), (BUY + 0.35, "whoosh", 0.25), (BUY + 0.6, "register", 0.4), (BUY + 1.6, "sigh", 0.3)]
             + [(BUY + 0.9 + i * 0.6, "coin", 0.13) for i in range(5)]}
