"""World Decoded (GLOBE look): Egypt finds a 3,200 year old burial shaft tied to Prince Khaemwaset, "the world's first Egyptologist" (22 Dec 2026).
Sources, both published 22 Dec 2026: FRANCE 24 with AP ("Archaeologists in Egypt unearth new burial shaft linked to King Ramses II's son")
and archaeology.wiki ("Burial crypt of the Egyptologist Prince found in Saqqara"). Also Nacionale (22 Dec), Daily News Egypt (21 Dec).
Facts used (each in at least two): announced Mon 21 Dec by PM Madbouly; Tabbet al Geish, South Saqqara, south of Cairo; 11 m shaft;
about 3,200 years old (19th Dynasty); team worked 5 years (found about 2 months before the announcement); sarcophagi inscribed for
Khaemwaset and for Queen Isetnofret (his mother); a chamber still sealed, in original condition; alabaster jars and amulets of carnelian,
turquoise and faience; he restored monuments built by his ancestors, scholars call him the world's first Egyptologist; officials have not
said if the sarcophagi hold mummies; Monica Hanna: importance depends on the peer reviewed study."""
import math
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop, label_at, xmark, boom
from mk_eps.wd_gitmo import soft
from mk_eps.wd_pollard import bust


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=302)


LINES = ["Egypt just found a 3,200 year old burial... tied to the world's first Egyptologist.",
         "Prince Khaemwaset, a son of the pharaoh Ramses the Second.",
         "An Egyptologist studies ancient Egypt. And this prince repaired monuments his ancestors built.",
         "At Saqqara, south of Cairo, a team dug for five years, and found a shaft eleven metres deep.",
         "Inside, stone coffins called sarcophagi, carved with his name... and his mother's, Queen Isetnofret.",
         "One chamber was still sealed, with stone jars and lucky charms called amulets.",
         "Is he inside? Officials haven't said. Experts say wait for the full study.",
         "The prince who saved Egypt's past just became its newest find. Save this, and send it to a history lover."]

SAQ = (31.21, 29.87)
CAI = (31.24, 30.04)
FAR = (8, 20, 470, 540, 900)
EGY = (31, 27, 2700, 540, 900)
SAND, SAND_D, SAND_DD = hexc("#C9A66B"), hexc("#8A6E44"), hexc("#4A3B26")
GRANITE, GRANITE_D = hexc("#C98B86"), hexc("#8E5A57")
STONE, STONE_D = hexc("#3A4558"), hexc("#222A38")
TURQ, CARN, FAI = hexc("#3FD0C9"), hexc("#E0533A"), hexc("#4FA3E0")
ALAB = hexc("#EDE3CF")


# ---------------- props ----------------
def pharaoh(c, x, y, s, a, col, ring=0.0):
    """head and shoulders in a striped royal headcloth, feet at the shoulders' base (x, y)"""
    if a <= 0: return
    if ring > 0: glow(c, x, y - 60 * s, 110 * s, col, 0.5 * a * ring)
    c.save(); c.translate(x, y); c.scale(s, s)
    # shoulders
    c.new_sub_path(); c.arc(0, 0, 70, math.pi, 0); c.close_path(); c.set_source_rgba(*lerp3(col, SPACE, 0.35), a); c.fill()
    # headcloth flaring onto the shoulders
    c.move_to(-34, -118); c.curve_to(-40, -150, 40, -150, 34, -118); c.line_to(56, -30); c.line_to(-56, -30); c.close_path()
    c.set_source_rgba(*col, a); c.fill()
    c.set_source_rgba(*SPACE, 0.35 * a); c.set_line_width(5)
    for k in range(-2, 3):
        c.move_to(k * 12 - 4, -128); c.line_to(k * 20 - 4, -32); c.stroke()
    # face
    c.new_sub_path(); c.arc(0, -86, 25, 0, 6.2832); c.set_source_rgba(*lerp3(col, ICE, 0.55), a); c.fill()
    # cobra on the brow
    c.new_sub_path(); c.arc(0, -124, 6, 0, 6.2832); c.set_source_rgba(*ORANGE if col != ORANGE else ICE, a); c.fill()
    # beard
    rrect(c, -6, -62, 12, 22, 4); c.set_source_rgba(*col, a); c.fill()
    c.restore()


