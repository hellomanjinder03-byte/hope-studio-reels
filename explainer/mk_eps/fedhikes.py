"""NEWS 30 Dec 2026: minutes of the Fed's December meeting: almost all participants see further rate increases as likely appropriate.
Sources same day: Reuters via KELO (30 Dec 5:01 AM, Howard Schneider): range 4.00 to 4.25% after a unanimous quarter point hike on 8 to 9 Dec,
officials split on two or three more increases, a couple open to bigger moves, core PCE 3.4% annual rate in November, next meeting 26 to 27 Jan.
Yahoo Finance (30 Dec 11:56 AM PST): dot plot two to three hikes in 2027, some saw merit in 50 bp. KFOX / Sinclair (30 Dec 2:17 PM): almost all
participants, September and December hikes, first meeting 26 to 27 Jan. Yahoo live (12:33 PM PST) and Swingfolio: S&P 500 closed down 0.84%
at 7,331.17. Fortune (9 Dec): hike to 4% to 4.25%. Card maths: 0.25% x $10,000 = $25 a year; x3 = $75. No real people, no logos."""
import math, random
from mk import *

LINES = ["America's central bank just warned: more rate hikes are coming in 2027.",
         "Notes from its December meeting came out Wednesday. Almost all members expect more increases.",
         "Its rate is already 4 to 4.25 percent. Most expect two or three more hikes.",
         "Why? Core prices are still rising 3.4 percent a year. The goal is 2.",
         "Each quarter point hike adds 25 dollars a year to every 10,000 dollars of card debt.",
         "Three hikes? 75 dollars more, same debt. Savers can earn a little more.",
         "Stocks slipped. The S&P 500 fell 0.8 percent. Next decision: January 27th.",
         "Debt or savings first in 2027? Comment DEBT or SAVE, and share this with a friend."]


def cam(c, lt, d, z0=1.0, z1=1.07, cx=540, cy=900):
    k = ease(lt / max(d, 0.1)); z = lerp(z0, z1, k); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)


def office(c, g, dim=1.0):
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 760, g, 0.6 * dim)
    c.set_source_rgba(*BASE, 0.3); c.paint()
    floor(c, 1290)


def dark(c, g, a=0.6):
    office(c, g, 0.6); c.set_source_rgba(*BASE, a); c.paint()


def pop(c, lt, t0, x, y, s=1.0):
    k = back(seg(lt, t0, t0 + 0.45)); a = clamp(seg(lt, t0, t0 + 0.3))
    c.save(); c.translate(x, y); c.scale(max(k, 0.02) * s, max(k, 0.02) * s)
    return a


def pill(c, s, x, y, col, a=1.0, w=None, fg=BASE, size=56):
    font(c, HEAD, size); tw = c.text_extents(s)[4]; w = w or tw + 90
    glow(c, x, y, w * 0.6, col, 0.15 * a)
    rrect(c, x - w / 2, y - 60, w, 120, 60); c.set_source_rgba(*col, a); c.fill()
    text(c, s, x, y + 22, size, fg, a)


def stamp(c, lt, t0, x, y, s, col=RED, rot=-0.12, size=64):
    if lt < t0: return
    k = seg(lt, t0, t0 + 0.18); sc = lerp(2.2, 1.0, eout(k)); a = clamp(k * 2)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    font(c, HEAD, size); tw = c.text_extents(s)[4]
    rrect(c, -tw / 2 - 30, -size * 0.8, tw + 60, size * 1.15, 12); c.set_source_rgba(*col, 0.12 * a); c.fill_preserve()
    c.set_source_rgba(*col, a); c.set_line_width(6); c.stroke()
    text(c, s, 0, size * 0.18, size, col, a)
    c.restore()


def stairs(c, x0, y0, n_solid, n_ghost, lt, t_ghost, step_w=170, step_h=90, a=1.0):
    """rate staircase: solid steps for hikes so far, dashed ghost steps for expected hikes"""
    for i in range(n_solid + n_ghost):
        x = x0 + i * step_w; top = y0 - (i + 1) * step_h
        ghost = i >= n_solid
        if ghost:
            ka = clamp(seg(lt, t_ghost + (i - n_solid) * 0.35, t_ghost + (i - n_solid) * 0.35 + 0.3))
            if ka <= 0: continue
            c.set_dash([14, 10]); rrect(c, x, top, step_w - 8, y0 - top, 10); c.set_source_rgba(*RED, 0.9 * a * ka); c.set_line_width(4); c.stroke(); c.set_dash([])
            text(c, "2027?", x + (step_w - 8) / 2, top + 50, 40, RED, a * ka)
        else:
            rrect(c, x, top, step_w - 8, y0 - top, 10); c.set_source_rgba(*lerp3(NAVY, SAGE, 0.2), a); c.fill()
            c.set_source_rgba(*GOLD, 0.6 * a); c.rectangle(x, top, step_w - 8, 5); c.fill()


