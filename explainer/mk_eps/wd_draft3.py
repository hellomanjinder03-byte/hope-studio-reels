"""World Decoded GLOBE sample: wd_draft rebuilt in the globe look (owner picked B, 19 Dec). Same voice files and facts."""
import math
from mk import *
from wdg import *

LINES = ["From today, America adds young men to its draft list automatically... about four million never signed up.",
         "Men from 18 to 25... citizens, even abroad, and immigrants in the US.",
         "Not on it? Women... and visa holders who keep their status.",
         "Before, men signed up themselves... skipping it could mean up to 5 years in prison.",
         "So is this a draft? No... that needs Congress and the president. The last draft ended in 1973.",
         "Save this, and send it to a guy who's 18 to 25."]

FAR = (10, 20, 470)          # Europe / Africa side, whole Earth
USA = (-97, 38, 1500, 540, 900)
USA2 = (-95, 37, 1700, 540, 920)


def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, USA, seg(lt, 0.2, 3.0))
    if G.R < 900: orbit(c, G, g, 0.2 * (1 - seg(lt, 1.5, 2.5)))
    earth(c, G, g, {"USA": ORANGE}, eout(seg(lt, 1.4, 2.4)))
    gheadline(c, "AMERICA'S DRAFT LIST", "IS NOW AUTOMATIC", ORANGE, lt)
    pin(c, G, -77, 38.9, "WASHINGTON DC", g, eout(seg(lt, 2.6, 3.1)))
    if lt > 3.4:
        k = back(seg(lt, 3.4, 3.9)); a = clamp(seg(lt, 3.4, 3.7))
        c.save(); c.translate(540, 1130); c.scale(max(k, 0.02), max(k, 0.02)); stat(c, 0, 0, "4,000,000", "NEVER SIGNED UP", a); c.restore()


def s1(c, lt, d, g):
    space(c, g)
    G = cam(USA, USA2, seg(lt, 0, d))
    earth(c, G, g, {"USA": ORANGE})
    gheadline(c, "WHO GETS", "ADDED", ORANGE, lt)
    k = eout(seg(lt, 0.2, 0.6)); glass(c, 300, 440, 480, 90, k); text(c, "MEN AGED 18 TO 25", 540, 500, 34, ICE, k, GH)
    for i in range(5):
        kk = eout(seg(lt, 0.4 + i * 0.08, 0.8 + i * 0.08))
        if kk > 0: person(c, 380 + i * 80, 1080 + 20 * (1 - kk), 0.42, {"top": hexc("#3A4658"), "smile": 0.2}, a=kk, rim=ORANGE)
    if lt > 2.0:
        great_arc(c, G, (2.3, 48.9), (-77, 38.9), seg(lt, 2.0, 3.2));
        if lt > 2.6: text(c, "EVEN ABROAD", 720, 640, 30, ORANGE, eout(seg(lt, 2.6, 3.0)), GH)
    if lt > 3.3: pin(c, G, -118.2, 34, "IMMIGRANTS IN THE US", g, eout(seg(lt, 3.3, 3.8)), side=1, dy=-120)


def s2(c, lt, d, g):
    space(c, g)
    G = cam(USA2, (-95, 37, 1650, 540, 920), seg(lt, 0, d)); earth(c, G, g, {"USA": ORANGE}, 0.35, dim=0.45)
    gheadline(c, "NOT ON", "THE LIST", ICE, lt)
    for i, (lab, sub) in enumerate((("WOMEN", "NOT ADDED"), ("VISA HOLDERS", "WHO KEEP THEIR STATUS"))):
        t0 = 0.3 + i * 0.9; k = back(seg(lt, t0, t0 + 0.45)); a = clamp(seg(lt, t0, t0 + 0.3))
        if a <= 0: continue
        c.save(); c.translate(540, 720 + i * 250); c.scale(max(k, 0.02), max(k, 0.02))
        glass(c, -380, -95, 760, 190, a, STEEL)
        text(c, lab, -330, 15, 66, ICE, a, GH, align="l"); text(c, sub, -330, 62, 24, STEEL, a, BODY, True, align="l", track=2)
        c.set_source_rgba(*ORANGE, a); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(278, -22); c.line_to(322, 22); c.move_to(322, -22); c.line_to(278, 22); c.stroke()
        c.restore()


