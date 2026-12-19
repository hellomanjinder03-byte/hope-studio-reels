"""World Decoded (GLOBE look): Trump says US troops could leave South Korea, 18 Dec 2026 (Mar-a-Lago, with President Lee).
Sources (19 Dec 2026): Al Jazeera (AP, Reuters), The Korea Times (Bahk Eun-ji). Facts: about 28,500 US troops, there since the
1950-53 war; $90bn US trade deficit; Seoul pays 1.52 trillion won (about $1.1bn) this year; quote "Hopefully we can work something
out. And if we can't, we'll have to leave."; defence policy law restricts troop cuts (Congress); Lee: more defence spending."""
import math, random
from mk import *
from wdg import *

LINES = ["Trump just said twenty eight thousand five hundred American troops could leave South Korea.",
         "He said it on Friday, next to South Korea's president, Lee Jae Myung, at his Florida home.",
         "Those troops have been there since the Korean War in the 1950s... right next to North Korea.",
         "His complaint? A ninety billion dollar trade deficit. America buys that much more from South Korea than it sells there.",
         "Seoul is paying about one point one billion dollars this year toward the troops. Trump says... if we can't work something out, we'll have to leave.",
         "Can he? A US law limits troop cuts, so big changes may need Congress. And Lee says South Korea will spend more on its own defence.",
         "Save this, and send it to a friend who follows world news."]

FAR = (-40, 30, 470)
KOR1 = (127.6, 36.4, 4300, 540, 820)
KOR2 = (127.2, 37.6, 5200, 540, 760)
KOR3 = (127.4, 37.4, 6000, 540, 900)
SEOUL = (126.98, 37.57)
DMZ = [(126.1, 37.72), (126.55, 37.8), (126.75, 37.95), (127.1, 38.2), (127.6, 38.3), (128.1, 38.33), (128.35, 38.6)]
PRKC = hexc("#56616F")
OLIVE = hexc("#9FB0A0")


def topfade(c, h=470, a=1.0):
    gr = cairo.LinearGradient(0, 0, 0, h); gr.add_color_stop_rgba(0, *SPACE, a); gr.add_color_stop_rgba(0.6, *SPACE, a * 0.7); gr.add_color_stop_rgba(1, *SPACE, 0)
    c.set_source(gr); c.rectangle(0, 0, W, h); c.fill()


def hl(c, l1, l2, col2, t, y=240, maxw=900):
    k1, k2 = eout(seg(t, 0.0, 0.45)), eout(seg(t, 0.12, 0.6))
    for s_, sz, yy, col, k in ((l1, 74, y, ICE, k1), (l2, 80, y + 92, col2, k2)):
        if not s_: continue
        font(c, GH, sz); w_ = c.text_extents(s_)[4]; sz = min(sz, sz * maxw / max(1, w_))
        text(c, s_, W / 2, yy + 24 * (1 - k), sz, col, k, GH)


def label_at(c, G, lon, lat, s, a, col=ICE, size=34):
    x, y, z = G.p(lon, lat)
    if z > 0 and a > 0: text(c, s, x, y, size, col, a, GH)