def creditcard(c, x, y, s, rot=0.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    glow(c, 0, 0, 300, GOLD, 0.10 * a)
    rrect(c, -230, -140, 460, 280, 26)
    gr = cairo.LinearGradient(-230, -140, 230, 140); gr.add_color_stop_rgba(0, *NAVY, a); gr.add_color_stop_rgba(1, *hexc("#2E3C6E"), a)
    c.set_source(gr); c.fill()
    rrect(c, -230, -140, 460, 280, 26); c.set_source_rgba(*PAPER, 0.25 * a); c.set_line_width(2); c.stroke()
    rrect(c, 130, -118, 70, 50, 8); c.set_source_rgba(*GOLD, a); c.fill()
    text(c, "VARIABLE RATE", 0, 110, 22, SAGE, a, BODY, True, track=2)
    text(c, "CARD DEBT", -180, -95, 24, SAGE, a, BODY, True, align="l", track=2)
    c.restore()


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: rate dial needle kicks up three times with stamps, shake and red flash, calendar flips to 2027
    hits = (0.5, 1.1, 1.7)
    z = punch(lt, hits, 0.06); sx, sy = shake(lt, 0.5, 2.1, 12)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.08, 540, 950)
    office(c, g)
    spotlight(c, 540, 0, 1290, 160, 620, g, 0.2)
    c.restore()
    # big rate dial
    gx, gy, R = 540, 960, 260
    c.set_line_width(40); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_sub_path(); c.arc(gx, gy, R, math.pi, 2 * math.pi); c.set_source_rgba(*SAGE, 0.22); c.stroke()
    lvl = 0.35 + 0.15 * sum(eout(seg(lt, h, h + 0.25)) for h in hits) + 0.02 * math.sin(g * 11)
    an = math.pi + math.pi * clamp(lvl)
    c.new_sub_path(); c.arc(gx, gy, R, math.pi, an); c.set_source_rgba(*lerp3(GOLD, RED, clamp((lvl - 0.35) / 0.45)), 1); c.stroke()
    c.set_source_rgba(*PAPER, 1); c.set_line_width(12); c.move_to(gx, gy); c.line_to(gx + (R - 60) * math.cos(an), gy + (R - 60) * math.sin(an)); c.stroke()
    c.arc(gx, gy, 26, 0, 6.2832); c.fill()
    text(c, "INTEREST RATE", gx, gy + 90, 36, SAGE, 1, BODY, True, track=3)
    for i, h in enumerate(hits):
        stamp(c, lt, h, 220 + i * 320, 1150, "HIKE", RED, -0.12 + 0.1 * i, 60)
    c.restore()
    headline(c, "MORE RATE HIKES", "COMING IN 2027", RED, lt)
    # calendar page flips 2026 -> 2027
    if lt > 2.2:
        a = pop(c, lt, 2.2, 830, 560, 0.7)
        rrect(c, -130, -110, 260, 220, 20); c.set_source_rgba(*PAPER, a); c.fill()
        rrect(c, -130, -110, 260, 70, 20); c.set_source_rgba(*RED, a); c.fill()
        text(c, "NEXT YEAR", 0, -62, 30, PAPER, a, BODY, True, track=2)
        yr = "2027" if lt > 2.6 else "2026"
        text(c, yr, 0, 70, 96, BASE, a)
        c.restore()
    for h in hits: flash(c, lt, h, RED, 0.18)


def s1(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 900)
    dark(c, g, 0.45)
    c.restore()
    headline(c, "DECEMBER", "MEETING NOTES", GOLD, lt, y=250)
    k = eout(seg(lt, 0.1, 0.6)); y = 560 + 80 * (1 - k)
    c.save(); c.translate(540, y); c.rotate(-0.03 + 0.01 * math.sin(g * 1.5))
    rrect(c, -330, 0, 660, 620, 16); c.set_source_rgba(*PAPER, k); c.fill()
    text(c, "MINUTES", -280, 70, 44, BASE, k, align="l")
    text(c, "RELEASED WEDNESDAY · 30 DEC", -280, 110, 22, BRONZE, k, BODY, True, align="l", track=1.5)
    n = int(clamp((lt - 0.6) / 0.18, 0, 9))
    for i in range(9):
        if i >= n: break
        w_ = 560 - (i * 47) % 170
        c.set_source_rgba(*SAGE, 0.7 * k); c.rectangle(-280, 160 + i * 46, w_, 12); c.fill()
    hl = ease(seg(lt, d * 0.45, d * 0.45 + 0.6))
    if hl > 0:
        c.set_source_rgba(*GOLD, 0.45 * k); c.rectangle(-290, 345, 580 * hl, 70); c.fill()
        text(c, "ALMOST ALL MEMBERS:", -270, 375, 26, BASE, k * clamp(hl * 2), BODY, True, align="l")
        text(c, "MORE INCREASES LIKELY", -270, 405, 26, BASE, k * clamp(hl * 2), BODY, True, align="l")
    c.restore()
    stamp(c, lt, d - 1.4, 760, 1120, "MORE HIKES", RED, -0.15, 56)