def block(c, x, y, w, h, a, col=SAND, hot=0.0):
    rrect(c, x, y, w, h, 4); c.set_source_rgba(*col, a); c.fill_preserve()
    c.set_source_rgba(*SAND_DD, 0.8 * a); c.set_line_width(3); c.stroke()
    if hot > 0:
        rrect(c, x, y, w, h, 4); c.set_source_rgba(*ORANGE, 0.55 * hot * a); c.fill()


def temple(c, lt, t0, a):
    """an old temple gate (pylon) made of blocks; the missing blocks fly back into place one by one"""
    rows = [(1180, 9), (1110, 8), (1040, 7), (970, 6), (900, 5)]
    bw, bh = 82, 70; i = 0
    for r, (y, n) in enumerate(rows):
        x0 = 540 - n * bw / 2
        for j in range(n):
            if j == n // 2 and r < 2:   # doorway
                continue
            missing = (i * 7) % 5 == 0; i += 1
            x, yy = x0 + j * bw, y - bh
            if missing:
                k = i % 7; ts = t0 + 0.12 + k * 0.22; u = back(seg(lt, ts, ts + 0.45))
                if u <= 0:
                    rrect(c, x + 3, yy + 3, bw - 6, bh - 6, 4); c.set_source_rgba(*SAND_DD, 0.5 * a); c.fill(); continue
                block(c, lerp(x + (j - n / 2) * 60, x, u), lerp(yy - 420, yy, u), bw, bh, a * clamp(u * 3), SAND, 1 - seg(lt, ts + 0.4, ts + 1.0))
                if 0 < seg(lt, ts + 0.4, ts + 0.8) < 1: boom(c, x + bw / 2, yy + bh / 2, seg(lt, ts + 0.4, ts + 0.9), 0.6 * a)
            else:
                block(c, x, yy, bw, bh, a, lerp3(SAND, SAND_D, 0.25 * ((j + r) % 2)))
    # doorway shadow
    rrect(c, 540 - bw / 2 + 4, 1180 - 2 * bh + 4, bw - 8, 2 * bh - 4, 6); c.set_source_rgba(*SPACE, 0.85 * a); c.fill()


def tablet(c, x, y, a, g, lt):
    """a stone tablet with simple picture writing, a magnifying glass sweeps it"""
    if a <= 0: return
    soft(c, x - 260, y - 170, 520, 340, 20, STONE, a, SAND, .7, 4)
    c.set_source_rgba(*SAND, 0.9 * a); c.set_line_width(5)
    for col in range(4):
        cx = x - 180 + col * 120
        for row in range(3):
            cy = y - 105 + row * 105; kind = (col + row * 2) % 4
            if kind == 0:   # eye
                c.save(); c.translate(cx, cy); c.scale(1, 0.5); c.new_sub_path(); c.arc(0, 0, 28, 0, 6.2832); c.restore(); c.stroke()
                c.new_sub_path(); c.arc(cx, cy, 7, 0, 6.2832); c.fill()
            elif kind == 1:  # ankh
                c.save(); c.translate(cx, cy - 14); c.scale(0.7, 1); c.new_sub_path(); c.arc(0, 0, 14, 0, 6.2832); c.restore(); c.stroke()
                c.move_to(cx, cy); c.line_to(cx, cy + 36); c.move_to(cx - 20, cy + 6); c.line_to(cx + 20, cy + 6); c.stroke()
            elif kind == 2:  # bird
                c.move_to(cx - 24, cy + 20); c.curve_to(cx - 10, cy - 30, cx + 20, cy - 20, cx + 26, cy + 4); c.line_to(cx - 24, cy + 20); c.stroke()
            else:            # water
                c.move_to(cx - 30, cy)
                for k in range(6): c.line_to(cx - 30 + (k + 1) * 10, cy + (8 if k % 2 == 0 else -8))
                c.stroke()
    u = lt * 1.4; mx, my = x + 150 * math.cos(u), y + 70 * math.sin(u * 1.3)
    glow(c, mx, my, 130, SKY, .25 * a)
    c.new_sub_path(); c.arc(mx, my, 70, 0, 6.2832); c.set_source_rgba(*ICE, .12 * a); c.fill_preserve(); c.set_source_rgba(*ICE, a); c.set_line_width(10); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(20); c.move_to(mx + 50, my + 50); c.line_to(mx + 110, my + 110); c.stroke()


