"""DXB Explained v2: DIFC, the part of Dubai with its own English language courts. Remake of the proven
@mattkarevan DIFC reel (18.5K shares). Facts: Wikipedia DIFC and DIFC Courts pages (established 2004; own civil and
commercial laws, largely drawn from English law, distinct from the wider UAE; independent English language common law
courts; own regulator, the Dubai Financial Services Authority; a hub for the Middle East, Africa and South Asia),
DIFC Courts official site, Dubai Law No. 12 of 2004."""
from mk import *
from dxb import *
import d3

EPID = "dxb_difc"
LINES = ["There is a part of Dubai with its own courts and its own laws, and they work in English.",
         "It's DIFC, the Dubai International Financial Centre, set up in 2004.",
         "Its civil and commercial laws are largely based on English law, separate from the rest of the UAE.",
         "It has its own English language common law courts, and its own financial regulator.",
         "It was built to make global banks and companies feel at home, a hub for the Middle East, Africa and South Asia.",
         "Same city, a different legal system. Save this, and share it with someone who works in DIFC."]


def s0(c, lt, d, g):
    k1, k2, k3 = (eout(seg(lt, t0, t0 + 0.4)) for t0 in (1.6, 2.4, 3.6))
    d3.bg(EPID, c, g, [(150, 640, 780, 100, max(k1, k2, k3))] if k1 > 0 else [])
    hero(c, "Dubai explained", "Its own courts.", "Its own laws.", lt, 230)
    if k1 > 0:
        dcard(c, 150, 640, 780, 100, k1, 22)
        for x, k, s_ in ((250, k1, "Courts"), (540, k2, "Laws"), (830, k3, "In English")):
            if k > 0: c.arc(x - 70 - (10 if s_ == "In English" else 0), 690, 7, 0, 6.2832); c.set_source_rgba(*GOLD2, k); c.fill(); serif(c, s_, x, 702, 42, IVORY2, k)


def s1(c, lt, d, g):
    k = eout(seg(lt, 0.6, 1.1)); kb = eout(seg(lt, d * 0.6, d * 0.6 + 0.4))
    d3.bg(EPID, c, g, [(140, 250, 800, 250, k)])
    if k > 0:
        dcard(c, 140, 250, 800, 250, k); kicker(c, "Dubai International Financial Centre", 176, 302, k)
        serif(c, "DIFC", 176, 392, 96, GOLD3, k, "l")
        if kb > 0: serif(c, "Set up in 2004", 176, 456, 38, IVORY2, kb, "l", False)


def s2(c, lt, d, g):
    ka = eout(seg(lt, 0.5, 1.0)); kb = eout(seg(lt, d * 0.62, d * 0.62 + 0.4))
    d3.bg(EPID, c, g, [(60, 250, 470, 270, ka), (550, 250, 470, 270, kb)])
    for (x, k, kick, big, sub, col) in ((60, ka, "Inside DIFC", "English law", "as the base for civil and commercial law", GOLD3), (550, kb, "Rest of the UAE", "UAE law", "a separate system", MUTE2)):
        if k <= 0: continue
        dcard(c, x, 250, 470, 270, k, gold=(x < 100)); kicker(c, kick, x + 32, 302, k); serif(c, big, x + 32, 372, 56, col, k, "l")
        words = sub.split(); l1 = " ".join(words[:4]); l2 = " ".join(words[4:])
        serif(c, l1, x + 32, 426, 30, IVORY2, k, "l", False)
        if l2: serif(c, l2, x + 32, 466, 30, IVORY2, k, "l", False)


def s3(c, lt, d, g):
    k1 = eout(seg(lt, 1.2, 1.6)); k2 = eout(seg(lt, d * 0.62, d * 0.62 + 0.4))
    labs = []
    if k1 > 0: ax, ay = d3.anc(EPID, g, "courts"); labs.append((90, 360, ax, ay, "DIFC Courts", "English language, common law", k1, GOLD2))
    if k2 > 0: bx, by = d3.anc(EPID, g, "dfsa"); labs.append((440, 1040, bx, by, "Own regulator", "The DFSA", k2, hexc("#7FA8D8")))
    d3.bg(EPID, c, g, [(l[0], l[1], max(300, 24 * len(l[4]) + 70), 112, l[6]) for l in labs])
    for l in labs: label(c, *l)


def s4(c, lt, d, g):
    k = eout(seg(lt, 0.5, 1.0)); ks = [eout(seg(lt, d * f, d * f + 0.35)) for f in (0.62, 0.74, 0.86)]
    d3.bg(EPID, c, g, [(140, 250, 800, 300, k)])
    if k > 0:
        dcard(c, 140, 250, 800, 300, k); kicker(c, "Built for global banks and companies", 176, 302, k)
        serif(c, "A hub for", 176, 372, 56, GOLD3, k, "l")
        for i, (s_, kk) in enumerate(zip(("Middle East", "Africa", "South Asia"), ks)):
            if kk <= 0: continue
            x = 176 + i * 250; rrect(c, x, 410, 230, 62, 31); c.set_source_rgba(*GOLD2, 0.18 * kk); c.fill_preserve(); c.set_source_rgba(*GOLD2, kk); c.set_line_width(1.5); c.stroke()
            serif(c, s_, x + 115, 452, 32, IVORY2, kk)


def s5(c, lt, d, g):
    k = eout(seg(lt, 0.4, 0.9)) * (1 - eout(seg(lt, d - 2.8, d - 2.4))); ks = seg(lt, d - 2.4, d - 1.8)
    d3.bg(EPID, c, g, ([(170, 250, 740, 200, k)] if k > 0 else []) + ([(280, 905, 520, 150, eout(ks))] if ks > 0 else []))
    if k > 0:
        dcard(c, 170, 250, 740, 200, k); kicker(c, "Same city", 540, 305, k, "c")
        serif(c, "A different legal system", 540, 385, 56, GOLD3, k)
    save2(c, ks, 980)


EP = {"voice": "dxb_difc", "lines": LINES, "tempo": 1.0, "lead": 0.2, "gap": 0.35, "tail": 1.0, "cap": DCAP2, "motes": False, "alive": False,
      "scenes": [s0, s1, s2, s3, s4, s5], "music": "m05_ambient_piano.mp3", "music_vol": 0.14,
      "sfx": lambda starts, durs: [(s - 0.15, "whoosh", -28) for s in starts[1:]],
      "keys": ("courts", "laws", "english", "difc", "2004", "common", "regulator", "banks", "hub", "legal")}


def FOOT(tm):
    """real Dubai footage (Mixkit free licence) for the hook, the place shots and the ending"""
    S, T = tm["starts"], tm["total"]
    return [(0.0, S[1], "city-street-traffic-and-burj-khalifa-in-background-20116.mp4", 0.5, "full", 0.55, 0.05),
            (S[4], S[4] + 3.8, "dubai-businessman-in-sunglasses-on-mobile-phone-8972.mp4", 2.0, "full", 0.5, 0.04),
            (S[5] + 2.0, T + 0.1, "city-buildings-and-burj-khalifa-at-night-20118.mp4", 0.0, "full", 0.55, 0.05)]


EP["foot"] = FOOT