def s2(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 900)
    dark(c, g, 0.55)
    c.restore()
    headline(c, "THE RATE IS", "4% TO 4.25%", GOLD, lt, y=250)
    k = eout(seg(lt, 0.2, 0.6))
    stairs(c, 90, 1180, 3, 3, lt, d * 0.5, 140, 95, k)
    # a little figure climbs the solid steps then looks up at the ghost steps
    u = ease(seg(lt, 0.4, d * 0.45))
    step = u * 3; sx_ = 90 + 70 + step * 140; sy_ = 1180 - math.ceil(max(step, 0.01)) * 95 - 14 * abs(math.sin(step * math.pi))
    person(c, min(sx_, 440), sy_, 0.42, {"look": 0.6, "arm_r": -0.4 + 0.4 * math.sin(g * 6), "arm_l": 0.4 - 0.4 * math.sin(g * 6), "smile": -0.2})
    tag(c, "NOW", 90 + 2 * 140 + 66, 1180 - 3 * 95 - 30, GOLD, k)
    if lt > d * 0.5:
        text(c, "TWO OR THREE MORE?", 540, 560, 56, RED, clamp(seg(lt, d * 0.5, d * 0.5 + 0.3)))


def s3(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 900)
    dark(c, g, 0.55)
    c.restore()
    headline(c, "WHY?", "PRICES", RED, lt, y=250)
    # two bars: core inflation 3.4 vs the 2 goal
    base_y = 1150; scale = 140
    k = eout(seg(lt, 0.2, 0.5))
    v = 3.4 * ease(seg(lt, 0.3, 1.6)) + 0.03 * math.sin(g * 6)
    for x, val, col, lab, a in ((350, v, RED, "CORE PRICES", k), (730, 2.0 * ease(seg(lt, d * 0.6, d * 0.6 + 0.6)), LIME, "THE GOAL", clamp(seg(lt, d * 0.6, d * 0.6 + 0.3)))):
        if a <= 0: continue
        h = val * scale
        rrect(c, x - 110, base_y - h, 220, h, 16); c.set_source_rgba(*col, a); c.fill()
        text(c, f"{val:.1f}%", x, base_y - h - 30, 80, col, a)
        text(c, lab, x, base_y + 60, 32, SAGE, a, BODY, True, track=2)
    c.set_source_rgba(*PAPER, 0.3); c.rectangle(180, base_y, 720, 4); c.fill()
    # goal line
    a = clamp(seg(lt, d * 0.6, d * 0.6 + 0.3))
    if a > 0:
        c.set_dash([16, 10]); c.set_source_rgba(*LIME, 0.8 * a); c.set_line_width(4); c.move_to(180, base_y - 2 * scale); c.line_to(900, base_y - 2 * scale); c.stroke(); c.set_dash([])


def s4(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 900)
    dark(c, g, 0.5)
    c.restore()
    headline(c, "ONE QUARTER", "POINT HIKE", GOLD, lt, y=250)
    k = eout(seg(lt, 0.1, 0.5))
    creditcard(c, 540, 760 + 40 * (1 - k), 1.0, -0.05 + 0.03 * math.sin(g * 1.8), k)
    debt = 10000
    text(c, f"${debt:,.0f}", 540, 790 + 40 * (1 - k), 96, PAPER, k)
    # a +$25 coin drops in on the payoff
    t0 = d * 0.55
    if lt > t0:
        u = lt - t0; y = min(1110, 900 + 900 * u * u)
        coin(c, 540, y, u * 8, 2.2, 1.0)
        a = pop(c, lt, t0 + 0.3, 540, 1180, 1.0)
        rrect(c, -260, -60, 520, 110, 26); c.set_source_rgba(*NIGHT, 0.95 * a); c.fill_preserve(); c.set_source_rgba(*RED, a); c.set_line_width(4); c.stroke()
        text(c, "+$25 A YEAR", 0, 20, 64, RED, a)
        c.restore()


