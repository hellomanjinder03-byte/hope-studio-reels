"""World Decoded 2.0 sample: remake of wd_draft (posted 18 Dec) in the new look, same voice files and facts."""
import math
from mk import *
from wdx import *

LINES = ["From today, America adds young men to its draft list automatically... about four million never signed up.",
         "Men from 18 to 25... citizens, even abroad, and immigrants in the US.",
         "Not on it? Women... and visa holders who keep their status.",
         "Before, men signed up themselves... skipping it could mean up to 5 years in prison.",
         "So is this a draft? No... that needs Congress and the president. The last draft ended in 1973.",
         "Save this, and send it to a guy who's 18 to 25."]

WORLDV = (-40, 30, 330)
USAV = (-97, 39, 64)
CITIES = [(-74, 40.7), (-118.2, 34), (-87.6, 41.9), (-95.4, 29.8), (-112, 33.4), (-77, 38.9), (-122.4, 37.8), (-80.2, 25.8), (-104.9, 39.7), (-122.3, 47.6)]


def usa(c, lt, d, g, v0, v1, u, hl=1.0, dim=1.0):
    V = lerp_view(v0, v1, u)
    basemap(c, V, g, dim)
    highlight(c, V, "USA", ALERT, hl, 12, math.sin(g * 3) * 0.5 + 0.5)
    city_lights(c, V, CITIES, g, hl)
    return V


def recruits(c, x, y, n, lt, t0, s=0.42, col=None):
    for i in range(n):
        k = eout(seg(lt, t0 + i * 0.08, t0 + 0.4 + i * 0.08))
        if k <= 0: continue
        person(c, x + (i - (n - 1) / 2) * 70, y + 20 * (1 - k), s, {"smile": 0.2, "look": 0.0, "top": col or HOOD}, a=k)


def s0(c, lt, d, g):
    usa(c, lt, d, g, WORLDV, USAV, seg(lt, 0.3, 2.6), hl=eout(seg(lt, 1.6, 2.4)))
    hud(c, eout(seg(lt, 0, 0.5)))
    headline(c, "AMERICA'S DRAFT LIST", "IS NOW AUTOMATIC", ALERT, lt, y=250)
    if lt > 3.4:
        k = back(seg(lt, 3.4, 3.9)); a = clamp(seg(lt, 3.4, 3.7))
        c.save(); c.translate(540, 1110); c.scale(max(k, 0.02), max(k, 0.02))
        card(c, -260, -90, 520, 180, "4,000,000", "NEVER SIGNED UP", ALERT, a, 96); c.restore()


def s1(c, lt, d, g):
    V = usa(c, lt, d, g, USAV, (-97, 37, 58), seg(lt, 0, d))
    hud(c)
    headline(c, "WHO GETS", "ADDED", TEAL, lt, y=250)
    mtag(c, "MEN AGED 18 TO 25", 540, 520, PAPER, eout(seg(lt, 0.3, 0.7)))
    recruits(c, 540, 1000, 5, lt, 0.3)
    if lt > 2.2:     # citizens abroad: arc in from Europe
        k = seg(lt, 2.2, 3.4); p1 = V.p(-77, 38.9); p0 = (1040, 560)
        arc_line(c, p0, p1, GOLD, k, g); mtag(c, "EVEN ABROAD", 860, 640, GOLD, clamp(k * 2), 22)
    if lt > 3.3:
        x, y = V.p(-118.2, 34); beacon(c, x, y, TEAL, g, eout(seg(lt, 3.3, 3.8)))
        mtag(c, "IMMIGRANTS IN THE US", 300, 1150, TEAL, eout(seg(lt, 3.4, 3.9)), 22)


def s2(c, lt, d, g):
    usa(c, lt, d, g, (-97, 37, 58), (-97, 37, 56), 1, hl=0.35, dim=0.5)
    c.set_source_rgba(*OCEAN, 0.55); c.paint(); hud(c)
    headline(c, "NOT ON", "THE LIST", PAPER, lt, y=250)
    for i, (lab, sub) in enumerate((("WOMEN", "NOT ADDED"), ("VISA HOLDERS", "WHO KEEP THEIR STATUS"))):
        t0 = 0.3 + i * 0.9; k = back(seg(lt, t0, t0 + 0.45)); a = clamp(seg(lt, t0, t0 + 0.3))
        if a <= 0: continue
        y = 700 + i * 260
        c.save(); c.translate(540, y); c.scale(max(k, 0.02), max(k, 0.02))
        rrect(c, -380, -100, 760, 200, 24); c.set_source_rgba(*NIGHT, 0.95 * a); c.fill_preserve(); c.set_source_rgba(*SAGE, 0.6 * a); c.set_line_width(3); c.stroke()
        text(c, lab, -330, 10, 72, PAPER, a, align="l"); text(c, sub, -330, 60, 26, SAGE, a, BODY, True, align="l", track=2)
        c.arc(300, 0, 44, 0, 2 * math.pi); c.set_source_rgba(*SAGE, 0.25 * a); c.fill()
        c.set_source_rgba(*PAPER, a); c.set_line_width(8); c.move_to(280, -20); c.line_to(320, 20); c.move_to(320, -20); c.line_to(280, 20); c.stroke()
        c.restore()