def section(c, lt, t0, g):
    """the ground cut open from the side: sand layers, a shaft dug down to 11 m, a person on top for scale"""
    top, bot = 600, 1200; k = eout(seg(lt, t0, t0 + 0.4))
    for i, (y0, col) in enumerate(((top, SAND), (top + 140, lerp3(SAND, SAND_D, .5)), (top + 300, SAND_D), (top + 460, SAND_DD))):
        c.rectangle(80, y0, 840, (top + 140 * (i + 1) + (20 if i else 0)) - y0 if i < 3 else bot + 20 - y0); c.set_source_rgba(*col, k); c.fill()
    # pebbles
    rr = __import__("random").Random(3)
    for _ in range(40):
        x, y = rr.uniform(100, 900), rr.uniform(top + 20, bot)
        c.new_sub_path(); c.arc(x, y, rr.uniform(3, 8), 0, 6.2832); c.set_source_rgba(*SAND_DD, .5 * k); c.fill()
    u = eout(seg(lt, t0 + 0.2, t0 + 2.4)); depth = (bot - top) * u
    c.rectangle(470, top, 140, depth); c.set_source_rgba(*SPACE, k); c.fill()
    c.set_source_rgba(*ORANGE, k); c.set_line_width(4); c.move_to(470, top); c.line_to(470, top + depth); c.move_to(610, top); c.line_to(610, top + depth); c.stroke()
    if 0 < u < 1:   # dust where the digging is
        for j in range(5):
            ph = (g * 3 + j / 5) % 1
            c.new_sub_path(); c.arc(540 + 50 * math.sin(j * 2.1 + g * 5), top + depth - 20 * ph, 6 * (1 - ph) + 2, 0, 6.2832); c.set_source_rgba(*SAND, (1 - ph) * k); c.fill()
    # person for scale at the top (about 1.7 m)
    px, py = 700, top; s = 1.0
    c.set_source_rgba(*ICE, k); c.new_sub_path(); c.arc(px, py - 84, 12, 0, 6.2832); c.fill()
    c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(px, py - 70); c.line_to(px, py - 34); c.move_to(px, py - 34); c.line_to(px - 12, py - 2); c.move_to(px, py - 34); c.line_to(px + 12, py - 2)
    c.move_to(px - 18, py - 60); c.line_to(px + 18, py - 60); c.stroke()
    # ruler with the live depth
    c.set_source_rgba(*ICE, .8 * k); c.set_line_width(3); c.move_to(330, top); c.line_to(330, top + depth); c.stroke()
    for m in range(0, 12):
        y = top + (bot - top) * m / 11
        if y <= top + depth + 1:
            c.move_to(330, y); c.line_to(350 if m % 5 else 365, y); c.stroke()
    n = int(round(11 * u))
    text(c, f"{n} M", 230, top + depth + 18, 54, ORANGE, k, GH)


