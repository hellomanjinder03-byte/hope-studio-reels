"""World Decoded (GLOBE look): Ukraine attacks the Crimean Bridge again, night of 19 to 20 Dec 2026.
Sources published 20 Dec: Al Jazeera, The Irish Times (Bloomberg), Kyiv Independent, LIGA.net, Charter97.
Facts used (each in 2 or more of them): Sergei Aksyonov, Russia's installed head of Crimea, says Ukraine fired more than (about)
200 drones and missiles at the bridge (Russia's claim, not verified); traffic suspended; Ukraine has not commented; second attack
in days (Friday 18 Dec, rail halted for hours); in November strikes dropped a road section into the water, since then only trains
cross; the bridge links Russia to Crimea, which Russia annexed from Ukraine in 2014, and is a symbol of Moscow's control;
a holiday ceasefire starts on 24 Dec."""
import math, random
from mk import *
from wdg import *
import wdx

# Crimea is its own polygon inside RUS in world.json: lift it out so the peninsula can glow on its own.
_W = wdx.world()
if "CRM" not in _W:
    import matplotlib.path as _mp
    keep, crm = [], []
    for poly in _W["RUS"]["polys"]:
        (crm if _mp.Path(poly[0]).contains_point((34.2, 45.0)) else keep).append(poly)
    _W["RUS"]["polys"] = keep
    _W["CRM"] = {"polys": crm}

LINES = ["Russia says Ukraine fired over two hundred drones and missiles at one bridge last night.",
         "It's the Crimean Bridge. It links Russia to Crimea, the peninsula Russia took from Ukraine in 2014.",
         "Russia's official in charge of Crimea says traffic is stopped. Ukraine hasn't commented.",
         "It's the second attack in days. On Friday, trains over it were halted for hours.",
         "In November, strikes dropped part of the road into the water. Since then, only trains can cross.",
         "Why this bridge? For Moscow, it's a symbol of its control over Crimea.",
         "And it comes days before a holiday ceasefire, a pause in fighting, starting December twenty fourth.",
         "Save this, and send it to a friend who follows the war."]

FAR = (22, 38, 640)
BS1 = (35.6, 45.4, 7000, 540, 880)
BS2 = (35.0, 47.0, 4300, 540, 790)
MOS = (36.5, 50.2, 2500, 540, 800)
KERCH, TAMAN = (36.47, 45.33), (36.72, 45.24)
BRIDGE = (36.58, 45.29)
MOSCOW = (37.62, 55.75)
RUSC = hexc("#6F7A8A")
UKRC = hexc("#9A8F7A")
SEA_T, SEA_B = hexc("#0B2340"), hexc("#040B16")
DECK = hexc("#46566A")
HOT = {"CRM": ORANGE, "RUS": RUSC, "UKR": UKRC}


def topfade(c, h=470, a=1.0):
    gr = cairo.LinearGradient(0, 0, 0, h); gr.add_color_stop_rgba(0, *SPACE, a); gr.add_color_stop_rgba(0.6, *SPACE, a * 0.7); gr.add_color_stop_rgba(1, *SPACE, 0)
    c.set_source(gr); c.rectangle(0, 0, W, h); c.fill()


def hl(c, l1, l2, col2, t, y=262, maxw=880):
    k1, k2 = eout(seg(t, 0.0, 0.45)), eout(seg(t, 0.12, 0.6))
    for s_, sz, yy, col, k in ((l1, 72, y, ICE, k1), (l2, 78, y + 90, col2, k2)):
        if not s_: continue
        font(c, GH, sz); w_ = c.text_extents(s_)[4]; sz = min(sz, sz * maxw / max(1, w_))
        text(c, s_, W / 2, yy + 24 * (1 - k), sz, col, k, GH)


def pop(c, x, y, lt, t0, fn):
    k = back(seg(lt, t0, t0 + 0.45)); a = clamp(seg(lt, t0, t0 + 0.3))
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(max(k, 0.02), max(k, 0.02)); fn(a); c.restore()


