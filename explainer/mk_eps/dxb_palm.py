"""DXB Explained v2: why the Palm Jumeirah doesn't wash away. Remake of the proven @sellingdxb_team Palm breakwater reel
(1,737 shares). Facts: CNN and Wikipedia (no concrete or steel in the base, sand and rock only), propertyfinder and
dubizzle (11 km crescent breakwater, about 7 million tonnes of rock, about 94 million cubic metres of sand), Gulf News
(each rock placed by crane, signed off by a diver and given a GPS coordinate; sand sprayed by dredgers, called
rainbowing), Interesting Engineering (rock from the Hajar mountains, breakwater shields the fronds from waves),
slideshare project notes (sand vibro compacted)."""
from mk import *
from dxb import *
import d3

EPID = "dxb_palm"
LINES = ["The Palm Jumeirah was built in the sea, with no concrete and no steel underneath. So why doesn't it wash away?",
         "First came the wall. An 11 kilometre crescent, made of about 7 million tonnes of mountain rock.",
         "Each rock was placed by crane, checked by a diver, and given a GPS position.",
         "Then ships sprayed sand from the seabed in giant arcs. It's called rainbowing. About 94 million cubic metres.",
         "The sand was then shaken and pressed tight, so it would not sink.",
         "The crescent takes the waves, so the fronds stay calm. Save this, and share it with someone on the Palm."]


def info(c, x, y, w, h, a, kick, big, sub=None, col=None):
    if a <= 0: return
    dcard(c, x, y, w, h, a); kicker(c, kick, x + 36, y + 52, a)
    serif(c, big, x + 36, y + 120, 62, col or GOLD3, a, "l")
    if sub: serif(c, sub, x + 36, y + 172, 34, IVORY2, a, "l", False)


def s0(c, lt, d, g):
    k1, k2 = eout(seg(lt, 1.6, 2.0)), eout(seg(lt, 2.3, 2.7))
    d3.bg(EPID, c, g, [(120, 1060, 400, 120, k1), (560, 1060, 400, 120, k2)])
    hero(c, "Palm Jumeirah", "Why doesn't it", "wash away?", lt, 230)
    for (x, k, s_) in ((120, k1, "No concrete"), (560, k2, "No steel")):
        if k <= 0: continue
        dcard(c, x, 1060, 400, 120, k, 22); serif(c, s_, x + 200, 1136, 48, IVORY2, k)


def s1(c, lt, d, g):
    k = eout(seg(lt, 0.8, 1.3)); v = 7 * eout(seg(lt, 1.2, d * 0.85)); kc = eout(seg(lt, d * 0.45, d * 0.45 + 0.4))
    d3.bg(EPID, c, g, [(140, 250, 800, 230, k)])
    info(c, 140, 250, 800, 230, k, "The breakwater", "11 km of rock", f"about {v:.1f} million tonnes" if v < 6.95 else "about 7 million tonnes")
    if kc > 0:
        ax, ay = d3.anc(EPID, g, "crest"); label(c, 120, 720, ax, ay, "Mountain rock", "From the Hajar mountains", kc, GOLD2)


def s2(c, lt, d, g):
    ka = eout(seg(lt, 0.4, 0.8)); kb = eout(seg(lt, d * 0.4, d * 0.4 + 0.3)); kc = eout(seg(lt, d * 0.72, d * 0.72 + 0.3))
    d3.bg(EPID, c, g, [(140, 250, 800, 300, ka)])
    if ka > 0:
        dcard(c, 140, 250, 800, 300, ka); kicker(c, "One rock at a time", 176, 302, ka)
        for i, (s_, k) in enumerate((("Placed by crane", ka), ("Checked by a diver", kb), ("Given a GPS position", kc))):
            if k <= 0: continue
            y = 362 + i * 62; c.arc(196, y - 12, 14, 0, 6.2832); c.set_source_rgba(*GOLD2, k); c.fill()
            small(c, str(i + 1), 196, y - 5, 16, NAVY, k, "c", 0); serif(c, s_, 226, y, 40, IVORY2, k, "l")
    if kc > 0:
        ax, ay = d3.anc(EPID, g, "rock"); pulse = (g * 1.2) % 1
        c.new_sub_path(); c.arc(ax, ay, 20 + 70 * pulse, 0, 6.2832); c.set_source_rgba(*GOLD3, (1 - pulse) * kc); c.set_line_width(3); c.stroke()
        small(c, "25.11 N  55.14 E", ax, ay - 40, 18, GOLD3, kc, "c", 3)


