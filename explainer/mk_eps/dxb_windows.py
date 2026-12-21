"""DXB Explained v2: who cleans the Burj Khalifa's windows. Proven topic (27M, 20M, 15M view reels on Burj window
cleaning; owner picked it 21 Dec 2026). Facts: Khaleej Times/AFP (twelve 13 tonne machines carry up to 36 cleaners,
soapy water and squeegees, about 24,000 windows, three months top to bottom), Gulf News (cradles slide out on rails,
rope access for the very top, cycle repeats), Cox Gomyl (machines hidden in the building)."""
from dxbkit import *

EPID = "dxb_windows"
LINES = ["The Burj Khalifa has about 24,000 windows. So who cleans them?",
         "Machines hidden inside the tower slide out on rails, and carry the cleaners down the glass.",
         "Twelve of them, about 13 tonnes each, with up to 36 cleaners using squeegees and soapy water.",
         "Near the very top, where the machines can't reach, climbers clean on ropes.",
         "One full clean, top to bottom, takes about three months.",
         "And when they finish, they start again. Save this, and share it with someone who hates cleaning windows."]
ORANGE = hexc("#FF9A4A")


def s0(c, lt, d, g):
    n = int(24000 * eout(seg(lt, 0.3, 2.2))); k = eout(seg(lt, 1.6, 2.0))
    paint(EPID, c, g, rects=[(300, 640, 480, 150, k)])
    hero(c, "Burj Khalifa", f"{n:,}", "windows", lt, 230)
    chip(c, 540, 715, "Who cleans them?", "", k, 480, 150)


def s1(c, lt, d, g):
    k = eout(seg(lt, 1.4, 1.9))
    paint(EPID, c, g, [lab(EPID, g, "cradle", 520, 1000, "Cleaning cradle", "Slides out on rails", k, ORANGE)])


def s2(c, lt, d, g):
    ks = [eout(seg(lt, d * f, d * f + 0.4)) for f in (0.05, 0.3, 0.55)]
    rects = [(60 + i * 330, 250, 300, 190, ks[i]) for i in range(3)]
    paint(EPID, c, g, rects=rects)
    for i, (big, lab_) in enumerate((("12", "machines"), ("13 t", "each"), ("36", "cleaners"))):
        if ks[i] <= 0: continue
        x = 60 + i * 330; dcard(c, x, 250, 300, 190, ks[i]); serif(c, big, x + 150, 350, 76, GOLD3 if i != 2 else ORANGE, ks[i]); small(c, lab_, x + 150, 400, 17, MUTE2, ks[i], "c", 4)
    kb = eout(seg(lt, d * 0.75, d * 0.75 + 0.4))
    if kb > 0: dcard(c, 190, 470, 700, 90, kb, 22); serif(c, "Squeegees and soapy water", 540, 528, 40, IVORY2, kb)


def s3(c, lt, d, g):
    k = eout(seg(lt, 1.0, 1.5))
    paint(EPID, c, g, [lab(EPID, g, "climber", 80, 1000, "Rope access", "Where machines can't reach", k, ORANGE)])


def s4(c, lt, d, g):
    k = eout(seg(lt, 0.3, 0.8)); m = 3 * eout(seg(lt, 0.5, d - 0.3))
    paint(EPID, c, g, rects=[(140, 250, 800, 230, k)])
    info(c, 140, 250, 800, 230, k, "One full clean", f"{max(0.1, m):.1f} months" if m < 2.95 else "3 months", "top to bottom")


def s5(c, lt, d, g):
    k = eout(seg(lt, 0.4, 0.9)) * (1 - eout(seg(lt, d - 2.8, d - 2.4))); ks = seg(lt, d - 2.4, d - 1.8)
    paint(EPID, c, g, rects=[(170, 250, 740, 200, k)], save=ks)
    if k > 0:
        dcard(c, 170, 250, 740, 200, k); kicker(c, "And then", 540, 305, k, "c"); serif(c, "They start again", 540, 385, 60, GOLD3, k)
        a0 = g * 2.0; c.set_source_rgba(*GOLD3, k); c.set_line_width(4); c.new_sub_path(); c.arc(540, 520, 40, a0, a0 + 5.2); c.stroke()
    save2(c, ks, 980)


EP = ep("dxb_windows", LINES, [s0, s1, s2, s3, s4, s5], ("24,000", "windows", "machines", "rails", "twelve", "13", "36", "cleaners", "climbers", "ropes", "three", "months", "again"))


def FOOT(tm):
    """real Dubai footage (Mixkit free licence) for the hook, the place shots and the ending"""
    S, T = tm["starts"], tm["total"]
    return [(0.0, S[1], "burj-khalifa-skyscraper-time-lapse-31033.mp4", 0.0, "full", 0.5, 0.06),
            (S[4], S[5], "dubai-burj-khalifa-tower-time-lapse-20109.mp4", 2.0, "full", 0.5, 0.05),
            (S[5], T + 0.1, "burj-khalifa-lit-up-at-night-in-the-city-36290.mp4", 0.0, "full", 0.5, 0.04)]


EP["foot"] = FOOT
