"""DXB Explained v2 (3D dusk look): zero income tax, so who pays for Dubai? Facts and voice as dxb_tax."""
import math
from mk import *
from dxb import *
import d3
from mk_eps.dxb_tax import LINES

EPID = "dxb_tax4"
RED2 = hexc("#E0604A")


def payslip(c, x, y, k, zk):
    if k <= 0: return
    w, h = 640, 330
    dcard(c, x, y + 40 * (1 - k), w, h, k)
    yy = y + 40 * (1 - k)
    kicker(c, "Monthly payslip", x + 40, yy + 56, k)
    for i, (a, b, col) in enumerate((("Salary", "AED 20,000", IVORY2), ("Income tax", "AED 0", hexc("#6FE0CF")), ("You keep", "AED 20,000", GOLD3))):
        ry = yy + 126 + i * 68
        c.set_source_rgba(*GOLD2, 0.25 * k); c.rectangle(x + 40, ry + 22, w - 80, 1); c.fill()
        serif(c, a, x + 40, ry + 8, 38, IVORY2, k, "l"); serif(c, b, x + w - 40, ry + 8, 38, col, k, "r")
    if zk > 0:
        s = back(zk); c.save(); c.translate(x + w - 120, yy + h + 10); c.rotate(-0.12); c.scale(s, s)
        rrect(c, -120, -42, 240, 84, 16); c.set_source_rgba(*NAVY, 0.9 * zk); c.fill_preserve(); c.set_source_rgba(*hexc("#6FE0CF"), zk); c.set_line_width(4); c.stroke()
        serif(c, "0% tax", 0, 14, 44, hexc("#6FE0CF"), zk); c.restore()


def icon(c, kind, x, y, a):
    c.save(); c.translate(x, y); c.set_source_rgba(*GOLD3, a); c.set_line_width(3.5)
    if kind == "salik": c.rectangle(-26, -18, 5, 40); c.rectangle(21, -18, 5, 40); c.fill(); c.rectangle(-26, -22, 52, 6); c.fill(); c.move_to(-14, 8); c.line_to(14, 8); c.stroke()
    elif kind == "parking": rrect(c, -22, -24, 44, 48, 8); c.stroke(); serif(c, "P", 0, 13, 36, GOLD3, a)
    elif kind == "visa": rrect(c, -18, -26, 36, 52, 6); c.stroke(); c.arc(0, -4, 8, 0, 6.2832); c.stroke(); c.move_to(-9, 14); c.line_to(9, 14); c.stroke()
    elif kind == "licence": rrect(c, -26, -18, 52, 36, 6); c.stroke(); c.move_to(-16, -6); c.line_to(8, -6); c.move_to(-16, 4); c.line_to(2, 4); c.stroke(); c.arc(15, 8, 5, 0, 6.2832); c.fill()
    elif kind == "house": c.move_to(-24, 0); c.line_to(0, -24); c.line_to(24, 0); c.stroke(); c.rectangle(-17, 0, 34, 24); c.stroke()
    c.restore()


def s0(c, lt, d, g):
    k = eout(seg(lt, 0.5, 1.0)); zk = seg(lt, 1.4, 1.9)
    kq = [eout(seg(lt, d * 0.62 + i * 0.25, d * 0.62 + i * 0.25 + 0.4)) for i in range(2)]
    d3.bg(EPID, c, g, [(220, 520, 640, 330, k)] + [(170 + i * 400, 960, 340, 90, kq[i]) for i in range(2)])
    hero(c, "Dubai explained", "Zero income tax.", "So who pays?", lt, 200)
    payslip(c, 220, 520, k, zk)
    for i, s_ in enumerate(("Roads ?", "Metro ?")):
        if kq[i] > 0: dcard(c, 170 + i * 400, 960, 340, 90, kq[i], 45); serif(c, s_, 340 + i * 400, 1020, 42, IVORY2, kq[i])


def s1(c, lt, d, g):
    k = eout(seg(lt, 0.3, 0.7)); kp = eout(seg(lt, 1.0, 2.0))
    d3.bg(EPID, c, g, [(140, 250, 800, 420, k)])
    if k <= 0: return
    dcard(c, 140, 250, 800, 420, k); kicker(c, "Where Dubai's money comes from", 176, 302, k)
    serif(c, "Not oil", 176, 380, 68, GOLD3, k, "l")
    cx, cy, r = 760, 470, 120
    c.new_sub_path(); c.arc(cx, cy, r, 0, 6.2832); c.set_source_rgba(*MUTE2, 0.25 * k); c.set_line_width(34); c.stroke()
    c.new_sub_path(); c.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.06 * kp); c.set_source_rgba(*RED2, k); c.stroke()
    serif(c, "Oil", 176, 470, 38, IVORY2, k, "l", False); serif(c, "a small slice", 176, 520, 38, IVORY2, kp, "l", False)
    c.set_source_rgba(*RED2, k); c.arc(160 + 6, 458, 7, 0, 6.2832); c.fill()


