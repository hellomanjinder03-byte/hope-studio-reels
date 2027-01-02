"""World Decoded (GLOBE look): explosions over Dubai as the US and Israel strike Iran again (overnight 1 to 2 Jan 2027).
Sources dated 2 Jan 2027: Free Malaysia Today / AFP (Dubai explosions, UAE two missile threats, phone alert, stay indoors, US level 4 UAE
travel advisory, war began late February, ceasefire April; headlines: Trump says attacks may have hit the supreme leader, Saudi shot down
five ballistic missiles fired from Iran, Dubai airport delays and cancellations), Seoul Economic Daily (NYT / AFP: explosions in Dubai,
phone alerts at least twice, shelter indoors, Jordan responding), Anadolu morning briefing (new strikes early Saturday, Iran missiles at
Israel, Israel closes schools and flights, Trump news conference Saturday at Mar a Lago, Saudi calls for an end), SCMP (new strikes
Saturday, explosions in Tehran, Iran missiles at Israel, alerts in the UAE, Saudi Arabia, Bahrain, Iraq, break months of relative quiet),
Times of Israel live blog 2 Jan (Trump says 50-50 chance supreme leader killed), TLDR Daily News (Dubai airport grounded planes about
4:20 am, Saudi five missiles, 10 month lull in a war that began February 2026, Trump news conference).
Also read (dated 1 Jan US time): CBS News, TWZ.
Dropped (one source today or unclear): the MOAB on a Hormuz island, named targets in Tehran, Jalili's death, Bahrain skyscraper, Kuwait."""
import math, random
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop, xmark, boom
from mk_eps.wd_aichips import badge, gc
from mk_eps.wd_irannavy import stamp
from mk_eps.wd_starship import counter
from mk_eps.wd_newyear import tag_at
from mk_eps.wd_pollard import bust
from mk_eps.wd_ukrmissile import bmissile
from mk_eps.wd_gpsspoof import airliner
from mk_eps.wd_finmissile import quote


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=340)


LINES = ["Why did explosions wake people up in Dubai this morning?",
         "Overnight, the US and Israel launched new strikes on Iran. Blasts were reported in Tehran and other cities.",
         "Trump says there's a fifty fifty chance Iran's supreme leader, the country's top ruler, was killed. Nothing is confirmed.",
         "Iran fired missiles back at Israel. Saudi Arabia says it shot down five missiles fired from Iran.",
         "In the UAE, air defences, systems that shoot missiles out of the sky, faced two threats. Phone alerts told people to stay indoors.",
         "Flights at Dubai airport were delayed or cancelled, and the US raised its UAE travel warning to level four, the highest.",
         "This breaks months of relative quiet in a war that began last February.",
         "Trump speaks to reporters later today. Save this, and send it to someone in the Gulf."]

SKYB = hexc("#5AA9FF"); SLATE = hexc("#2C3646"); USB = hexc("#2F5A86"); METAL = hexc("#C9D6E6"); DARKP = hexc("#0B1626")
HOT = {"ARE": ORANGE, "IRN": SLATE}
HOT1 = {"ARE": ORANGE, "IRN": SLATE, "ISR": SKYB}
HOT3 = {"ARE": ORANGE, "IRN": SLATE, "ISR": SKYB, "SAU": USB}
DXB = (55.27, 25.20); TEH = (51.39, 35.69); JER = (35.0, 31.6); KHARJ = (47.3, 24.15)
CITIES = [TEH, (46.3, 38.08), (47.07, 34.31), (59.6, 36.3), (51.67, 32.65)]
FROM_W = (35.2, 31.9); FROM_S = (60.5, 22.5)
IRAN_IN = [(52.5, 33.0), (50.0, 34.5), (53.5, 30.5)]
FAR = (47, 24, 640, 540, 920)
DCLOSE = (55.0, 24.6, 5200, 540, 900)
REG = (47.5, 29.5, 2000, 540, 960)