def sarc(c, x, y, h, a, col, g, glow_k=0.0):
    """a body shaped stone coffin standing upright, centre bottom at (x, y), height h"""
    if a <= 0: return
    w = h * 0.36
    if glow_k > 0: glow(c, x, y - h / 2, h * 0.6, ORANGE, 0.35 * glow_k * a)
    c.save(); c.translate(x, y)
    c.move_to(-w * 0.32, 0); c.curve_to(-w * 0.55, -h * 0.35, -w * 0.62, -h * 0.55, -w * 0.5, -h * 0.72)
    c.curve_to(-w * 0.55, -h * 0.9, -w * 0.35, -h, 0, -h); c.curve_to(w * 0.35, -h, w * 0.55, -h * 0.9, w * 0.5, -h * 0.72)
    c.curve_to(w * 0.62, -h * 0.55, w * 0.55, -h * 0.35, w * 0.32, 0); c.close_path()
    gr = cairo.LinearGradient(-w / 2, 0, w / 2, 0); gr.add_color_stop_rgba(0, *col, a); gr.add_color_stop_rgba(1, *lerp3(col, SPACE, .45), a)
    c.set_source(gr); c.fill_preserve(); c.set_source_rgba(*ICE, .45 * a); c.set_line_width(3); c.stroke()
    # granite speckles
    rr = __import__("random").Random(int(x))
    for _ in range(60):
        px, py = rr.uniform(-w * .4, w * .4), rr.uniform(-h * .95, -h * .05)
        c.new_sub_path(); c.arc(px, py, rr.uniform(1, 3), 0, 6.2832); c.set_source_rgba(*SPACE, .25 * a); c.fill()
    # face, collar, crossed arms
    c.save(); c.translate(0, -h * 0.84); c.scale(1, 1.25); c.new_sub_path(); c.arc(0, 0, w * 0.16, 0, 6.2832); c.restore()
    c.set_source_rgba(*lerp3(col, ICE, .3), a); c.fill()
    c.set_line_width(6); c.set_source_rgba(*lerp3(col, SPACE, .5), a)
    for k in range(3):
        c.new_sub_path(); c.arc(0, -h * 0.74, w * (0.26 + k * 0.06), 0.3, math.pi - 0.3); c.stroke()
    c.move_to(-w * 0.3, -h * 0.5); c.line_to(w * 0.25, -h * 0.58); c.move_to(w * 0.3, -h * 0.5); c.line_to(-w * 0.25, -h * 0.58); c.stroke()
    # carved column of signs (the name)
    rrect(c, -w * 0.09, -h * 0.44, w * 0.18, h * 0.38, 6); c.set_source_rgba(*SPACE, .25 * a); c.fill()
    for k in range(5):
        c.new_sub_path(); c.arc(0, -h * 0.40 + k * h * 0.07, w * 0.04, 0, 6.2832); c.set_source_rgba(*(ORANGE if glow_k > 0 else ICE), (.5 + .5 * glow_k) * a); c.fill()
    c.restore()


def chamber(c, a):
    """a dark stone room"""
    vgrad(c, 0, 470, W, 800, STONE_D, SPACE, a, a)
    c.set_source_rgba(*STONE, .35 * a); c.set_line_width(2)
    for r in range(8):
        y = 520 + r * 90; c.move_to(60, y); c.line_to(1020, y); c.stroke()
        for j in range(6):
            x = 60 + j * 180 + (90 if r % 2 else 0); c.move_to(x, y); c.line_to(x, y + 90); c.stroke()
    c.rectangle(0, 1190, W, 60); c.set_source_rgba(*SAND_DD, a); c.fill()


def jar(c, x, y, s, a):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-26, 0); c.curve_to(-40, -40, -36, -80, -22, -96); c.line_to(22, -96); c.curve_to(36, -80, 40, -40, 26, 0); c.close_path()
    c.set_source_rgba(*ALAB, a); c.fill_preserve(); c.set_source_rgba(*SAND_D, .7 * a); c.set_line_width(2); c.stroke()
    c.new_sub_path(); c.arc(0, -112, 20, 0, 6.2832); c.set_source_rgba(*lerp3(ALAB, SAND, .4), a); c.fill()
    c.restore()


def amulet(c, x, y, s, col, a):
    if a <= 0: return
    glow(c, x, y, 34 * s, col, .5 * a)
    c.save(); c.translate(x, y); c.scale(s, s * 1.3); c.new_sub_path(); c.arc(0, 0, 14, 0, 6.2832); c.restore()
    c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*ICE, .7 * a); c.set_line_width(2); c.stroke()
    c.move_to(x, y - 16 * s); c.line_to(x, y + 16 * s); c.set_source_rgba(*SPACE, .4 * a); c.stroke()