def s3(c, lt, d, g):
    k = eout(seg(lt, 0.6, 1.1)); kr = eout(seg(lt, d * 0.38, d * 0.38 + 0.4)); v = 94 * eout(seg(lt, d * 0.55, d - 0.4))
    d3.bg(EPID, c, g, [(140, 250, 800, 230, k)])
    info(c, 140, 250, 800, 230, k, "Sand from the seabed", "Rainbowing" if kr > 0 else "Sprayed in arcs", f"about {v:.0f} million m³" if v > 1 else None)
    ka = eout(seg(lt, 1.0, 1.4)) * (1 - eout(seg(lt, d - 0.6, d - 0.2)))
    if ka > 0:
        ax, ay = d3.anc(EPID, g, "ship"); label(c, 90, 1000, ax, ay, "Dredger", "Sprays sand in an arc", ka, hexc("#E87A5D"))


def s4(c, lt, d, g):
    k = eout(seg(lt, 0.3, 0.8))
    d3.bg(EPID, c, g, [(140, 250, 800, 230, k)])
    info(c, 140, 250, 800, 230, k, "Compaction", "Shaken and pressed", "so the sand will not sink")
    ax, ay = d3.anc(EPID, g, "frond")
    for j in range(3):
        u = (g * 1.4 + j / 3) % 1; c.new_sub_path(); c.arc(ax, ay, 30 + 170 * u, 0, 6.2832); c.set_source_rgba(*GOLD3, (1 - u) * 0.8 * k); c.set_line_width(3); c.stroke()


def s5(c, lt, d, g):
    k1 = eout(seg(lt, 0.4, 0.8)) * (1 - eout(seg(lt, d - 3.0, d - 2.6))); k2 = eout(seg(lt, 1.6, 2.0)) * (1 - eout(seg(lt, d - 3.0, d - 2.6)))
    ks = seg(lt, d - 2.4, d - 1.8)
    rects = []
    labs = []
    if d3.in_foot(EPID, g): k1 = k2 = 0
    if k1 > 0: ax, ay = d3.anc(EPID, g, "crest"); labs.append((120, 330, ax, ay, "Takes the waves", "The crescent", k1, hexc("#7FC8E8")))
    if k2 > 0: bx, by = d3.anc(EPID, g, "frond"); labs.append((560, 1080, bx, by, "Calm water", "The fronds", k2, GOLD2))
    for l in labs: rects.append((l[0], l[1], max(300, 24 * len(l[4]) + 70), 112, l[6]))
    if ks > 0: rects.append((280, 905, 520, 150, eout(ks)))
    d3.bg(EPID, c, g, rects)
    for l in labs: label(c, *l)
    save2(c, ks, 980)


EP = {"voice": "dxb_palm", "lines": LINES, "tempo": 1.0, "lead": 0.2, "gap": 0.3, "tail": 1.0, "cap": DCAP2, "motes": False, "alive": False,
      "scenes": [s0, s1, s2, s3, s4, s5], "music": "m05_ambient_piano.mp3", "music_vol": 0.14,
      "sfx": lambda starts, durs: [(s - 0.15, "whoosh", -28) for s in starts[1:]],
      "keys": ("palm", "concrete", "steel", "wall", "crescent", "rock", "crane", "diver", "gps", "sand", "rainbowing", "waves", "fronds")}


def FOOT(tm):
    """real Dubai footage (Mixkit free licence) for the hook, the place shots and the ending"""
    S, T = tm["starts"], tm["total"]
    return [(0.0, 4.0, "landscape-of-the-palm-jumeirah-in-dubai-30985.mp4", 0.0, "full", 0.5, 0.05),
            (S[5] + 3.0, T + 0.1, "the-palm-jumeirah-landscape-at-night-30980.mp4", 0.0, "full", 0.5, 0.05)]


EP["foot"] = FOOT