def form(c, x, y, s, a, stamp=0.0, g=0):
    c.save(); c.translate(x, y + 10 * math.sin(g * 1.3)); c.rotate(-0.06 + 0.02 * math.sin(g)); c.scale(s, s)
    glow(c, 0, 0, 320, SKY, 0.15 * a)
    rrect(c, -170, -220, 340, 440, 12); c.set_source_rgba(*hexc("#EDF2F8"), a); c.fill()
    text(c, "SELECTIVE SERVICE", 0, -160, 28, SPACE, a, GH)
    text(c, "REGISTRATION", 0, -125, 22, STEEL, a, BODY, True, track=3)
    for i in range(6): c.set_source_rgba(*hexc("#B7C2D0"), a); c.rectangle(-130, -80 + i * 48, 260, 3); c.fill()
    c.set_source_rgba(*SPACE, a); c.set_line_width(3); c.move_to(-120, 160); c.curve_to(-60, 130, -20, 190, 40, 150); c.stroke()
    if stamp > 0:
        k = back(stamp); c.save(); c.translate(30, 30); c.rotate(-0.25); c.scale(max(k, 0.02), max(k, 0.02))
        rrect(c, -150, -46, 300, 92, 10); c.set_source_rgba(*ORANGE, a); c.set_line_width(7); c.stroke(); text(c, "AUTOMATIC", 0, 20, 50, ORANGE, a, GH); c.restore()
    c.restore()


def s3(c, lt, d, g):
    space(c, g); horizon(c, g, 0.9)
    gheadline(c, "WHAT", "CHANGED", ORANGE, lt)
    form(c, 540, 800, 1.2, eout(seg(lt, 0.1, 0.5)), seg(lt, d - 1.4, d - 0.9), g)
    if lt > 2.0:
        k = back(seg(lt, 2.0, 2.5)); a = clamp(seg(lt, 2.0, 2.3))
        c.save(); c.translate(540, 1150); c.scale(max(k, 0.02), max(k, 0.02)); stat(c, 0, 0, "UP TO 5 YEARS", "IN PRISON FOR SKIPPING IT", a, ORANGE, 680, 170, 70); c.restore()


def capitol(c, x, y, s, a, g):
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, -170, 360, SKY, 0.18 * a)
    c.set_source_rgba(*ICE, a); rrect(c, -220, -10, 440, 30, 4); c.fill()
    for i in range(9): c.rectangle(-200 + i * 48, -150, 18, 140); c.fill()
    c.rectangle(-230, -180, 460, 30); c.fill()
    c.move_to(-120, -180); c.curve_to(-120, -330, 120, -330, 120, -180); c.close_path(); c.fill()
    c.rectangle(-10, -360, 20, 50); c.fill()
    c.restore()


def s4(c, lt, d, g):
    space(c, g); horizon(c, g, 0.9)
    gheadline(c, "IS THIS", "A DRAFT?", ORANGE, lt)
    capitol(c, 540, 1110, 1.05, eout(seg(lt, 0.3, 0.8)), g)
    if lt > 0.9:
        k = back(seg(lt, 0.9, 1.4)); a = clamp(seg(lt, 0.9, 1.2))
        c.save(); c.translate(540, 470); c.rotate(-0.05); c.scale(max(k, 0.02), max(k, 0.02))
        rrect(c, -230, -64, 460, 128, 12); c.set_source_rgba(*ICE, a); c.set_line_width(8); c.stroke(); text(c, "NOT YET", 0, 30, 84, ICE, a, GH); c.restore()
    if lt > 2.0:
        k = eout(seg(lt, 2.0, 2.5)); glass(c, 230, 1160, 620, 80, k); text(c, "NEEDS CONGRESS + THE PRESIDENT", 540, 1212, 28, ICE, k, BODY, True, track=2)
    if lt > d - 2.4:
        k = eout(seg(lt, d - 2.4, d - 1.9)); text(c, "LAST DRAFT ENDED: 1973", 540, 640, 40, ORANGE, k, GH)


def s5(c, lt, d, g):
    space(c, g)
    G = cam(USA2, (-60, 30, 520), seg(lt, 0, d + 1)); orbit(c, G, g, 0.2); earth(c, G, g, {"USA": ORANGE}, 0.8)
    k = back(seg(lt, 0.2, 0.7)); a = clamp(seg(lt, 0.2, 0.5))
    c.save(); c.translate(540, 860); c.scale(max(k, 0.02), max(k, 0.02)); pill(c, "SAVE + SHARE", 0, 0, a); c.restore()
    text(c, "SEND IT TO A GUY WHO IS 18 TO 25", 540, 980, 28, ICE, a, BODY, True, track=2)


def sfx(starts, durs):
    return [(s - 0.2, "whoosh", -24) for s in starts[1:]]


EP = {"voice": "wd_draft_en", "lines": LINES, "tempo": 1.0, "lead": 0.2, "gap": 0.25, "tail": 0.9, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5], "music": "m01_tense_cinematic.mp3", "music_vol": 0.15, "sfx": sfx,
      "keys": ("america", "automatically", "four", "abroad", "immigrants", "women", "visa", "prison", "draft", "congress", "1973")}
