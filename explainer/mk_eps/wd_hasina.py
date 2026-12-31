"""World Decoded (GLOBE look): Sheikh Hasina's failed return from India to Bangladesh (Mon 28 Dec 2026) and the deadly clashes
and nationwide security operation that followed.
Sources dated 31 Dec 2026: Taipei Times World News Quick Take (Bangladesh: Security operation launched), Clash Report (citing Reuters,
00:51 GMT 31 Dec). Background checked on 30 Dec: Al Jazeera / Reuters, The Open Press, Kathmandu Post / Reuters; 29 Dec: The Daily Star,
Dhaka Stream, World Today Journal (citing NDTV, India Today, Reuters).
Facts used (each in 2+ of them): Hasina lived in India since her government fell in August 2024 after mass protests; sentenced to death
in absentia in November 2025, she denies the charges; on Monday she came to the Petrapole / Benapole border from India and could not enter
Bangladesh; at least 17 killed and nearly 200 injured in Monday's clashes across the country; nationwide joint operation by the army, police,
border guards and intelligence agencies, troops in five districts; Bangladesh seeks her extradition, India says the request needs legal
review / consideration.
Dropped: who blocked whom at the gate (accounts differ), the 'about 30 this month' figure (kept off screen to keep one number), the
cricketer's arrest, the 'staged drama' claim (one side's words, not needed)."""
import math, random
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop, barrier, xmark
from mk_eps.wd_aichips import badge, gc
from mk_eps.wd_finmissile import quote
from mk_eps.wd_glasses import court, gavel
from mk_eps.wd_unleader import chair
from mk_eps.wd_pollard import bust
from mk_eps.wd_irannavy import listdoc, eye
from mk_eps.wd_ustroops import soldier
from mk_eps.wd_starship import counter
from mk_eps.wd_newyear import tag_at


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=340)


LINES = ["Why did seventeen people die the day a former leader tried to go home?",
         "Sheikh Hasina led Bangladesh until her government fell in August 2024, after mass protests. Since then she has lived in India.",
         "Last year a Bangladesh court sentenced her to death in absentia, meaning without her there. She denies the charges.",
         "On Monday she came to the border from India, but could not cross into Bangladesh.",
         "Clashes broke out across the country. At least seventeen dead, nearly two hundred hurt.",
         "Now the army, police, border guards and intelligence agencies are running a nationwide security operation.",
         "Bangladesh wants India to extradite her, to hand her over. India says that needs legal review.",
         "So for now, she waits across the border. Send this to someone who follows world news."]

SKYB = hexc("#5AA9FF"); SLATE = hexc("#2C3646"); METAL = hexc("#C9D6E6"); INDB = hexc("#2F5A86")
DHAKA = (90.41, 23.81); DELHI = (77.21, 28.61); BENA = (88.90, 23.05); KOLK = (88.36, 22.57)
CLASH = [(89.82, 23.01), (89.50, 23.17), (89.21, 23.17), (90.41, 23.81), (91.83, 22.36), (89.56, 22.82), (88.60, 24.37), (90.40, 24.75), (91.87, 24.89)]
HOT = {"BGD": ORANGE, "IND": INDB}
FAR = (85, 22, 680, 540, 920)
SAS = (85.5, 24.5, 1900, 540, 1000)
WIDE = (84.5, 25.3, 1650, 540, 1010)
BGDZ = (90.2, 23.7, 6200, 540, 1010)
BORD = (88.85, 23.0, 11000, 540, 1000)


def wt(i, word, d):
    ws = LINES[i].split(); lens = [len(w) + 2 for w in ws]; tot = sum(lens); acc = 0
    key = word.strip(".,?!':").lower()
    for w, L in zip(ws, lens):
        if w.strip(".,?!':").lower() == key: return acc / tot * d * 0.94
        acc += L
    return 0.0


# ---------------- props ----------------
def crowd_dots(c, G, ll, lt, a, n=26, r=55, seed=3):
    """a small protest crowd: dots jostling around a place"""
    if a <= 0: return
    x0, y0, z = G.p(*ll)
    if z <= 0: return
    rr = random.Random(seed)
    for k in range(n):
        ang = rr.uniform(0, 6.283); rad = r * math.sqrt(rr.random())
        x = x0 + rad * math.cos(ang) + 4 * math.sin(lt * 5 + k); y = y0 + rad * math.sin(ang) + 3 * math.cos(lt * 4 + k * 1.3)
        c.new_sub_path(); c.arc(x, y, 5, 0, 6.2832); c.set_source_rgba(*ICE, a * (0.6 + 0.4 * math.sin(lt * 6 + k))); c.fill()