def sealdoor(c, lt, a, g):
    """a blocked doorway with a rope and a clay seal"""
    soft(c, 300, 560, 480, 620, 10, STONE, a, SAND, .6, 6)
    for r in range(7):
        for j in range(4):
            block(c, 330 + j * 105 + (52 if r % 2 else 0) - (52 if r % 2 and j == 3 else 0), 590 + r * 82, 100 if not (r % 2 and j == 3) else 48, 78, a, lerp3(SAND_D, SAND, .3 + .2 * ((r + j) % 2)))
    c.set_source_rgba(*SAND, a); c.set_line_width(6)
    c.move_to(330, 760); c.curve_to(450, 820, 630, 820, 750, 760); c.stroke()
    k = .5 + .5 * math.sin(g * 4)
    glow(c, 540, 810, 120, ORANGE, (.3 + .3 * k) * a)
    c.new_sub_path(); c.arc(540, 810, 52, 0, 6.2832); c.set_source_rgba(*hexc("#9C4A2E"), a); c.fill_preserve(); c.set_source_rgba(*ORANGE, a); c.set_line_width(5); c.stroke()
    c.new_sub_path(); c.arc(540, 810, 30, 0, 6.2832); c.set_source_rgba(*ORANGE, .8 * a); c.set_line_width(3); c.stroke()


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, EGY, seg(lt, 0.2, 3.0))
    if G.R < 1100: orbit(c, G, g, 0.2 * (1 - seg(lt, 1.2, 2.2)))
    earth(c, G, g, {"EGY": ORANGE}, 0.7 + 0.3 * eout(seg(lt, 0.0, 0.6)))
    pin(c, G, *SAQ, "SAQQARA", g, eout(seg(lt, 2.7, 3.1)), side=-1, dy=-120)
    label_at(c, G, 29.5, 25.0, "EGYPT", eout(seg(lt, 1.8, 2.3)), ICE, 40)
    topfade(c, 520)
    hl(c, "WORLD'S FIRST", "EGYPTOLOGIST", ORANGE, lt + 0.7)
    if lt > 3.2:
        n = int(round(lerp(0, 3200, eout(seg(lt, 3.3, 4.6)))))
        pop(c, 540, 1110, lt, 3.2, lambda a: stat(c, 0, 0, f"{n:,}", "YEARS OLD", a))


def s1(c, lt, d, g):
    space(c, g); horizon(c, g, 0.7, 31 + 1.5 * lt, -45)
    hl(c, "PRINCE", "KHAEMWASET", ORANGE, lt)
    pharaoh(c, 340, 1010, 2.1, eout(seg(lt, 0.0, 0.35)), STEEL)
    text(c, "RAMSES II", 340, 1100, 40, ICE, eout(seg(lt, 0.1, 0.4)), GH)
    text(c, "PHARAOH", 340, 1146, 26, STEEL, eout(seg(lt, 0.1, 0.4)), BODY, True, track=3)
    if lt > 0.9:
        u = eout(seg(lt, 0.9, 1.5)); c.set_source_rgba(*ORANGE, .9); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(470, 880); c.line_to(lerp(470, 610, u), 880); c.stroke()
        text(c, "SON", 540, 860, 30, ORANGE, u, GH)
    pop(c, 740, 1010, lt, 1.3, lambda a: pharaoh(c, 0, 0, 1.6, a, ORANGE, ring=1))
    text(c, "HIS SON", 740, 1100, 40, ORANGE, eout(seg(lt, 1.6, 1.9)), GH)