def wt(i, word, d):
    ws = LINES[i].split(); lens = [len(w) + 2 for w in ws]; tot = sum(lens); acc = 0
    key = word.strip(".,?!':").lower()
    for w, L in zip(ws, lens):
        if w.strip(".,?!':").lower() == key: return acc / tot * d * 0.94
        acc += L
    return 0.0


# ---------------- props ----------------
def sky_bursts(c, x, y, lt, a, g, n=4, period=1.5, spread=260, seed=5):
    """interceptor streaks climbing from the ground at (x, y) and bursting in the sky above"""
    rnd = random.Random(seed)
    for k in range(n):
        ox = rnd.uniform(-spread, spread); top = rnd.uniform(220, 380); ph = rnd.uniform(0, 1)
        u = ((lt + ph * period) / period) % 1
        x0, y0 = x + ox * 0.2, y; x1, y1 = x + ox, y - top
        if u < 0.5:
            k2 = eout(u / 0.5); hx, hy = lerp(x0, x1, k2), lerp(y0, y1, k2)
            c.set_source_rgba(*ICE, 0.55 * a); c.set_line_width(3); c.move_to(x0, y0); c.line_to(hx, hy); c.stroke()
            glow(c, hx, hy, 26, ICE, 0.9 * a)
        else:
            boom(c, x1, y1, (u - 0.5) / 0.5, a)


def alert_phone(c, x, y, s, a, g, k=1.0):
    """phone with a red edge alert card: MISSILE THREAT / STAY INDOORS"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(0.03 * math.sin(g * 9) * k); c.scale(s, s)
    rrect(c, -130, -250, 260, 500, 40); c.set_source_rgba(*hexc("#151B26"), a); c.fill_preserve(); c.set_source_rgba(*METAL, 0.8 * a); c.set_line_width(6); c.stroke()
    rrect(c, -112, -226, 224, 452, 26); c.set_source_rgba(*DARKP, a); c.fill()
    for j in range(2):
        u = (g * 1.1 + j / 2) % 1
        c.new_sub_path(); c.arc(0, -40, 150 + 90 * u, 0, 6.2832); c.set_source_rgba(*ORANGE, (1 - u) * 0.5 * a * k); c.set_line_width(4); c.stroke()
    kk = eout(k)
    rrect(c, -100, -120 + 30 * (1 - kk), 200, 190, 20); c.set_source_rgba(*ICE, a * kk); c.fill()
    c.set_source_rgba(*ORANGE, a * kk); rrect(c, -100, -120 + 30 * (1 - kk), 200, 44, 20); c.fill()
    text(c, "ALERT", 0, -88 + 30 * (1 - kk), 26, ICE, a * kk, GH)
    text(c, "MISSILE", 0, -30 + 30 * (1 - kk), 34, SPACE, a * kk, GH)
    text(c, "THREAT", 0, 8 + 30 * (1 - kk), 34, SPACE, a * kk, GH)
    text(c, "STAY INDOORS", 0, 48 + 30 * (1 - kk), 22, SPACE, a * kk, BODY, True, track=1)
    c.restore()


def launcher(c, x, y, s, a, g):
    """air defence launcher on a truck, tubes pointing up right"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -130, -40, 260, 46, 10); c.set_source_rgba(*METAL, a); c.fill()
    rrect(c, 60, -86, 70, 50, 8); c.fill()
    c.set_source_rgba(*SPACE, a)
    for wx in (-90, -30, 40, 100): c.new_sub_path(); c.arc(wx, 12, 20, 0, 6.2832); c.fill()
    c.save(); c.translate(-40, -40); c.rotate(-0.85)
    rrect(c, 0, -34, 190, 68, 8); c.set_source_rgba(*lerp3(METAL, SPACE, 0.25), a); c.fill()
    for j in range(2): c.new_sub_path(); c.arc(190, -17 + 34 * j, 13, 0, 6.2832); c.set_source_rgba(*SPACE, a); c.fill()
    c.restore(); c.restore()