def label_at(c, G, lon, lat, s, a, col=ICE, size=34):
    x, y, z = G.p(lon, lat)
    if z > 0 and a > 0:
        c.save(); text(c, s, x + 2, y + 3, size, SPACE, 0.6 * a, GH); text(c, s, x, y, size, col, a, GH); c.restore()


def bridge_line(c, G, a, prog=1.0):
    """the bridge drawn on the map: a bright line across the Kerch Strait"""
    if a <= 0: return
    x1, y1, _ = G.p(*KERCH); x2, y2, _ = G.p(*TAMAN)
    x2, y2 = lerp(x1, x2, prog), lerp(y1, y2, prog)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for w_, al, col in ((18, 0.25, ORANGE), (7, 1.0, ICE)):
        c.set_source_rgba(*col, al * a); c.set_line_width(w_); c.move_to(x1, y1); c.line_to(x2, y2); c.stroke()


def xmark(c, x, y, r, a, col=ORANGE, lw=10):
    c.set_source_rgba(*col, a); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x - r, y - r); c.line_to(x + r, y + r); c.move_to(x + r, y - r); c.line_to(x - r, y + r); c.stroke()


def drone(c, x, y, s, a, g, col=ICE):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*col, a); c.set_line_width(4)
    c.move_to(-26, -12); c.line_to(26, 12); c.move_to(26, -12); c.line_to(-26, 12); c.stroke()
    rrect(c, -10, -7, 20, 14, 5); c.fill()
    for dx, dy in ((-26, -12), (26, -12), (-26, 12), (26, 12)):
        w_ = 16 * abs(math.cos(g * 30 + dx))
        c.save(); c.translate(dx, dy - 4); c.scale(max(0.1, w_ / 16), 0.25); c.arc(0, 0, 16, 0, 6.2832); c.restore()
        c.set_source_rgba(*col, 0.6 * a); c.fill(); c.set_source_rgba(*col, a)
    c.restore()


def rocket(c, x, y, ang, s, a, col=ICE, flame=True):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    if flame:
        c.move_to(-30, 0); c.line_to(-70, -6); c.line_to(-70, 6); c.close_path(); c.set_source_rgba(*ORANGE, 0.85 * a); c.fill()
    rrect(c, -30, -7, 56, 14, 7); c.set_source_rgba(*col, a); c.fill()
    c.move_to(26, -7); c.line_to(42, 0); c.line_to(26, 7); c.close_path(); c.fill()
    c.restore()


def sea(c, top, a=1.0, g=0.0):
    vgrad(c, 0, top, W, H - top, SEA_T, SEA_B, a, a)
    c.set_source_rgba(*SKY, 0.35 * a); c.set_line_width(3)
    for k in range(2):
        for i in range(0, W + 60, 12):
            yy = top + k * 14 + 5 * math.sin(i * 0.02 + g * 2 + k)
            (c.move_to if i == 0 else c.line_to)(i, yy)
        c.stroke()


def bridge_side(c, y, a, g, gap=0.0, fall=0.0, x0=40, x1=1040):
    """side on: road deck on top of piers, with a big arch over the shipping channel in the middle.
    gap>0 hides the middle road span; fall (0..1) drops that span into the water."""
    if a <= 0: return
    mid = 540
    c.set_source_rgba(*DECK, a)
    for px in range(int(x0) + 30, int(x1), 120):
        if abs(px - mid) < 150: continue
        c.rectangle(px - 9, y + 26, 18, 230); c.fill()
    # arch over the channel
    c.set_source_rgba(*ICE, 0.85 * a); c.set_line_width(9)
    c.save(); c.translate(mid, y + 10); c.scale(1, 0.55); c.new_sub_path(); c.arc(0, 0, 200, math.pi, 2 * math.pi); c.restore(); c.stroke()
    c.set_line_width(3)
    for k in range(-3, 4):
        xx = mid + k * 50; yy = y + 10 - 0.55 * math.sqrt(max(0, 200 ** 2 - (k * 50) ** 2))
        c.move_to(xx, yy); c.line_to(xx, y + 10); c.stroke()
    # road deck: left part, right part, middle span (can fall)
    c.set_source_rgba(*DECK, a)
    rrect(c, x0, y, mid - 160 - x0, 26, 4); c.fill()
    rrect(c, mid + 160, y, x1 - mid - 160, 26, 4); c.fill()
    if gap < 1:
        c.save(); c.rectangle(0, 0, W, y + 250); c.clip(); c.translate(mid - 160, y + 300 * ease(fall) ** 1.6); c.rotate(0.45 * ease(fall))
        rrect(c, 0, 0, 320, 26, 4); c.set_source_rgba(*(ORANGE if fall > 0 else DECK), a * (1 - seg(fall, 0.75, 1))); c.fill(); c.restore()
    c.set_source_rgba(*ICE, 0.35 * a); c.set_line_width(2); c.move_to(x0, y + 4); c.line_to(x1, y + 4); c.stroke()