def form(c, x, y, s, a, stamp=0.0):
    c.save(); c.translate(x, y); c.rotate(-0.06); c.scale(s, s)
    rrect(c, -170, -220, 340, 440, 12); c.set_source_rgba(*hexc("#E9E4D4"), a); c.fill()
    text(c, "SELECTIVE SERVICE", 0, -160, 30, BASE, a, BODY, True, track=2)
    text(c, "REGISTRATION", 0, -125, 24, hexc("#6E6A60"), a, BODY, True, track=3)
    for i in range(6):
        c.set_source_rgba(*hexc("#B9B3A3"), a); c.rectangle(-130, -80 + i * 48, 260, 3); c.fill()
    c.set_source_rgba(*BASE, a); c.set_line_width(3); c.move_to(-120, 160); c.curve_to(-60, 130, -20, 190, 40, 150); c.stroke()
    if stamp > 0:
        k = back(stamp); c.save(); c.translate(40, 30); c.rotate(-0.25); c.scale(max(k, 0.02), max(k, 0.02))
        rrect(c, -150, -46, 300, 92, 10); c.set_source_rgba(*ALERT, 0.9 * a); c.set_line_width(7); c.stroke()
        text(c, "AUTOMATIC", 0, 20, 56, ALERT, a); c.restore()
    c.restore()


def s3(c, lt, d, g):
    vgrad(c, 0, 0, W, H, OCEAN2, OCEAN); hud(c)
    headline(c, "WHAT", "CHANGED", GOLD, lt, y=250)
    spotlight(c, 540, 0, 1240, 160, 640, g, 0.12, PAPER)
    form(c, 540, 820, 1.25, eout(seg(lt, 0.1, 0.5)), seg(lt, d - 1.4, d - 0.9))
    if lt > 2.0:
        k = back(seg(lt, 2.0, 2.5)); a = clamp(seg(lt, 2.0, 2.3))
        c.save(); c.translate(540, 1170); c.scale(max(k, 0.02), max(k, 0.02))
        card(c, -330, -70, 660, 140, "UP TO 5 YEARS", "IN PRISON FOR SKIPPING IT", ALERT, a, 70); c.restore()


def capitol(c, x, y, s, a):
    c.save(); c.translate(x, y); c.scale(s, s)
    col = PAPER
    c.set_source_rgba(*col, a); rrect(c, -220, -10, 440, 30, 4); c.fill()
    for i in range(9): c.rectangle(-200 + i * 48, -150, 18, 140); c.fill()
    c.rectangle(-230, -180, 460, 30); c.fill()
    c.move_to(-120, -180); c.curve_to(-120, -330, 120, -330, 120, -180); c.close_path(); c.fill()
    c.rectangle(-10, -360, 20, 50); c.fill()
    c.restore()
    glow(c, x, y - 150 * s, 300 * s, GOLD, 0.25 * a)


def s4(c, lt, d, g):
    vgrad(c, 0, 0, W, H, OCEAN2, OCEAN); hud(c)
    headline(c, "IS THIS", "A DRAFT?", ALERT, lt, y=250)
    spotlight(c, 540, 0, 1240, 160, 700, g, 0.14)
    capitol(c, 540, 1130, 1.1, eout(seg(lt, 0.3, 0.8)))
    if lt > 0.9:
        k = back(seg(lt, 0.9, 1.4)); a = clamp(seg(lt, 0.9, 1.2))
        c.save(); c.translate(540, 470); c.rotate(-0.05); c.scale(max(k, 0.02), max(k, 0.02))
        rrect(c, -230, -64, 460, 128, 12); c.set_source_rgba(*TEAL, a); c.set_line_width(8); c.stroke()
        text(c, "NOT YET", 0, 30, 90, TEAL, a); c.restore()
    if lt > 2.0: mtag(c, "NEEDS CONGRESS + THE PRESIDENT", 540, 1200, GOLD, eout(seg(lt, 2.0, 2.5)), 24)
    if lt > d - 2.4:
        k = eout(seg(lt, d - 2.4, d - 1.9)); mtag(c, "LAST DRAFT ENDED: 1973", 540, 640, PAPER, k, 26)


def s5(c, lt, d, g):
    usa(c, lt, d, g, USAV, (-97, 39, 70), seg(lt, 0, d), hl=0.6, dim=0.6)
    c.set_source_rgba(*OCEAN, 0.5); c.paint(); hud(c)
    k = back(seg(lt, 0.2, 0.7)); a = clamp(seg(lt, 0.2, 0.5))
    c.save(); c.translate(540, 820); c.scale(max(k, 0.02), max(k, 0.02)); glow(c, 0, 0, 380, TEAL, 0.18 * a)
    rrect(c, -280, -64, 560, 128, 64); c.set_source_rgba(*TEAL, a); c.fill(); text(c, "SAVE + SHARE", 0, 22, 60, BASE, a); c.restore()
    text(c, "SEND IT TO A GUY WHO IS 18 TO 25", 540, 940, 28, PAPER, a, BODY, True, track=2)


def sfx(starts, durs):
    return [(s - 0.2, "whoosh", -24) for s in starts[1:]]


EP = {"voice": "wd_draft_en", "lines": LINES, "tempo": 1.0, "lead": 0.2, "gap": 0.25, "tail": 0.9,
      "scenes": [s0, s1, s2, s3, s4, s5], "music": "m01_tense_cinematic.mp3", "music_vol": 0.15, "sfx": sfx,
      "keys": ("america", "automatically", "four", "abroad", "immigrants", "women", "visa", "prison", "draft", "congress", "1973")}