def radar_dish(c, x, y, s, a, g):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*METAL, a); c.rectangle(-8, -60, 16, 60); c.fill()
    sw = math.sin(g * 1.6)
    c.save(); c.translate(0, -70); c.scale(0.4 + 0.6 * abs(sw), 1)
    c.new_sub_path(); c.arc(0, 0, 50, math.pi, 0); c.close_path(); c.set_source_rgba(*ICE, a); c.fill(); c.restore()
    for j in range(2):
        u = (g * 0.9 + j / 2) % 1; c.new_sub_path(); c.arc(0, -90, 30 + 90 * u, -2.6, -0.5); c.set_source_rgba(*SKYB, (1 - u) * 0.7 * a); c.set_line_width(4); c.stroke()
    c.restore()


def coin(c, x, y, r, a, g, spin, face_k):
    """a spinning coin: 50 on one side, 50 on the other, a question mark while spinning"""
    if a <= 0: return
    sx = max(0.06, abs(math.cos(spin)))
    glow(c, x, y, r * 1.8, ORANGE, 0.35 * a)
    c.save(); c.translate(x, y); c.scale(sx, 1)
    c.new_sub_path(); c.arc(0, 0, r, 0, 6.2832); c.set_source_rgba(*ORANGE, a); c.fill()
    c.new_sub_path(); c.arc(0, 0, r * 0.82, 0, 6.2832); c.set_source_rgba(*ICE, 0.5 * a); c.set_line_width(5); c.stroke()
    text(c, "50" if face_k > 0.5 else "?", 0, r * 0.3, r * 0.8, SPACE, a, GH)
    c.restore()


def departures(c, x, y, a, lt, t0, g):
    """glass departures board; rows flip to DELAYED / CANCELLED one by one"""
    if a <= 0: return
    w, h = 720, 430
    glass(c, x - w / 2, y - h / 2, w, h, a, ORANGE)
    text(c, "DXB  DEPARTURES", x - w / 2 + 40, y - h / 2 + 62, 30, ICE, a, GH, align="l")
    rows = [("LHR", "DELAYED"), ("BOM", "CANCELLED"), ("JFK", "DELAYED"), ("CAI", "CANCELLED")]
    for i, (dst, st) in enumerate(rows):
        yy = y - h / 2 + 130 + i * 76
        k = seg(lt, t0 + i * 0.35, t0 + i * 0.35 + 0.25)
        c.set_source_rgba(*ICE, 0.08 * a); rrect(c, x - w / 2 + 30, yy - 44, w - 60, 62, 10); c.fill()
        text(c, f"{['08', '09', '10', '11'][i]}:{['15', '40', '05', '30'][i]}", x - w / 2 + 50, yy, 30, STEEL, a, GH, align="l")
        text(c, dst, x - w / 2 + 230, yy, 34, ICE, a, GH, align="l")
        if k < 1:
            sq = abs(math.cos(k * math.pi))
            c.save(); c.translate(x + 190, yy - 12); c.scale(1, max(0.05, sq))
            text(c, "ON TIME" if k < 0.5 else st, 0, 12, 30, SKYB if k < 0.5 else ORANGE, a, GH); c.restore()
        else:
            text(c, st, x + 190, yy, 30, ORANGE, a, GH)