def rail_side(c, y, a, x0=40, x1=1040):
    """the rail bridge running beside the road bridge, a little lower and darker"""
    if a <= 0: return
    c.set_source_rgba(*lerp3(DECK, SPACE, 0.35), a)
    rrect(c, x0, y, x1 - x0, 18, 3); c.fill()
    for px in range(int(x0) + 70, int(x1), 120): c.rectangle(px - 7, y + 18, 14, 200); c.fill()
    c.set_source_rgba(*STEEL, a); c.set_line_width(3); c.move_to(x0, y - 2); c.line_to(x1, y - 2); c.stroke()


def train(c, x, y, a, n=4):
    if a <= 0: return
    for k in range(n):
        xx = x - k * 150
        rrect(c, xx - 66, y - 52, 140, 50, 10); c.set_source_rgba(*ICE, a); c.fill()
        for j in range(3): c.rectangle(xx - 50 + j * 40, y - 42, 26, 16); c.set_source_rgba(*SPACE, a); c.fill()
        c.set_source_rgba(*STEEL, a)
        for wx in (-40, 40): c.arc(xx + wx, y - 2, 9, 0, 6.2832); c.fill()


def barrier(c, x, y, a, down):
    """traffic barrier with a red light: the arm swings down when traffic stops"""
    if a <= 0: return
    c.set_source_rgba(*STEEL, a); c.rectangle(x - 12, y - 150, 24, 150); c.fill()
    glow(c, x, y - 175, 60, ORANGE, 0.6 * a * down)
    c.arc(x, y - 175, 20, 0, 6.2832); c.set_source_rgba(*(ORANGE if down > 0.5 else STEEL), a); c.fill()
    c.save(); c.translate(x, y - 110); c.rotate(-1.2 * (1 - ease(down)))
    for i in range(6):
        c.rectangle(i * 50, -9, 50, 18); c.set_source_rgba(*(ORANGE if i % 2 == 0 else ICE), a); c.fill()
    c.restore()


def splash(c, x, y, k, a):
    if k <= 0 or k >= 1: return
    for j in range(9):
        ang = math.pi + (j + 0.5) * math.pi / 9
        r = 160 * eout(k)
        c.arc(x + r * math.cos(ang), y + r * math.sin(ang) * 0.9 + 140 * k * k, 9, 0, 6.2832)
        c.set_source_rgba(*SKY, a * (1 - k)); c.fill()
    c.new_sub_path(); c.save(); c.translate(x, y); c.scale(1, 0.25); c.arc(0, 0, 60 + 220 * k, 0, 6.2832); c.restore()
    c.set_source_rgba(*ICE, 0.6 * a * (1 - k)); c.set_line_width(4); c.stroke()


def calendar(c, x, y, day, mon, a, hot=False, sub=""):
    glass(c, x - 105, y - 120, 210, 240, a, ORANGE if hot else STEEL)
    text(c, mon, x, y - 70, 26, ORANGE if hot else STEEL, a, BODY, True, track=3)
    text(c, day, x, y + 40, 100, ICE, a, GH)
    if sub: text(c, sub, x, y + 95, 22, ICE, 0.85 * a, BODY, True, track=2)


