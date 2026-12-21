"""DXB Explained v2: why Dubai Police drives supercars. Proven topic (Dubai Police supercar reels, about 1.8M views).
Facts: Dubai Police began adding supercars around 2013 (Lamborghini Aventador, then Bugatti Veyron, Aston Martin One 77
and others) (The National, Gulf News, CNN); they are parked at tourist hotspots such as the Burj Khalifa, Dubai Mall,
Downtown and Jumeirah Beach Road, used for community outreach and image rather than high speed pursuits (Dubai Police
statements via Gulf News, Khaleej Times); daily policing uses regular patrol cars."""
from dxbkit import *

EPID = "dxb_police"
LINES = ["Why does Dubai Police drive a Bugatti?",
         "Not to chase criminals. The supercars don't do high speed pursuits.",
         "They're parked at tourist spots, like the Burj Khalifa, Dubai Mall and Jumeirah Beach.",
         "The fleet grew from around 2013, with cars like the Lamborghini Aventador, the Bugatti Veyron and the Aston Martin One 77.",
         "The idea is to make the police approachable, and show Dubai's image to the world.",
         "Everyday policing still uses regular patrol cars. Save this, and share it with a car lover."]
GRN = hexc("#3CC36A")


def s0(c, lt, d, g):
    paint(EPID, c, g, rects=[])
    hero(c, "Dubai Police", "Why a Bugatti?", "", lt, 230)


def s1(c, lt, d, g):
    k = eout(seg(lt, 0.4, 0.9))
    paint(EPID, c, g, rects=[(140, 250, 800, 230, k)])
    info(c, 140, 250, 800, 230, k, "Not for chases", "No high speed", "pursuits in these cars")


def s2(c, lt, d, g):
    r = [eout(seg(lt, 0.4 + i * (d * 0.22), 0.8 + i * (d * 0.22))) for i in range(3)]
    paint(EPID, c, g, rects=[(140, 250, 800, 330, r[0])])
    if r[0] <= 0: return
    dcard(c, 140, 250, 800, 330, r[0]); kicker(c, "Parked at", 180, 302, r[0])
    for i, n in enumerate(("Burj Khalifa", "Dubai Mall", "Jumeirah Beach")):
        if r[i] > 0: serif(c, n, 180, 380 + i * 70, 46, GOLD3 if i == 0 else IVORY2, r[i], "l")


def s3(c, lt, d, g):
    k = eout(seg(lt, 0.3, 0.8)); r = [eout(seg(lt, d * (0.3 + i * 0.2), d * (0.3 + i * 0.2) + 0.4)) for i in range(3)]
    paint(EPID, c, g, rects=[(140, 250, 800, 380, k)])
    if k <= 0: return
    dcard(c, 140, 250, 800, 380, k); kicker(c, "The fleet, since about 2013", 180, 302, k)
    for i, (n, m) in enumerate((("Lamborghini", "Aventador"), ("Bugatti", "Veyron"), ("Aston Martin", "One 77"))):
        if r[i] <= 0: continue
        y = 380 + i * 82; serif(c, n, 180, y, 42, IVORY2, r[i], "l"); serif(c, m, 900, y, 42, GOLD3, r[i], "r")


def s4(c, lt, d, g):
    k = eout(seg(lt, 0.4, 0.9)); kb = eout(seg(lt, d * 0.5, d * 0.5 + 0.4))
    paint(EPID, c, g, rects=[(140, 250, 800, 230, k), (240, 1000, 600, 130, kb)])
    info(c, 140, 250, 800, 230, k, "The idea", "Approachable", "people stop, talk and take photos")
    chip(c, 540, 1065, "Dubai's image", "shown to the world", kb, 600, 130)


def s5(c, lt, d, g):
    k = eout(seg(lt, 0.5, 1.0)) * (1 - eout(seg(lt, d - 2.8, d - 2.4))); ks = seg(lt, d - 2.4, d - 1.8); kl = eout(seg(lt, 1.0, 1.4)) * (1 - eout(seg(lt, d - 2.8, d - 2.4)))
    paint(EPID, c, g, [lab(EPID, g, "patrol", 560, 760, "Patrol car", "Everyday policing", kl, GRN)], rects=[(170, 250, 740, 200, k)], save=ks)
    if k > 0: dcard(c, 170, 250, 740, 200, k); kicker(c, "Real work", 540, 305, k, "c"); serif(c, "Regular patrol cars", 540, 385, 56, GOLD3, k)
    save2(c, ks, 980)


EP = ep("dxb_police", LINES, [s0, s1, s2, s3, s4, s5], ("police", "bugatti", "chase", "pursuits", "tourist", "burj", "mall", "jumeirah", "2013", "aventador", "veyron", "one", "approachable", "image", "patrol"))