def level_meter(c, x, y, a, lvl, g):
    """four blocks 1 to 4 that fill up to lvl (float)"""
    if a <= 0: return
    glass(c, x - 330, y - 150, 660, 300, a, ORANGE)
    text(c, "US TRAVEL WARNING FOR THE UAE", x, y - 88, 24, ICE, 0.9 * a, BODY, True, track=2)
    for i in range(4):
        bx = x - 270 + i * 140; k = clamp(lvl - i)
        h = 60 + i * 30; by = y + 90 - h
        rrect(c, bx, by, 110, h, 12); c.set_source_rgba(*STEEL, 0.25 * a); c.fill()
        if k > 0:
            rrect(c, bx, by + h * (1 - k), 110, h * k, 12); c.set_source_rgba(*(ORANGE if i == 3 else ICE), a * (0.55 + 0.45 * (i == 3))); c.fill()
        text(c, str(i + 1), bx + 55, y + 128, 30, ORANGE if i == 3 else ICE, a, GH)
    if lvl >= 3.95:
        glow(c, x + 205 + 55, y + 30, 120, ORANGE, 0.4 * a * (0.7 + 0.3 * math.sin(g * 6)))


def war_line(c, lt, t0, y, a, g, tq, tn):
    """FEB 2026 to JAN 2027: orange start, a long grey quiet stretch, orange now"""
    k = eout(seg(lt, t0, t0 + 1.0)) * a
    if k <= 0: return
    x0, x1 = 120, 900
    c.set_source_rgba(*STEEL, 0.45 * k); rrect(c, x0, y - 6, x1 - x0, 12, 6); c.fill()
    prog = eout(seg(lt, t0, tn + 0.6))
    xm = lerp(x0, x1, prog)
    c.set_source_rgba(*ORANGE, k); rrect(c, x0, y - 6, (x1 - x0) * 0.2 * min(1, prog / 0.2), 12, 6); c.fill()
    mons = ["F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D", "J"]
    for i, m in enumerate(mons):
        mx = lerp(x0, x1, i / 11)
        if mx > xm + 2: continue
        c.new_sub_path(); c.arc(mx, y, 9 if i in (0, 11) else 6, 0, 6.2832)
        c.set_source_rgba(*(ORANGE if i in (0, 1) or i == 11 else ICE), k * (1 if i in (0, 11) else 0.6)); c.fill()
        text(c, m, mx, y + 50, 24, ICE, 0.7 * k, BODY, True)
    qa = seg(lt, tq, tq + 0.4) * k
    if qa > 0:
        text(c, "RELATIVE QUIET", lerp(x0, x1, 0.6), y - 34, 26, STEEL, qa, BODY, True, track=3)
    if lt > tn:
        glow(c, x1, y, 90, ORANGE, 0.8 * k); boom(c, x1, y, seg(lt, tn, tn + 0.8), k)


def strikes_on(c, G, lt, t0, a, srcs=(FROM_W, FROM_S), dur=1.1):
    """ICE arcs from two generic directions into Iranian cities, a boom on each as it lands; returns hits count"""
    hits = 0
    for i, dst in enumerate(CITIES):
        src = srcs[i % len(srcs)]
        s0 = t0 + i * 0.3; u = seg(lt, s0, s0 + dur)
        if u <= 0: continue
        great_arc(c, G, src, dst, u, a * (0.9 if u < 1 else 0.35), ICE)
        if u >= 1:
            hits += 1
            x, y, z = G.p(*dst)
            if z > 0:
                boom(c, x, y, seg(lt, s0 + dur, s0 + dur + 0.9), a)
                glow(c, x, y, 40, ORANGE, 0.7 * a * (0.7 + 0.3 * math.sin(g_now[0] * 7 + i)))
    return hits


g_now = [0.0]


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    space(c, g); g_now[0] = g
    G = cam(FAR, DCLOSE, seg(lt, -0.2, 2.4))
    if G.R < 900: orbit(c, G, g, 0.22 * (1 - seg(lt, 0.0, 1.0)))
    earth(c, G, g, HOT, 1, lift=6 + 6 * seg(lt, 0.4, 1.8))
    x, y, z = G.p(*DXB)
    if z > 0:
        pin(c, G, *DXB, "", g, 1, col=ORANGE)
        sky_bursts(c, x, y, lt + 0.9, 1, g, n=5, spread=300 if G.R > 3000 else 120, seed=5)
    tag_at(c, G, 55.35, 24.55, "DUBAI", clamp(seg(lt, 0.8, 1.2)), DARKP, ORANGE, 30, dy=40)
    topfade(c, 620)
    hl(c, "WHY DID DUBAI", "HEAR EXPLOSIONS?", ORANGE, lt + 0.7)