def boom(c, x, y, k, a=1.0):
    if k <= 0 or k >= 1: return
    glow(c, x, y, 70 + 120 * k, ORANGE, 0.9 * (1 - k) * a)
    c.new_sub_path(); c.arc(x, y, 20 + 90 * k, 0, 6.2832); c.set_source_rgba(*ICE, 0.7 * (1 - k) * a); c.set_line_width(4); c.stroke()


# ---------- scenes ----------
def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, BS1, seg(lt, 0.0, 2.8))
    if G.R < 900: orbit(c, G, g, 0.22 * (1 - seg(lt, 1.2, 2.2)))
    earth(c, G, g, HOT, 0.55 + 0.45 * eout(seg(lt, 1.0, 2.0)))
    topfade(c, 520, 1.0)
    hl(c, "200 DRONES AND MISSILES", "AT ONE BRIDGE", ORANGE, lt + 0.7)
    if lt > 2.2: label_at(c, G, 34.0, 45.15, "CRIMEA", eout(seg(lt, 2.2, 2.7)), SPACE, 42)
    bridge_line(c, G, eout(seg(lt, 2.0, 2.4)), seg(lt, 2.0, 2.6))
    bx, by, _ = G.p(*BRIDGE)
    # a swarm streaks in from the sea toward the bridge, then flashes on it
    if lt > 2.4:
        rnd = random.Random(3)
        for j in range(16):
            t0 = 2.4 + j * 0.07; u = seg(lt, t0, t0 + 1.0)
            if u <= 0 or u >= 1: continue
            sx, sy = rnd.uniform(-80, 420), rnd.uniform(1000, 1250)
            x, y = lerp(sx, bx, ease(u)), lerp(sy, by, ease(u))
            ang = math.atan2(by - sy, bx - sx)
            if j % 3 == 0: rocket(c, x, y, ang, 0.9, 1.0, ICE)
            else:
                c.set_source_rgba(*ORANGE, 0.5); c.set_line_width(3); c.move_to(x - 60 * math.cos(ang), y - 60 * math.sin(ang)); c.line_to(x, y); c.stroke()
                drone(c, x, y, 0.55, 1.0, g)
        for j in range(5): boom(c, bx + 30 * math.sin(j * 2.3), by + 20 * math.cos(j * 1.7), seg(lt, 3.3 + j * 0.12, 3.9 + j * 0.12))
    if lt > 2.7:
        v = int(200 * eout(seg(lt, 2.7, 3.7)))
        pop(c, 540, 1130, lt, 2.7, lambda a: stat(c, 0, 0, f"{v}+", "DRONES AND MISSILES: RUSSIA'S CLAIM", a, ORANGE, 700, 170, 84))


def s1(c, lt, d, g):
    space(c, g)
    G = cam(BS1, BS2, seg(lt, 0.0, 2.0))
    earth(c, G, g, HOT, 1.0)
    topfade(c, 520, 1.0)
    hl(c, "THE CRIMEAN", "BRIDGE", ORANGE, lt)
    bridge_line(c, G, 1.0)
    pin(c, G, *BRIDGE, "", g, eout(seg(lt, 0.3, 0.8)))
    label_at(c, G, 41.5, 48.0, "RUSSIA", eout(seg(lt, 1.2, 1.6)), ICE, 46)
    label_at(c, G, 32.0, 48.8, "UKRAINE", eout(seg(lt, 2.2, 2.6)), ICE, 46)
    label_at(c, G, 34.2, 45.1, "CRIMEA", eout(seg(lt, 1.6, 2.0)), SPACE, 40)
    pop(c, 540, 1120, lt, 2.8, lambda a: (glass(c, -360, -75, 720, 150, a, ORANGE),
        text(c, "TAKEN BY RUSSIA", 0, 2, 50, ICE, a, GH), text(c, "FROM UKRAINE IN 2014", 0, 46, 24, ORANGE, a, BODY, True, track=3)))