def s2(c, lt, d, g):
    space(c, g); horizon(c, g, 0.7, 30 + 1.5 * lt, -45)
    if lt < 2.4:
        hl(c, "EGYPTOLOGIST", "STUDIES ANCIENT EGYPT", ORANGE, lt)
        tablet(c, 540, 860, eout(seg(lt, 0.0, 0.35)), g, lt)
        return
    t = lt - 2.4
    hl(c, "HE REPAIRED", "OLD MONUMENTS", ORANGE, t)
    temple(c, lt, 2.5, eout(seg(lt, 2.4, 2.7)))
    pop(c, 540, 560, lt, 2.7, lambda a: (rrect(c, -230, -36, 460, 72, 14), c.set_source_rgba(*SPACE, .8 * a), c.fill_preserve(), c.set_source_rgba(*ICE, .6 * a), c.set_line_width(2), c.stroke(),
                                         text(c, "BUILT BY HIS ANCESTORS", 0, 12, 30, ICE, a, BODY, True, track=2)))


def s3(c, lt, d, g):
    space(c, g)
    if lt < 2.3:
        G = cam(EGY, (31.2, 29.6, 9000, 540, 900), seg(lt, 0, 1.6))
        earth(c, G, g, {"EGY": ORANGE})
        pin(c, G, *SAQ, "SAQQARA", g, eout(seg(lt, 0.3, 0.6)), side=-1, dy=140)
        label_at(c, G, CAI[0] + 0.55, CAI[1] + 0.12, "CAIRO", eout(seg(lt, 0.8, 1.1)), ICE, 34)
        topfade(c, 520)
        hl(c, "SAQQARA", "SOUTH OF CAIRO", ORANGE, lt)
        pop(c, 540, 1130, lt, 1.2, lambda a: stat(c, 0, 0, "5 YEARS", "OF DIGGING", a, size=80, h=170))
        return
    t = lt - 2.3
    section(c, t, 0.0, g)
    topfade(c, 520)
    hl(c, "A SHAFT", "11 METRES DEEP", ORANGE, t)


def s4(c, lt, d, g):
    space(c, g); chamber(c, eout(seg(lt, 0, 0.3)))
    topfade(c, 470)
    hl(c, "SARCOPHAGI", "STONE COFFINS", ORANGE, lt)
    k1 = eout(seg(lt, 0.4, 0.9)); k2 = eout(seg(lt, 0.7, 1.2))
    on1 = seg(lt, 3.0, 3.5); on2 = seg(lt, 5.0, 5.5)
    sarc(c, 340, 1190 + 60 * (1 - k1), 560, k1, GRANITE, g, on1)
    sarc(c, 740, 1190 + 60 * (1 - k2), 560, k2, GRANITE, g, on2)
    if on1 > 0:
        pop(c, 340, 540, lt, 3.0, lambda a: (rrect(c, -150, -34, 300, 68, 14), c.set_source_rgba(*ORANGE, a), c.fill(), text(c, "KHAEMWASET", 0, 13, 32, SPACE, a, GH)))
    if on2 > 0:
        pop(c, 740, 540, lt, 5.0, lambda a: (rrect(c, -180, -34, 360, 68, 14), c.set_source_rgba(*ICE, a), c.fill(), text(c, "QUEEN ISETNOFRET", 0, 12, 28, SPACE, a, GH)))
        text(c, "HIS MOTHER", 740, 612, 26, ICE, eout(seg(lt, 5.4, 5.7)), BODY, True, track=3)


def s5(c, lt, d, g):
    space(c, g); chamber(c, 1)
    topfade(c, 470)
    if lt < 1.9:
        hl(c, "STILL", "SEALED", ORANGE, lt)
        sealdoor(c, lt, 1, g)
        return
    t = lt - 1.9
    hl(c, "JARS AND", "AMULETS", ORANGE, t)
    sealdoor(c, lt, 1 - eout(seg(t, 0, 0.4)), g)
    for i in range(4):
        u = back(seg(t, 0.1 + i * 0.12, 0.5 + i * 0.12)); jar(c, 270 + i * 180, 1170, 1.5 * max(u, .02), clamp(u * 2))
    for i, (col, x, y) in enumerate(((CARN, 300, 720), (TURQ, 470, 660), (FAI, 640, 700), (TURQ, 780, 760), (CARN, 560, 820), (FAI, 380, 860))):
        u = back(seg(t, 0.5 + i * 0.1, 0.9 + i * 0.1)); bob = 10 * math.sin(g * 2.5 + i)
        amulet(c, x, y + bob, 1.6 * max(u, .02), col, clamp(u * 2))
    text(c, "AMULETS = LUCKY CHARMS", 540, 960, 30, ICE, eout(seg(t, 1.2, 1.5)), BODY, True, track=2)