def s1(c, lt, d, g):
    space(c, g); g_now[0] = g
    tb = wt(1, "blasts", d)
    G = cam(DCLOSE, REG, seg(lt, 0, 1.6))
    earth(c, G, g, HOT1, 1, lift=8)
    n = strikes_on(c, G, lt, 0.9, 1)
    tag_at(c, G, 53.5, 31.2, "IRAN", clamp(seg(lt, 0.9, 1.3)), ICE, SPACE, 30)
    tag_at(c, G, 35.0, 29.2, "ISRAEL", clamp(seg(lt, 1.0, 1.4)), SKYB, SPACE, 24)
    x, y, z = G.p(*DXB)
    if z > 0: pin(c, G, *DXB, "", g, 0.8, col=ORANGE)
    tag_at(c, G, *TEH, "TEHRAN", clamp(seg(lt, tb - 0.2, tb + 0.2)), DARKP, ICE, 26, dy=-56)
    topfade(c, 560)
    hl(c, "US + ISRAEL", "STRIKE IRAN AGAIN", ORANGE, lt)
    pop(c, 540, 600, lt, tb - 0.1, lambda a: badge(c, "BLASTS IN TEHRAN + OTHER CITIES", 0, 0, a, ORANGE, 28))


def s2(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, 53 + lt * 0.4, -20)
    tf = wt(2, "fifty", d); ts = wt(2, "supreme", d); tn = wt(2, "nothing", d)
    # leader token on a glass plinth
    glass(c, 110, 560, 380, 480, clamp(seg(lt, 0, 0.4)), ICE)
    bust(c, 300, 860, 4.2, clamp(seg(lt, 0.1, 0.5)), ICE, ring=seg(lt, ts, ts + 0.5))
    text(c, "SUPREME LEADER", 300, 990, 26, ICE, clamp(seg(lt, ts - 0.2, ts + 0.2)), BODY, True, track=2)
    spin = lt * 9 if lt < tn else tn * 9 + (lt - tn) * 2.0
    pop(c, 730, 780, lt, tf - 0.3, lambda a: coin(c, 0, 0, 130, a, g, spin, 0.0 if lt < tn else 1.0))
    pop(c, 730, 990, lt, tf, lambda a: text(c, "50 / 50", 0, 0, 56, ORANGE, a, GH))
    pop(c, 300, 1110, lt, ts + 0.4, lambda a: badge(c, "= IRAN'S TOP RULER", 0, 0, a, ORANGE, 28))
    stamp(c, 540, 820, 0.95, clamp(seg(lt, tn, tn + 0.2)), "NOT CONFIRMED", seg(lt, tn, tn + 0.4), ICE)
    topfade(c, 560)
    if lt < tf - 0.2: hl(c, "TRUMP SAYS", "50 / 50 CHANCE", ORANGE, lt)
    else: hl(c, "SUPREME LEADER", "FATE UNCLEAR", ORANGE, lt - tf + 0.2)