def s5(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 900)
    dark(c, g, 0.55)
    c.restore()
    headline(c, "THREE HIKES?", "+$75 A YEAR", RED, lt, y=250)
    k = eout(seg(lt, 0.0, 0.4))
    creditcard(c, 330, 700, 0.6, -0.08 + 0.03 * math.sin(g * 2), k)
    text(c, "$10,000", 330, 718, 60, PAPER, k)
    total = 0
    for i in range(3):
        t0 = 0.4 + i * 0.5
        if lt < t0: continue
        total += 25
        a = clamp(seg(lt, t0, t0 + 0.2)); yy = 870 + i * 100 + 30 * (1 - eout(seg(lt, t0, t0 + 0.3)))
        rrect(c, 160, yy, 340, 80, 20); c.set_source_rgba(*WINE, 0.4 * a); c.fill()
        text(c, "+$25", 330, yy + 58, 54, RED, a)
    # savings jar on the right gains a little
    ta = d * 0.6; a = clamp(seg(lt, ta, ta + 0.3))
    if a > 0:
        lvl = lerp(0.3, 0.42, ease(seg(lt, ta + 0.3, d - 0.2)))
        jx, jy, jw, jh = 640, 760, 280, 380
        rrect(c, jx, jy, jw, jh, 40); c.set_source_rgba(*PAPER, 0.12 * a); c.fill()
        c.save(); rrect(c, jx, jy, jw, jh, 40); c.clip()
        c.set_source_rgba(*LIME, 0.85 * a); c.rectangle(jx, jy + jh * (1 - lvl) + 6 * math.sin(g * 4), jw, jh); c.fill(); c.restore()
        rrect(c, jx, jy, jw, jh, 40); c.set_source_rgba(*PAPER, 0.5 * a); c.set_line_width(4); c.stroke()
        text(c, "SAVINGS", jx + jw / 2, jy - 24, 36, LIME, a, BODY, True, track=2)
        text(c, "A LITTLE MORE", jx + jw / 2, jy + jh + 60, 30, LIME, a, BODY, True)
        coin(c, jx + jw / 2, jy - 120 + ((lt * 300) % 260), lt * 6, 0.9, a * 0.9)


def s6(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 900)
    dark(c, g, 0.5)
    c.restore()
    tag(c, "WEDNESDAY · 30 DEC · CLOSE", 540, 300, SAGE, eout(seg(lt, 0, 0.3)))
    a = pop(c, lt, 0.1, 540, 520, 1.0)
    card(c, -320, -130, 640, 260, "−0.84%", "S&P 500  ·  7,331", RED, a, 130)
    c.restore()
    # falling mini chart under the card
    k = ease(seg(lt, 0.3, d * 0.5))
    c.set_source_rgba(*RED, 0.9); c.set_line_width(6); c.set_line_join(cairo.LINE_JOIN_ROUND)
    r = random.Random(2); pts = []
    for i in range(40):
        u = i / 39
        if u > k: break
        pts.append((160 + u * 760, 720 + u * 120 + r.uniform(-18, 18)))
    if len(pts) > 1:
        c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.stroke()
    # next decision calendar
    t0 = d * 0.55
    if lt > t0:
        a = pop(c, lt, t0, 540, 1040, 1.0)
        rrect(c, -170, -150, 340, 290, 24); c.set_source_rgba(*PAPER, a); c.fill()
        rrect(c, -170, -150, 340, 80, 24); c.set_source_rgba(*RED, a); c.fill()
        text(c, "JANUARY", 0, -95, 40, PAPER, a)
        text(c, "27", 0, 85, 150, BASE, a)
        c.restore()
        tag(c, "NEXT DECISION", 540, 870, GOLD, a)


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    office(c, g)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.2)
    look = 0.8 * math.sin(g * 1.4)
    person(c, 540, 1290, 1.35, {"phone": True, "arm_r": -0.35, "fore_r": 1.9, "arm_l": 0.12, "fore_l": -0.1,
                                 "look": look, "blink": 1.0 if (g % 2.7) < 0.12 else 0, "smile": 0.4})
    c.restore()
    headline(c, "DEBT OR SAVINGS", "FIRST IN 2027?", GOLD, lt)
    if lt > 0.8:
        a = pop(c, lt, 0.8, 270, 620, 0.75); pill(c, "DEBT", 0, 0, RED, a, 300); c.restore()
    if lt > 1.2:
        a = pop(c, lt, 1.2, 810, 620, 0.75); pill(c, "SAVE", 0, 0, LIME, a, 300); c.restore()
    if lt > 2.2:
        a = pop(c, lt, 2.2, 540, 1110, 1.0); pill(c, "COMMENT + SHARE", 0, 0, GOLD, a, 600, size=58); c.restore()


def sfx(starts, durs):
    return [(s - 0.22, "whoosh", -24) for s in starts[1:]] + [(starts[4] + durs[4] * 0.55 + 0.25, "coin", -22)]


EP = {"voice": "fedhikes2", "lines": LINES, "tempo": 1.1, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.15, "sfx": sfx,
      "keys": ("hikes", "hike", "2027", "increases", "prices", "debt", "savers", "slipped", "save")}