def s6(c, lt, d, g):
    space(c, g); chamber(c, 1); topfade(c, 470)
    sarc(c, 540, 1190, 620, 1 - 0.85 * eout(seg(lt, 2.6, 3.0)), GRANITE, g, 0)
    if lt < 2.6:
        hl(c, "IS HE", "INSIDE?", ORANGE, lt)
        # a scan line sweeps the coffin
        y = 590 + 590 * (0.5 + 0.5 * math.sin(lt * 3.2))
        c.rectangle(330, y - 3, 420, 6); c.set_source_rgba(*SKY, .8); c.fill(); glow(c, 540, y, 140, SKY, .25)
        k = back(seg(lt, 0.3, 0.7)); text(c, "?", 540, 860 + 10 * math.sin(g * 3), 260 * max(k, .02), ORANGE, clamp(k), GH)
        if lt > 1.3:
            pop(c, 540, 1060, lt, 1.3, lambda a: (c.rotate(-0.08), rrect(c, -270, -54, 540, 108, 16), c.set_source_rgba(*SPACE, .85 * a), c.fill_preserve(),
                c.set_source_rgba(*ORANGE, a), c.set_line_width(8), c.stroke(), text(c, "NOT CONFIRMED", 0, 20, 58, ORANGE, a, GH)))
            boom(c, 540, 1060, seg(lt, 1.3, 1.9))
        return
    t = lt - 2.6
    hl(c, "WAIT FOR", "THE FULL STUDY", ORANGE, t)
    # a report sheet with lines writing themselves
    pop(c, 540, 860, lt, 2.6, lambda a: (glass(c, -220, -170, 440, 340, a), text(c, "STUDY", 0, -100, 40, ICE, a, GH),
        [(rrect(c, -170, -50 + i * 45, 340 * eout(seg(t, 0.3 + i * 0.2, 0.7 + i * 0.2)), 14, 7), c.set_source_rgba(*(ORANGE if i == 0 else STEEL), a), c.fill()) for i in range(4)]))


def s7(c, lt, d, g):
    space(c, g)
    G = cam((31.2, 29.6, 5000, 540, 880), (20, 20, 400, 540, 870), seg(lt, 0, 2.6)); orbit(c, G, g, 0.2 * seg(lt, 1.8, 2.6))
    earth(c, G, g, {"EGY": ORANGE}, 1, dim=.85)
    topfade(c, 520)
    hl(c, "HE SAVED THE PAST", "NOW HE IS THE FIND", ORANGE, lt)
    pop(c, 540, 1110, lt, 3.4, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))
    text(c, "SEND IT TO A HISTORY LOVER", 540, 1220, 28, ICE, clamp(seg(lt, 3.8, 4.1)), BODY, True, track=3)


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -24) for s in starts[1:]]
    fx += [(starts[3] + 2.4, "dig", -26), (starts[4] + 3.0, "stomp", -30), (starts[4] + 5.0, "stomp", -30),
           (starts[6] + 1.3, "stomp", -28), (starts[7] + 3.4, "chest", -28)]
    return fx


EP = {"voice": "wd_khaem_en", "lines": LINES, "tempo": 1.05, "lead": 0.2, "gap": 0.22, "tail": 0.9, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.15, "sfx": sfx,
      "keys": ("egypt", "3,200", "first", "egyptologist", "khaemwaset", "ramses", "pharaoh", "monuments", "saqqara", "cairo",
               "five", "eleven", "sarcophagi", "coffins", "isetnofret", "mother's", "sealed", "jars", "amulets", "inside?", "study", "save")}