def s2(c, lt, d, g):
    k = eout(seg(lt, 0.3, 0.8)); kl = eout(seg(lt, 1.3, 1.7))
    ax, ay = d3.anc(EPID, g, "salik")
    d3.bg(EPID, c, g, [(140, 250, 800, 230, k)] + ([(560, 980, 420, 112, kl)] if kl > 0 else []))
    if k > 0:
        dcard(c, 140, 250, 800, 230, k); kicker(c, "Most of it", 176, 302, k); serif(c, "Government fees", 176, 372, 62, GOLD3, k, "l")
        serif(c, "every time you use a service", 176, 424, 34, IVORY2, k, "l", False)
    if kl > 0: label(c, 560, 980, ax, ay, "Salik gate", "A toll every pass", kl, hexc("#6FD3FF"))


def s3(c, lt, d, g):
    items = [("salik", "Salik tolls"), ("parking", "Parking"), ("visa", "Visas"), ("licence", "Trade licences"), ("house", "Property sale  4%")]
    pos = [(80, 300), (560, 300), (80, 470), (560, 470), (80, 640)]
    ks = [eout(seg(lt, 0.2 + i * d * 0.15, 0.6 + i * d * 0.15)) for i in range(5)]
    rects = [(x, y, 440 if i < 4 else 920, 140, k) for (i, ((x, y), k)) in enumerate(zip(pos, ks)) if k > 0]
    d3.bg(EPID, c, g, rects)
    for i, ((kind, lab), (x, y), k) in enumerate(zip(items, pos, ks)):
        if k <= 0: continue
        w = 440 if i < 4 else 920
        dcard(c, x, y + 20 * (1 - k), w, 140, k, 24)
        icon(c, kind, x + 70, y + 70 + 20 * (1 - k), k)
        serif(c, lab, x + 130, y + 84 + 20 * (1 - k), 40, GOLD3 if i == 4 else IVORY2, k, "l")


def s4(c, lt, d, g):
    k1 = eout(seg(lt, 0.2, 0.6)); k2 = eout(seg(lt, d * 0.45, d * 0.45 + 0.4))
    v1 = 5 * eout(seg(lt, 0.3, 1.2)); v2 = 9 * eout(seg(lt, d * 0.45, d * 0.45 + 0.9))
    d3.bg(EPID, c, g, [(140, 300, 800, 220, k1), (140, 560, 800, 220, k2)])
    for (y, k, big, lab, col) in ((300, k1, f"{v1:.0f}%", "VAT on what you buy", GOLD3), (560, k2, f"{v2:.0f}%", "Corporate tax on bigger business profits", hexc("#6FE0CF"))):
        if k <= 0: continue
        dcard(c, 140, y, 800, 220, k); serif(c, big, 290, y + 140, 110, col, k); serif(c, lab, 430, y + 100, 36, IVORY2, k, "l", False)
        if "bigger" in lab: pass


def s5(c, lt, d, g):
    k = eout(seg(lt, 0.5, 1.0)) * (1 - eout(seg(lt, d - 2.8, d - 2.4))); kb = eout(seg(lt, 1.6, 2.1)); ks = seg(lt, d - 2.4, d - 1.8)
    d3.bg(EPID, c, g, ([(140, 250, 800, 260, k)] if k > 0 else []) + ([(280, 905, 520, 150, eout(ks))] if ks > 0 else []))
    if k > 0:
        dcard(c, 140, 250, 800, 260, k); kicker(c, "Not your salary", 540, 305, k, "c")
        if kb > 0: serif(c, "You pay when you", 540, 385, 56, IVORY2, kb * k); serif(c, "use the city", 540, 452, 56, GOLD3, kb * k)
    save2(c, ks, 980)


EP = {"voice": "dxb_tax", "lines": LINES, "tempo": 1.0, "lead": 0.2, "gap": 0.35, "tail": 1.0, "cap": DCAP2, "motes": False, "alive": False,
      "scenes": [s0, s1, s2, s3, s4, s5], "music": "m05_ambient_piano.mp3", "music_vol": 0.14,
      "sfx": lambda starts, durs: [(s - 0.15, "whoosh", -28) for s in starts[1:]],
      "keys": ("zero", "income", "tax", "oil", "fees", "salik", "parking", "visas", "licences", "vat", "corporate", "city")}


def FOOT(tm):
    """real Dubai footage (Mixkit free licence) for the hook, the place shots and the ending"""
    S, T = tm["starts"], tm["total"]
    return [(0.0, 3.5, "businessman-on-mobile-phone-in-dubai-street-8941.mp4", 1.0, "full", 0.55, 0.04),
            (3.5, S[1], "dubai-city-roads-with-traffic-28705.mp4", 0.0, "full", 0.5, 0.05),
            (S[5] + 2.5, T + 0.1, "night-view-of-burj-kalifa-and-the-city-of-dubai-39451.mp4", 0.0, "full", 0.5, 0.05)]


EP["foot"] = FOOT