def s2(c, lt, d, g):
    space(c, g); horizon(c, g, 0.6, 36, 40)
    hl(c, "TRAFFIC", "STOPPED", ORANGE, lt)
    sea(c, 1000, eout(seg(lt, 0.0, 0.3)), g)
    bridge_side(c, 880, eout(seg(lt, 0.0, 0.4)), g, gap=1.0)
    barrier(c, 330, 880, eout(seg(lt, 0.2, 0.5)), seg(lt, 0.6, 1.2))
    # cars queue up and brake at the barrier
    for k in range(3):
        u = seg(lt, 0.3, 1.6); x = lerp(-200 - k * 160, 240 - k * 150, ease(u))
        rrect(c, x - 60, 836, 120, 40, 12); c.set_source_rgba(*ICE, 0.9); c.fill()
        c.set_source_rgba(*ORANGE, 0.9 if u >= 1 else 0.3); c.arc(x - 58, 852, 6, 0, 6.2832); c.fill()
        c.set_source_rgba(*SPACE, 1); c.arc(x - 30, 878, 10, 0, 6.2832); c.arc(x + 30, 878, 10, 0, 6.2832); c.fill()
    pop(c, 540, 560, lt, 0.4, lambda a: (glass(c, -380, -70, 760, 140, a, STEEL),
        text(c, "SERGEI AKSYONOV", 0, 4, 44, ICE, a, GH), text(c, "RUSSIA'S OFFICIAL IN CHARGE OF CRIMEA", 0, 44, 20, STEEL, a, BODY, True, track=2)))
    pop(c, 540, 1150, lt, d - 1.7, lambda a: (glass(c, -300, -55, 600, 110, a, UKRC),
        text(c, "UKRAINE: NO COMMENT", 0, 16, 42, ICE, a, GH)))


def s3(c, lt, d, g):
    space(c, g); horizon(c, g, 0.6, 36, 40)
    hl(c, "SECOND ATTACK", "IN DAYS", ORANGE, lt)
    for i, (day, mon, sub, t0) in enumerate((("18", "FRI DEC", "RAIL HALTED", 0.3), ("20", "SUN DEC", "TODAY", 1.0))):
        x = 330 + i * 420
        pop(c, x, 620, lt, t0, lambda a, day=day, mon=mon, sub=sub, i=i: calendar(c, 0, 0, day, mon, a, i == 1, sub))
        boom(c, x, 560, seg(lt, t0 + 0.4, t0 + 1.1))
    if lt > 1.0:
        k = eout(seg(lt, 1.0, 1.4)); c.set_source_rgba(*ORANGE, k); c.set_line_width(5); c.set_dash([14, 12], -g * 40)
        c.move_to(450, 620); c.line_to(620, 620); c.stroke(); c.set_dash([])
    # Friday: the train rolls on, then stops on the bridge with a red light
    ra = eout(seg(lt, 1.6, 2.0))
    sea(c, 1150, ra, g); rail_side(c, 1060, ra)
    u = seg(lt, 1.8, 3.2); tx = lerp(-200, 640, eout(u))
    c.save(); c.rectangle(0, 900, W, 300); c.clip(); train(c, tx, 1058, ra); c.restore()
    if u >= 1:
        k = eout(seg(lt, 3.2, 3.5)); glow(c, 780, 950, 50, ORANGE, 0.7 * k)
        c.arc(780, 950, 18, 0, 6.2832); c.set_source_rgba(*ORANGE, k); c.fill()
        text(c, "HALTED FOR HOURS", 540, 1210, 40, ICE, k, GH)


def s4(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 36, 40)
    hl(c, "ONLY TRAINS", "CAN CROSS", ORANGE, lt)
    sea(c, 1040, 1.0, g)
    rail_side(c, 980, 1.0)
    fall = seg(lt, 0.5, 1.8)
    bridge_side(c, 820, 1.0, g, gap=0.0, fall=fall)
    splash(c, 540, 1040, seg(lt, 1.5, 2.6), 1.0)
    pop(c, 540, 520, lt, 0.2, lambda a: (glass(c, -220, -50, 440, 100, a, STEEL), text(c, "NOVEMBER", 0, 18, 46, ICE, a, GH)))
    if lt > 2.0:
        k = eout(seg(lt, 2.0, 2.4)); xmark(c, 200, 660, 24, k); xmark(c, 880, 660, 24, k)
        text(c, "NO CARS OR TRUCKS", 540, 675, 40, ORANGE, k, GH)
    # since then: trains keep crossing on the rail bridge
    u = (max(0, lt - 2.6) * 0.35) % 1.4
    if lt > 2.6:
        c.save(); c.rectangle(0, 880, W, 200); c.clip(); train(c, lerp(-150, 1500, u / 1.4), 978, eout(seg(lt, 2.6, 3.0))); c.restore()
    pop(c, 540, 1160, lt, d - 2.0, lambda a: (glass(c, -330, -50, 660, 100, a, ORANGE), text(c, "RAIL ONLY SINCE THEN", 0, 16, 40, ICE, a, GH)))