def mover(c, G, a_ll, b_ll, u, a, col=ICE, s=1.0):
    """a person token travelling along the great circle from a to b"""
    if a <= 0: return
    lo, la = gc(a_ll, b_ll, clamp(u)); x, y, z = G.p(lo, la)
    if z <= 0: return
    glow(c, x, y, 50 * s, col, 0.7 * a)
    bust(c, x, y - 4, 0.9 * s, a, col)


def bursts(c, G, pts, lt, t0, a=1.0, col=ICE):
    """clash flashes popping one after another at places on the map"""
    for k, ll in enumerate(pts):
        tk = t0 + k * 0.22
        if lt < tk: continue
        x, y, z = G.p(*ll)
        if z <= 0: continue
        u = ((lt - tk) * 0.9) % 1
        c.new_sub_path(); c.arc(x, y, 12 + 70 * u, 0, 6.2832); c.set_source_rgba(*col, (1 - u) * 0.85 * a); c.set_line_width(4); c.stroke()
        glow(c, x, y, 34, hexc("#FFD27A"), 0.8 * a); c.new_sub_path(); c.arc(x, y, 7, 0, 6.2832); c.set_source_rgba(*ICE, a); c.fill()


def police_badge(c, x, y, s, a):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, -52); c.line_to(44, -34); c.line_to(40, 14); c.curve_to(30, 38, 12, 50, 0, 58); c.curve_to(-12, 50, -30, 38, -40, 14); c.line_to(-44, -34); c.close_path()
    c.set_source_rgba(*SKYB, a); c.fill()
    c.save(); c.translate(0, 2)
    for k in range(5):
        an = -math.pi / 2 + k * 2 * math.pi / 5; an2 = an + math.pi / 5
        (c.move_to if k == 0 else c.line_to)(22 * math.cos(an), 22 * math.sin(an)); c.line_to(9 * math.cos(an2), 9 * math.sin(an2))
    c.close_path(); c.set_source_rgba(*ICE, a); c.fill(); c.restore()
    c.restore()


def force_tile(c, x, y, a, g, kind, label):
    if a <= 0: return
    glass(c, x - 100, y - 100, 200, 200, a, ORANGE)
    if kind == "army": soldier(c, x - 6, y + 34, 0.9, a, g, 0.0, hexc("#9DB37A"))
    elif kind == "police": police_badge(c, x, y - 12, 1.0, a)
    elif kind == "border":
        c.save(); c.translate(x - 60, y + 40); c.scale(0.6, 0.6); barrier(c, 0, 0, a, 1.0); c.restore()
    else: eye(c, x, y - 14, 1.05, a, g)
    font(c, GH, 22); sz = min(22, 22 * 176 / max(1, c.text_extents(label)[4]))
    text(c, label, x, y + 78, sz, ICE, a, GH)


def month_card(c, x, y, a, mon, year, sub, col=ORANGE):
    if a <= 0: return
    glass(c, x - 150, y - 110, 300, 220, a, col)
    text(c, mon, x, y - 42, 30, col, a, BODY, True, track=4)
    text(c, year, x, y + 38, 86, ICE, a, GH)
    text(c, sub, x, y + 84, 22, ICE, 0.85 * a, BODY, True, track=2)


def doc_on_arc(c, G, a_ll, b_ll, u, a, g):
    if a <= 0: return
    lo, la = gc(a_ll, b_ll, clamp(u)); x, y, z = G.p(lo, la)
    if z <= 0: return
    glow(c, x, y, 80, ICE, 0.35 * a)
    listdoc(c, x, y - 70 + 6 * math.sin(g * 3), 0.36, a, "REQUEST", rows=3, rot=-0.08 + 0.05 * math.sin(g * 2))


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, SAS, seg(lt, -0.2, 2.4))
    if G.R < 900: orbit(c, G, g, 0.22 * (1 - seg(lt, 0.2, 1.2)))
    earth(c, G, g, HOT, 1, lift=6 + 6 * seg(lt, 0.6, 2.0))
    great_arc(c, G, DELHI, BENA, 0.35 + 0.65 * seg(lt, 0.0, 1.6), 1, ICE)
    pin(c, G, *BENA, "", g, 1, col=ICE)
    bursts(c, G, CLASH, lt, 0.4, clamp(seg(lt, 0.3, 0.8)))
    tag_at(c, G, 90.3, 24.9, "BANGLADESH", clamp(seg(lt, 1.6, 2.0)), ORANGE, SPACE, 26, dx=60, dy=-150)
    tag_at(c, G, 79, 24, "INDIA", clamp(seg(lt, 1.8, 2.2)), ICE, SPACE, 26, dy=60)
    topfade(c, 620)
    hl(c, "17 DEAD AFTER", "ONE HOMECOMING", ORANGE, lt + 0.7)