def s3(c, lt, d, g):
    space(c, g); g_now[0] = g
    ts = wt(3, "saudi", d); tf = wt(3, "five", d)
    G = cam(REG, (44.0, 29.5, 2100, 540, 960), seg(lt, 0, d))
    earth(c, G, g, HOT3 if lt > ts - 0.2 else HOT1, 1, lift=8)
    # Iran to Israel: arcs that end in interceptions over Israel
    for i, src in enumerate(IRAN_IN):
        s0 = 0.2 + i * 0.3; u = seg(lt, s0, s0 + 1.2)
        if u <= 0: continue
        great_arc(c, G, src, JER, min(u, 0.97), 0.9 if u < 1 else 0.3, ORANGE)
        if u >= 1:
            x, y, z = G.p(*JER); boom(c, x + (i - 1) * 30, y - 40, seg(lt, s0 + 1.2, s0 + 2.0), 1)
    # Iran to Saudi: five arcs that stop short (shot down)
    shot = 0
    for i in range(5):
        s0 = ts + 0.2 + i * 0.22; u = seg(lt, s0, s0 + 0.9)
        if u <= 0: continue
        src = IRAN_IN[i % 3]
        end = gc(src, KHARJ, 0.78 + 0.03 * i)
        great_arc(c, G, src, end, u, 0.9 if u < 1 else 0.3, ORANGE)
        if u >= 1:
            shot += 1
            x, y, z = G.p(*end)
            if z > 0: boom(c, x, y, seg(lt, s0 + 0.9, s0 + 1.7), 1); xmark(c, x, y, 16, 0.9, ICE, 5)
    tag_at(c, G, 35.0, 29.2, "ISRAEL", 1, SKYB, SPACE, 24)
    tag_at(c, G, 53.5, 31.2, "IRAN", 1, ICE, SPACE, 30)
    tag_at(c, G, 45.0, 22.2, "SAUDI ARABIA", clamp(seg(lt, ts - 0.2, ts + 0.2)), ICE, SPACE, 26)
    topfade(c, 560)
    hl(c, "IRAN", "FIRES BACK", ORANGE, lt)
    pop(c, 300, 640, lt, ts, lambda a: counter(c, 0, 0, "SAUDI SHOT DOWN", max(0, shot), a, ORANGE, 340))


def s4(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, 55 + lt * 0.4, -20)
    ta = wt(4, "air", d); ts = wt(4, "shoot", d); tt = wt(4, "two", d); tp = wt(4, "phone", d)
    fade = 1 - seg(lt, tp - 0.4, tp - 0.1)
    # incoming missile from the upper left, interceptor from the launcher
    hit = ts + 0.9
    ku = seg(lt, 0.2, hit)
    mx, my = lerp(40, 560, ku), lerp(700, 850, ku)
    if lt < hit: bmissile(c, mx, my, 0.55, fade, g, ang=math.atan2(150, 520), col=STEEL)
    ki = seg(lt, ts, hit)
    ix, iy = lerp(820, 560, ki), lerp(1040, 850, ki)
    launcher(c, 800, 1100, 0.9, fade, g)
    radar_dish(c, 300, 1110, 0.9, fade, g)
    if 0 < ki < 1:
        c.set_source_rgba(*ICE, 0.5 * fade); c.set_line_width(4); c.move_to(820, 1040); c.line_to(ix, iy); c.stroke()
        bmissile(c, ix, iy, 0.35, fade, g, ang=math.atan2(iy - 1040, ix - 820), col=ICE)
    boom(c, 560, 850, seg(lt, hit, hit + 0.9), fade)
    pop(c, 540, 620, lt, ta + 0.2, lambda a: badge(c, "AIR DEFENCE = SHOOTS MISSILES DOWN", 0, 0, a * fade, ICE, 28))
    pop(c, 780, 720, lt, tt - 0.1, lambda a: counter(c, 0, 0, "THREATS", 2, a * fade, ORANGE, 260))
    # phone alert
    pa = clamp(seg(lt, tp - 0.2, tp + 0.2))
    alert_phone(c, 540, 860, 1.0, pa, g, seg(lt, tp, tp + 0.5))
    topfade(c, 560)
    if lt < tp - 0.2: hl(c, "THE UAE", "FACED 2 THREATS", ORANGE, lt)
    else: hl(c, "PHONE ALERTS", "STAY INDOORS", ORANGE, lt - tp + 0.2)