def soldier(c, x, y, s, a=1.0, g=0.0, walk=0.0, col=OLIVE):
    """side on soldier silhouette, facing right; walk>0 swings the legs"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    sw = math.sin(g * 9 + x * 0.05) * 0.45 * walk
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*col, a)
    c.set_line_width(13)
    for k in (sw, -sw):
        c.move_to(0, -40); c.line_to(22 * math.sin(k), -40 + 40 * math.cos(k)); c.stroke()
    rrect(c, -15, -100, 30, 64, 10); c.fill()                       # body
    rrect(c, -28, -96, 16, 40, 6); c.set_source_rgba(*lerp3(col, SPACE, 0.35), a); c.fill()   # backpack
    c.set_source_rgba(*col, a); c.arc(2, -116, 14, 0, 6.2832); c.fill()   # head
    c.arc(0, -120, 18, math.pi, 2 * math.pi); c.fill(); c.rectangle(-20, -122, 42, 5); c.fill()  # helmet
    c.set_source_rgba(*STEEL, a); c.set_line_width(5); c.move_to(-6, -60); c.line_to(34, -92); c.stroke()  # rifle
    c.restore()


def flag_us(c, x, y, w, a):
    h = w * 0.55
    for i in range(7):
        c.rectangle(x, y + i * h / 7, w, h / 14); c.set_source_rgba(*hexc("#C8343F"), a); c.fill()
        c.rectangle(x, y + i * h / 7 + h / 14, w, h / 14); c.set_source_rgba(*ICE, a); c.fill()
    c.rectangle(x, y, w * 0.42, h * 0.54); c.set_source_rgba(*hexc("#2A3F7A"), a); c.fill()


def flag_kr(c, x, y, w, a):
    h = w * 0.66
    c.rectangle(x, y, w, h); c.set_source_rgba(*ICE, a); c.fill()
    cx, cy, r = x + w / 2, y + h / 2, h * 0.26
    c.arc(cx, cy, r, math.pi, 2 * math.pi); c.set_source_rgba(*hexc("#CD2E3A"), a); c.fill()
    c.arc(cx, cy, r, 0, math.pi); c.set_source_rgba(*hexc("#0047A0"), a); c.fill()
    c.set_source_rgba(*SPACE, a); c.set_line_width(3)
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        for k in range(3): c.move_to(cx + dx * (w * 0.33 + k * 7) - 8, cy + dy * (h * 0.3)); c.line_to(cx + dx * (w * 0.33 + k * 7) + 8, cy + dy * (h * 0.38)); c.stroke()


def crate(c, x, y, s, a, col):
    rrect(c, x - 34 * s, y - 50 * s, 68 * s, 50 * s, 6 * s); c.set_source_rgba(*col, a); c.fill()
    c.set_source_rgba(*SPACE, 0.5 * a); c.set_line_width(2)
    c.move_to(x - 34 * s, y - 25 * s); c.line_to(x + 34 * s, y - 25 * s); c.stroke()


def capitol(c, x, y, s, a, g):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, -170, 360, SKY, 0.18 * a)
    c.set_source_rgba(*ICE, a); rrect(c, -220, -10, 440, 30, 4); c.fill()
    for i in range(9): c.rectangle(-200 + i * 48, -150, 18, 140); c.fill()
    c.rectangle(-230, -180, 460, 30); c.fill()
    c.move_to(-120, -180); c.curve_to(-120, -330, 120, -330, 120, -180); c.close_path(); c.fill()
    c.rectangle(-10, -360, 20, 50); c.fill()
    c.restore()


def pop(c, x, y, lt, t0, fn):
    k = back(seg(lt, t0, t0 + 0.45)); a = clamp(seg(lt, t0, t0 + 0.3))
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(max(k, 0.02), max(k, 0.02)); fn(a); c.restore()


# ---------- scenes ----------
def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, KOR1, seg(lt, 0.0, 3.0))
    if G.R < 900: orbit(c, G, g, 0.22 * (1 - seg(lt, 1.4, 2.4)))
    earth(c, G, g, {"KOR": ORANGE, "PRK": PRKC}, 0.6 + 0.4 * eout(seg(lt, 1.2, 2.2)))
    topfade(c, 420, 0.8)
    hl(c, "28,500 US TROOPS", "COULD LEAVE", ORANGE, lt + 0.7)
    if lt > 2.3: label_at(c, G, 128.3, 36.2, "SOUTH KOREA", eout(seg(lt, 2.3, 2.8)), SPACE, 40)
    if lt > 2.7: pin(c, G, *SEOUL, "SEOUL", g, eout(seg(lt, 2.7, 3.2)), side=-1, dy=-120)
    # a row of soldiers marches toward the exit (right) once the globe lands
    if lt > 2.9:
        for j in range(6):
            t0 = 2.9 + j * 0.08; a = eout(seg(lt, t0, t0 + 0.3))
            x = 150 + j * 110 + 70 * max(0, lt - 3.3)
            a *= 1 - seg(x, 780, 900)
            soldier(c, x, 1200, 0.9, a, g, 1.0 if lt > 3.3 else 0.0)


def s1(c, lt, d, g):
    space(c, g); horizon(c, g, 0.85, -81, 27)
    hl(c, "SAID ON FRIDAY", "IN FLORIDA", ORANGE, lt)
    pop(c, 540, 470, lt, 0.3, lambda a: (glass(c, -260, -42, 520, 84, a), text(c, "MAR A LAGO, FLORIDA", 0, 12, 30, ICE, a, BODY, True, track=2)))
    # two leaders at a table, our own generic figures with name tags
    for i, (xx, nm, sub, fl) in enumerate(((320, "TRUMP", "US PRESIDENT", flag_us), (760, "LEE JAE MYUNG", "SOUTH KOREA'S PRESIDENT", flag_kr))):
        t0 = 0.6 + i * 0.5; a = eout(seg(lt, t0, t0 + 0.4))
        if a <= 0: continue
        person(c, xx, 1110 + 30 * (1 - a), 0.9, {"top": hexc("#26303F"), "smile": 0.15}, a=a, rim=ORANGE if i else SKY)
        fx = 470 + i * 140; c.set_source_rgba(*STEEL, a); c.rectangle(fx - 4, 800, 5, 160); c.fill()
        fl(c, fx, 800 + 3 * math.sin(g * 2 + i), 90, a)
        k = eout(seg(lt, t0 + 0.3, t0 + 0.7)); glass(c, xx - 190, 1090, 380, 104, k, ORANGE if i else STEEL)
        text(c, nm, xx, 1138, 34 if i else 40, ICE, k, GH); text(c, sub, xx, 1172, 20, ICE, 0.8 * k, BODY, True, track=2)
    ka = eout(seg(lt, 0.4, 0.8)); rrect(c, 200, 960, 680, 26, 8); c.set_source_rgba(*hexc("#4A5A6E"), ka); c.fill()
    c.rectangle(230, 986, 620, 100); c.set_source_rgba(*hexc("#222C3A"), ka); c.fill()


def s2(c, lt, d, g):
    space(c, g)
    G = cam(KOR1, KOR2, seg(lt, 0.0, d))
    earth(c, G, g, {"KOR": ORANGE, "PRK": PRKC}); topfade(c)
    hl(c, "THERE SINCE", "THE 1950s", ORANGE, lt)
    rnd = random.Random(3)
    for j in range(9):     # bases light up as soldier pins
        lo, la = rnd.uniform(126.8, 128.9), rnd.uniform(35.2, 37.6); t0 = 0.6 + j * 0.14
        x, y, z = G.p(lo, la); k = back(seg(lt, t0, t0 + 0.3))
        if lt > t0 and z > 0:
            glow(c, x, y, 34, ICE, 0.35); soldier(c, x - 4, y + 22, 0.42 * max(k, 0.02), 1.0, g, 0.0, ICE)
    if lt > 2.6:
        k = eout(seg(lt, 2.6, 3.2))
        x0 = None
        c.set_source_rgba(*ICE, k); c.set_line_width(5); c.set_dash([16, 10], -g * 30)
        for i, p in enumerate(DMZ):
            x, y, z = G.p(*p); (c.move_to if i == 0 else c.line_to)(x, y)
        c.stroke(); c.set_dash([])
        label_at(c, G, 126.9, 39.3, "NORTH KOREA", k, ICE, 44)
        x, y, _ = G.p(127.3, 38.05)
        text(c, "BORDER", 300, y - 30, 30, ICE, k, BODY, True, track=3)
    if lt > 1.4:
        pop(c, 540, 1130, lt, 1.4, lambda a: stat(c, 0, 0, "1950 TO 1953", "THE KOREAN WAR", a, ORANGE, 600, 160, 70))


def s3(c, lt, d, g):
    space(c, g); horizon(c, g, 0.8, 140, 30)
    hl(c, "HIS COMPLAINT", "TRADE DEFICIT", ORANGE, lt)
    # a see-saw: what America buys from Korea (left, heavy) vs what it sells there (right, light)
    tilt = -0.16 * ease(seg(lt, 1.0, 2.4)) + 0.01 * math.sin(g * 2)
    cx, cy = 540, 860; a0 = eout(seg(lt, 0.2, 0.6))
    c.move_to(cx - 50, cy + 120); c.line_to(cx + 50, cy + 120); c.line_to(cx, cy); c.close_path(); c.set_source_rgba(*STEEL, a0); c.fill()
    c.save(); c.translate(cx, cy); c.rotate(tilt)
    rrect(c, -380, -14, 760, 20, 8); c.set_source_rgba(*ICE, a0); c.fill()
    nL = int(clamp(seg(lt, 0.5, 2.2)) * 9)
    for k in range(nL):
        crate(c, -320 + (k % 3) * 72, -14 - (k // 3) * 52, 1.0, a0, ORANGE)
    for k in range(int(clamp(seg(lt, 0.8, 1.2)) * 2)):
        crate(c, 250 + k * 72, -14, 1.0, a0, SKY)
    text(c, "US BUYS", -250, -200, 34, ORANGE, eout(seg(lt, 0.8, 1.2)), GH)
    text(c, "US SELLS", 286, -90, 34, SKY, eout(seg(lt, 1.0, 1.4)), GH)
    c.restore()
    if lt > 2.6:
        pop(c, 540, 1150, lt, 2.6, lambda a: stat(c, 0, 0, "$90 BILLION", "US TRADE DEFICIT WITH SOUTH KOREA", a, ORANGE, 700, 150, 74))


def s4(c, lt, d, g):
    space(c, g); horizon(c, g, 0.75, 127, 20)
    hl(c, "WHO PAYS", "FOR THE TROOPS?", ORANGE, lt)
    v = 1.1 * eout(seg(lt, 0.6, 2.6))
    pop(c, 540, 580, lt, 0.4, lambda a: stat(c, 0, 0, f"${v:.1f} BILLION", "SEOUL PAYS THIS YEAR", a, ORANGE, 700, 190, 96))
    for j in range(7):   # bills drift down into the stat
        u = ((g * 0.5 + j / 7) % 1)
        if 0.4 < lt < 3.2:
            x = 240 + j * 100; y = 380 + 120 * u
            c.save(); c.translate(x, y); c.rotate(0.4 * math.sin(g * 2 + j)); rrect(c, -26, -14, 52, 28, 4)
            c.set_source_rgba(*hexc("#9FD8A8"), 0.6 * (1 - u) * clamp(seg(lt, 0.4, 0.8)) * (1 - seg(lt, 2.8, 3.2))); c.fill(); c.restore()
    t0 = d - 3.4
    if lt > t0:
        k = eout(seg(lt, t0, t0 + 0.4)); glass(c, 120, 760, 840, 200, k, ORANGE)
        text(c, "\u201cIF WE CAN'T WORK SOMETHING OUT,", 540, 830, 34, ICE, k, GH)
        text(c, "WE'LL HAVE TO LEAVE\u201d", 540, 890, 50, ORANGE, eout(seg(lt, t0 + 1.0, t0 + 1.5)), GH)
        text(c, "TRUMP, 18 DEC", 540, 936, 22, STEEL, k, BODY, True, track=3)
    for j in range(6):   # the troops stand by, then march off on "leave"
        a = eout(seg(lt, 0.8 + j * 0.08, 1.1 + j * 0.08)); go = lt - (t0 + 1.4)
        x = 170 + j * 100 + 85 * max(0, go)
        a *= 1 - seg(x, 760, 900)
        soldier(c, x, 1190, 0.85, a, g, 1.0 if go > 0 else 0.0)


def s5(c, lt, d, g):
    space(c, g); horizon(c, g, 0.8, -77, 30)
    hl(c, "CAN HE", "JUST DO IT?", ORANGE, lt)
    capitol(c, 540, 820, 0.85, eout(seg(lt, 0.2, 0.7)) * (1 - 0.6 * seg(lt, 4.0, 4.6)), g)
    for i, (who, what, t0, col) in enumerate((("US LAW", "LIMITS TROOP CUTS, MAY NEED CONGRESS", 0.9, STEEL),
                                             ("SOUTH KOREA", "WILL SPEND MORE ON ITS OWN DEFENCE", d - 3.2, ORANGE))):
        def card(a, who=who, what=what, col=col, i=i):
            glass(c, -400, -78, 800, 156, a, col)
            text(c, who, 0, 4, 58, ICE, a, GH); text(c, what, 0, 50, 24, ORANGE if i else ICE, a, BODY, True, track=2)
        pop(c, 540, 960 + i * 180, lt, t0, card)
    if lt > d - 3.2:
        pop(c, 840, 1080, lt, d - 2.9, lambda a: flag_kr(c, -40, -26, 80, a))


def s6(c, lt, d, g):
    space(c, g)
    G = cam(KOR2, (150, 30, 520), seg(lt, 0, d + 0.9)); orbit(c, G, g, 0.2 * seg(lt, 1, 2)); earth(c, G, g, {"KOR": ORANGE, "PRK": PRKC}, 0.9)
    pop(c, 540, 1110, lt, 0.2, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))
    text(c, "SEND IT TO A FRIEND WHO FOLLOWS WORLD NEWS", 540, 1215, 26, ICE, clamp(seg(lt, 0.3, 0.6)), BODY, True, track=2)


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -24) for s in starts[1:]]
    return fx


EP = {"voice": "wd_ustroops_en", "lines": LINES, "tempo": 1.1, "lead": 0.2, "gap": 0.25, "tail": 0.9, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6], "music": "m01_tense_cinematic.mp3", "music_vol": 0.15, "sfx": sfx,
      "keys": ("trump", "troops", "south", "korea", "korea's", "lee", "florida", "korean", "north", "ninety", "deficit", "billion",
               "leave", "law", "congress", "defence")}