def s1(c, lt, d, g):
    space(c, g)
    ts = wt(1, "since", d); ta = wt(1, "august", d); tp = wt(1, "protests.", d)
    G = cam(SAS, WIDE, seg(lt, 0, d))
    earth(c, G, g, HOT, 1, lift=8)
    pin(c, G, *DHAKA, "DHAKA", g, clamp(seg(lt, 0, 0.4)), side=1, dy=-120)
    crowd_dots(c, G, DHAKA, lt, clamp(seg(lt, tp - 0.6, tp - 0.2)) * (1 - seg(lt, ts, ts + 0.5)), r=60)
    great_arc(c, G, DHAKA, DELHI, seg(lt, ts - 0.1, ts + 1.4), 1, ICE)
    mover(c, G, DHAKA, DELHI, seg(lt, ts - 0.1, ts + 1.4), clamp(seg(lt, 0.2, 0.6)), ORANGE)
    pin(c, G, *DELHI, "NEW DELHI", g, clamp(seg(lt, ts + 1.2, ts + 1.6)), side=-1, dy=-120, col=ICE)
    topfade(c, 560)
    if lt < ts - 0.2: hl(c, "SHEIKH HASINA", "LED BANGLADESH", ORANGE, lt)
    else: hl(c, "SINCE 2024", "LIVING IN INDIA", SKYB, lt - ts + 0.2)
    fm = 1 - seg(lt, ts - 0.3, ts)
    pop(c, 540, 650, lt, ta - 0.3, lambda a: month_card(c, 0, 0, a * fm, "AUGUST", "2024", "GOVERNMENT FELL"))


def s2(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, 88 + lt * 0.4, -24)
    tdth = wt(2, "death", d); tab = wt(2, "absentia,", d); tdn = wt(2, "denies", d)
    court(c, 560, 1190, 0.82, clamp(seg(lt, 0, 0.4)))
    chair(c, 205, 1200, 0.55, clamp(seg(lt, tab - 0.5, tab - 0.1)), g, q=clamp(seg(lt, tab, tab + 0.4)))
    pop(c, 830, 1080, lt, 0.2, lambda a: gavel(c, 0, 0, 0.8, a, seg(lt, tdth - 0.3, tdth)))
    topfade(c, 560)
    hl(c, "A COURT RULING", "DEATH SENTENCE", ORANGE, lt)
    fb = 1 - seg(lt, tdn - 0.5, tdn - 0.2)
    pop(c, 300, 650, lt, 0.3, lambda a: month_card(c, 0, 0, a * fb, "NOVEMBER", "2025", "LAST YEAR", SKYB))
    pop(c, 700, 650, lt, tab - 0.3, lambda a: (badge(c, "IN ABSENTIA", 0, -40, a * fb, ORANGE, 32), badge(c, "WITHOUT HER THERE", 0, 40, a * fb, ICE, 28)))
    pop(c, 540, 660, lt, tdn - 0.2, lambda a: quote(c, 0, 0, 800, "HASINA", "DENIES", "THE CHARGES", a, ORANGE))


def s3(c, lt, d, g):
    space(c, g)
    G = cam((86.5, 24.0, 3200, 540, 1000), BORD, seg(lt, 0, 1.8))
    earth(c, G, g, HOT, 1, lift=8)
    tc = wt(3, "could", d)
    u = seg(lt, 0.4, tc - 0.1)
    mover(c, G, KOLK, BENA, 0.97 * u, 1, ICE, 1.3)
    bx, by, bz = G.p(*BENA)
    if bz > 0:
        c.save(); c.translate(bx + 30, by + 40); barrier(c, 0, 0, clamp(seg(lt, 0.8, 1.2)), 1.0); c.restore()
        xmark(c, bx + 90, by - 150, 46, clamp(seg(lt, tc, tc + 0.3)), ICE)
    tag_at(c, G, 88.45, 23.2, "INDIA", clamp(seg(lt, 1.2, 1.6)), ICE, SPACE, 26, dx=-130)
    tag_at(c, G, 89.35, 22.9, "BANGLADESH", clamp(seg(lt, 1.3, 1.7)), hexc("#0E1A2B"), ORANGE, 26, dx=60)
    topfade(c, 560)
    hl(c, "MONDAY", "AT THE BORDER", ORANGE, lt)
    pop(c, 540, 600, lt, tc - 0.2, lambda a: badge(c, "COULD NOT CROSS", 0, 0, a, ICE, 34))


def s4(c, lt, d, g):
    space(c, g)
    G = cam((90.0, 23.9, 5000, 540, 1060), BGDZ, seg(lt, 0, d))
    earth(c, G, g, HOT, 1, lift=8)
    td = wt(4, "dead,", d); th = wt(4, "hurt.", d)
    bursts(c, G, CLASH, lt, 0.1)
    topfade(c, 560)
    hl(c, "CLASHES", "ACROSS THE COUNTRY", ORANGE, lt)
    v1 = int(17 * ease(seg(lt, td - 0.7, td + 0.3)))
    v2 = int(200 * ease(seg(lt, th - 0.7, th + 0.4)))
    pop(c, 320, 640, lt, td - 0.8, lambda a: counter(c, 0, 0, "DEAD (AT LEAST)", v1, a, ORANGE, 300))
    pop(c, 740, 640, lt, th - 0.8, lambda a: counter(c, 0, 0, "HURT (NEARLY)", v2, a, ICE, 300))