def s5(c, lt, d, g):
    space(c, g)
    G = cam(BS2, MOS, seg(lt, 0.0, 1.8))
    earth(c, G, g, HOT, 1.0); topfade(c, 460, 0.9)
    hl(c, "WHY THIS", "BRIDGE?", ORANGE, lt)
    bridge_line(c, G, 1.0)
    if lt > 1.0: pin(c, G, *MOSCOW, "MOSCOW", g, eout(seg(lt, 1.0, 1.4)), side=1, dy=-90)
    if lt > 1.3: great_arc(c, G, MOSCOW, BRIDGE, seg(lt, 1.3, 2.3), 1.0, ORANGE)
    label_at(c, G, 34.2, 45.1, "CRIMEA", eout(seg(lt, 0.6, 1.0)), SPACE, 34)
    pop(c, 540, 1130, lt, 2.3, lambda a: (glass(c, -370, -75, 740, 150, a, ORANGE),
        text(c, "A SYMBOL OF CONTROL", 0, 4, 48, ICE, a, GH), text(c, "OVER CRIMEA, FOR MOSCOW", 0, 46, 24, ORANGE, a, BODY, True, track=3)))


def s6(c, lt, d, g):
    space(c, g); horizon(c, g, 0.7, 36, 40)
    hl(c, "HOLIDAY", "CEASEFIRE", ORANGE, lt)
    # calendar pages flip from today to the 24th
    day = 20 + min(4, int(max(0, lt - 0.4) / 0.45))
    hot = day == 24
    pop(c, 540, 720, lt, 0.1, lambda a: calendar(c, 0, 0, str(day), "DEC", a, hot, "STARTS" if hot else ""))
    if hot:
        k = seg(lt, 0.4 + 4 * 0.45, 0.4 + 4 * 0.45 + 0.8); boom(c, 540, 720, k * 0.999, 0.5)
    pop(c, 540, 1110, lt, 2.6, lambda a: (glass(c, -340, -70, 680, 140, a, ORANGE),
        text(c, "A PAUSE IN FIGHTING", 0, 4, 46, ICE, a, GH), text(c, "AGREED BY RUSSIA AND UKRAINE", 0, 44, 22, ORANGE, a, BODY, True, track=2)))


def s7(c, lt, d, g):
    space(c, g)
    G = cam(BS2, (25, 30, 480), seg(lt, 0, d + 0.9)); orbit(c, G, g, 0.2 * seg(lt, 1, 2)); earth(c, G, g, HOT, 0.9)
    pop(c, 540, 1110, lt, 0.2, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))
    text(c, "SEND IT TO A FRIEND WHO FOLLOWS THE WAR", 540, 1215, 26, ICE, clamp(seg(lt, 0.3, 0.6)), BODY, True, track=2)


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -24) for s in starts[1:]]
    fx += [(starts[4] + 1.6, "crash", -22)]
    return fx


EP = {"voice": "wd_crimeabridge_en", "lines": LINES, "tempo": 1.1, "lead": 0.2, "gap": 0.25, "tail": 0.9, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.15, "sfx": sfx,
      "keys": ("russia", "ukraine", "drones", "missiles", "bridge", "crimean", "crimea", "2014", "traffic", "stopped", "commented",
               "second", "friday", "trains", "halted", "november", "road", "water", "moscow", "symbol", "control", "ceasefire", "pause")}