def s5(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, 56 + lt * 0.4, -20)
    tu = wt(5, "us", d); tf = wt(5, "four,", d)
    fa = 1 - seg(lt, tu - 0.4, tu - 0.1)
    airliner(c, 540 + 10 * math.sin(g), 1120, 1.0, fa * clamp(seg(lt, 0, 0.4)), g, ORANGE)
    departures(c, 540, 770, fa * clamp(seg(lt, 0, 0.3)), lt, 0.4, g)
    lvl = 1 + 3 * eout(seg(lt, tu + 0.3, tf + 0.2))
    pop(c, 540, 840, lt, tu - 0.1, lambda a: level_meter(c, 0, 0, a, lvl, g))
    pop(c, 540, 1080, lt, tf + 0.3, lambda a: badge(c, "LEVEL 4 = THE HIGHEST", 0, 0, a, ORANGE, 30))
    topfade(c, 560)
    if lt < tu - 0.2: hl(c, "DUBAI FLIGHTS", "DELAYED, CANCELLED", ORANGE, lt)
    else: hl(c, "US TRAVEL WARNING", "LEVEL 4", ORANGE, lt - tu + 0.2)


def s6(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, 57 + lt * 0.4, -20)
    tq = wt(6, "relative", d); tw_ = wt(6, "war", d)
    pop(c, 250, 700, lt, tw_ - 0.2, lambda a: stat(c, 0, 0, "FEB 2026", "THE WAR BEGINS", a, ORANGE, 340, 170, 56))
    pop(c, 760, 700, lt, 0.1, lambda a: stat(c, 0, 0, "JAN 2027", "NEW STRIKES", a, ORANGE, 340, 170, 56))
    war_line(c, lt, 0.0, 1000, 1, g, tq, d - 1.0)
    topfade(c, 560)
    hl(c, "MONTHS OF QUIET", "BROKEN", ORANGE, lt)


def s7(c, lt, d, g):
    space(c, g); g_now[0] = g
    ts = wt(7, "save", d)
    G = cam(REG, (50, 24, 520, 540, 900), seg(lt, 0.3, d - 0.4))
    if G.R < 900: orbit(c, G, g, 0.25 * seg(lt, d - 1.8, d - 0.8))
    earth(c, G, g, HOT, 1, lift=6)
    x, y, z = G.p(*DXB)
    if z > 0:
        pin(c, G, *DXB, "", g, 1, col=ORANGE)
        sky_bursts(c, x, y, lt, 0.8 * (1 - seg(lt, 1.0, 2.5)), g, n=3, spread=100, seed=9)
    topfade(c, 600)
    if lt < ts - 0.3: hl(c, "TRUMP SPEAKS", "LATER TODAY", ORANGE, lt)
    else: hl(c, "SEND THIS TO", "SOMEONE IN THE GULF", ORANGE, lt - ts + 0.3)
    pop(c, 540, 1130, lt, d - 1.6, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -27) for s in starts[1:8]]
    fx += [(starts[1] + 2.1, "crack", -34),
           (starts[3] + wt(3, "five", durs[3]) + 0.3, "crack", -34),
           (starts[4] + wt(4, "shoot", durs[4]) + 0.9, "thunder", -31),
           (starts[5] + wt(5, "four,", durs[5]) + 0.2, "stomp", -31),
           (starts[7] + durs[7] - 1.3, "chest", -28)]
    return fx


EP = {"voice": "wd_dubaiblasts_en", "lines": LINES, "tempo": 1.12, "lead": 0.2, "gap": 0.15, "tail": 1.4, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.10, "sfx": sfx,
      "keys": ("explosions", "dubai", "us", "israel", "strikes", "iran.", "blasts", "tehran", "fifty", "supreme", "leader,", "ruler,",
               "killed.", "confirmed.", "missiles", "saudi", "five", "uae,", "air", "defences,", "shoot", "two", "threats.", "alerts",
               "indoors.", "flights", "delayed", "cancelled,", "level", "four,", "highest.", "quiet", "war", "february.", "trump",
               "today.", "send", "gulf.")}