def s5(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, 90 + lt * 0.4, -22)
    ka = clamp(seg(lt, 0.1, 0.5))
    for k in range(6):   # troops marching across the planet edge
        x1 = (lt * 110 + k * 190) % 1150 - 60
        soldier(c, x1, 1200, 1.35, ka, g + k, 1.0, hexc("#9DB37A"))
    kinds = [("army", "ARMY", "army,"), ("police", "POLICE", "police,"), ("border", "BORDER GUARDS", "border"), ("intel", "INTELLIGENCE", "intelligence")]
    for k, (kind, lab, w) in enumerate(kinds):
        t0 = wt(5, w, d) - 0.2
        pop(c, 190 + k * 233, 720, lt, t0, lambda a, kind=kind, lab=lab: force_tile(c, 0, 0, a, g, kind, lab))
    tn = wt(5, "nationwide", d)
    pop(c, 540, 930, lt, tn - 0.2, lambda a: badge(c, "TROOPS IN 5 DISTRICTS", 0, 0, a, ORANGE, 32))
    topfade(c, 560)
    hl(c, "A NATIONWIDE", "SECURITY OPERATION", ORANGE, lt)


def s6(c, lt, d, g):
    space(c, g)
    G = cam((88, 24.5, 1900, 540, 980), WIDE, seg(lt, 0, d))
    earth(c, G, g, HOT, 1, lift=8)
    te = wt(6, "extradite", d); ti = wt(6, "says", d)
    pin(c, G, *DHAKA, "", g, 1)
    pin(c, G, *DELHI, "", g, 1, col=ICE)
    great_arc(c, G, DHAKA, DELHI, seg(lt, 0.0, 1.0), 0.8, ICE)
    doc_on_arc(c, G, DHAKA, DELHI, seg(lt, 0.3, te + 0.8), clamp(seg(lt, 0.2, 0.5)), g)
    topfade(c, 560)
    hl(c, "BANGLADESH", "WANTS HER BACK", ORANGE, lt)
    pop(c, 540, 610, lt, te - 0.2, lambda a: badge(c, "EXTRADITE = HAND HER OVER", 0, 0, a, ICE, 30))
    pop(c, 540, 1090, lt, ti - 0.3, lambda a: quote(c, 0, 0, 760, "INDIA SAYS", "IT NEEDS", "LEGAL REVIEW", a, SKYB))


def s7(c, lt, d, g):
    space(c, g)
    ts = wt(7, "send", d)
    G = cam(BORD, (82, 21, 470, 540, 900), seg(lt, 0.2, d - 0.6))
    if G.R < 900: orbit(c, G, g, 0.25 * seg(lt, d - 1.8, d - 0.8))
    earth(c, G, g, HOT, 1, lift=6)
    great_arc(c, G, DELHI, BENA, 1, 0.6 * seg(lt, 0.8, 1.6), ICE)
    pin(c, G, *BENA, "", g, 1, col=ICE)
    if G.R > 3000: mover(c, G, KOLK, BENA, 0.97, 1, ICE, 1.3)
    topfade(c, 600)
    if lt < ts - 0.3: hl(c, "FOR NOW", "SHE WAITS IN INDIA", SKYB, lt)
    else: hl(c, "SEND THIS TO SOMEONE", "WHO FOLLOWS THE NEWS", ORANGE, lt - ts + 0.3)
    pop(c, 540, 1130, lt, d - 1.5, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -27) for s in starts[1:8]]
    fx += [(starts[2] + wt(2, "death", durs[2]), "stomp", -31),
           (starts[3] + wt(3, "could", durs[3]), "crack", -32),
           (starts[4] + wt(4, "dead,", durs[4]), "thunder", -32),
           (starts[7] + durs[7] - 1.3, "chest", -28)]
    return fx


EP = {"voice": "wd_hasina_en", "lines": LINES, "tempo": 1.12, "lead": 0.2, "gap": 0.15, "tail": 1.4, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m05_ambient_piano.mp3", "music_vol": 0.11, "sfx": sfx,
      "keys": ("seventeen", "die", "former", "leader", "home?", "hasina", "bangladesh", "august", "2024,", "protests.", "india.",
               "death", "absentia,", "without", "denies", "monday", "border", "cross", "clashes", "seventeen", "two", "hundred",
               "army,", "police,", "border", "intelligence", "nationwide", "extradite", "hand", "legal", "review.", "waits", "send")}
