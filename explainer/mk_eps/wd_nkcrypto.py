"""World Decoded (GLOBE look): North Korea stole a record $7bn in crypto in 2026, Seoul's spy agency says (report released Tue 29 Dec).
Sources dated 30 Dec 2026: Al Jazeera (with AFP and Reuters), Arab News (AFP), The Vibes via Newswav, VOCO News, Taipei Times.
Facts used (each in 2+ of them): South Korea's National Intelligence Service (spy agency) says North Korea stole a record 9.3 trillion
won (about $7bn) in cryptocurrency from overseas firms in 2026; it includes the October hack of Binance (world's biggest crypto exchange
by trading), about $6bn, believed the biggest crypto heist ever; the attack took about four hours on 29 Oct and Binance says preparations
began as early as June (Arab News + The Vibes, both AFP); the FBI blamed North Korea linked hackers; the NIS says hacking is how North
Korea gets around sanctions and earns foreign currency; North Korea denies it, Kim Yo Jong called the claim "absurd" rhetoric; the NIS
warns AI in attacks raises the risk of large scale damage next year (Al Jazeera + Arab News).
Dropped (one source today): how the hackers got in (an engineer's laptop), the $1.5bn Bybit comparison, the 2025 total."""
import math, random
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop, boom
from mk_eps.wd_aichips import badge, gc, no_sign, chip
from mk_eps.wd_finmissile import quote
from mk_eps.wd_irannavy import stamp, listdoc
from mk_eps.wd_polandcash import bolt_in, hacker_code, padlock
from mk_eps.wd_newyear import clockface
from mk_eps.wd_cubastrike import person


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=340)


LINES = ["How does a country steal seven billion dollars without firing a single shot?",
         "South Korea's spy agency says North Korea took a record seven billion dollars in crypto this year.",
         "Crypto is digital money. Most of it came from Binance, the biggest exchange, a site where people trade crypto.",
         "In October, hackers drained about six billion dollars in four hours, after preparing since June.",
         "The FBI, America's federal police, blamed hackers linked to North Korea.",
         "Why steal? Sanctions block most of its trade, so hacking brings in foreign money, the agency says.",
         "North Korea denies it, calling the claim absurd.",
         "Seoul warns artificial intelligence will raise the risk of even bigger attacks next year. Send this to a friend who holds crypto."]

SKYB = hexc("#5AA9FF"); SLATE = hexc("#2C3646"); METAL = hexc("#C9D6E6"); USAC = hexc("#2F5A86")
PY = (125.75, 39.03); SEOUL = (126.98, 37.57); DC = (-77.04, 38.9)
HOT = {"PRK": ORANGE, "KOR": SKYB}
FAR = (112, 30, 520, 540, 900)
KOREA = (127.4, 38.4, 2900, 540, 1000)
WIDE = (128, 37, 1100, 540, 940)


def wt(i, word, d):
    ws = LINES[i].replace("...", "").split(); lens = [len(w) + 2 for w in ws]; tot = sum(lens); acc = 0
    key = word.strip(".,?!':").lower()
    for w, L in zip(ws, lens):
        if w.strip(".,?!':").lower() == key: return acc / tot * d * 0.94
        acc += L
    return 0.0


# ---------------- props ----------------
def coin(c, x, y, s, a, g, spin=0.0):
    """a generic crypto coin: orange disc, ring, a hexagon of linked blocks (no real logo); spin squashes it"""
    if a <= 0: return
    sx = max(0.08, abs(math.cos(spin)))
    c.save(); c.translate(x, y); c.scale(s * sx, s)
    glow(c, 0, 0, 120, ORANGE, 0.35 * a)
    gr = cairo.RadialGradient(-20, -24, 6, 0, 0, 80); gr.add_color_stop_rgba(0, *hexc("#FFB08F"), a); gr.add_color_stop_rgba(1, *ORANGE, a)
    c.new_sub_path(); c.arc(0, 0, 80, 0, 6.2832); c.set_source(gr); c.fill()
    c.set_source_rgba(*ICE, 0.9 * a); c.set_line_width(5); c.new_sub_path(); c.arc(0, 0, 64, 0, 6.2832); c.stroke()
    pts = [(34 * math.cos(k * math.pi / 3 + math.pi / 6), 34 * math.sin(k * math.pi / 3 + math.pi / 6)) for k in range(6)]
    c.set_line_width(4)
    for k in range(6):
        c.move_to(*pts[k]); c.line_to(*pts[(k + 1) % 6]); c.stroke()
    for px, py in pts:
        c.rectangle(px - 7, py - 7, 14, 14); c.fill()
    c.restore()


def coin_rain_into(c, G, lt, a, target, n=16, seed=3, rate=1.0, spread=(380, 640)):
    """orange streaks (stolen coins) fly in from every side and land on the target"""
    if a <= 0: return
    rr = random.Random(seed); tx, ty, tz = G.p(*target)
    if tz <= 0: return
    for k in range(n):
        ang = rr.uniform(0, 6.2832); dist = rr.uniform(*spread); ph = rr.random(); sp = rr.uniform(0.7, 1.2) * rate
        u = (lt * sp * 0.8 + ph) % 1
        bolt_in(c, tx + dist * math.cos(ang), ty + dist * math.sin(ang), tx, ty, u, a)
        if u > 0.92: glow(c, tx, ty, 60, ORANGE, a * (1 - (u - 0.92) / 0.08))


def screen(c, x, y, w, h, a, g, lt):
    """an exchange site: a laptop screen with a live price line and BUY / SELL buttons"""
    if a <= 0: return
    rrect(c, x - w / 2 - 16, y - h / 2 - 16, w + 32, h + 32, 20); c.set_source_rgba(*METAL, a); c.fill()
    rrect(c, x - w / 2, y - h / 2, w, h, 10); c.set_source_rgba(*hexc("#0B1626"), a); c.fill()
    c.move_to(x - w / 2 - 80, y + h / 2 + 16); c.line_to(x + w / 2 + 80, y + h / 2 + 16); c.line_to(x + w / 2 + 40, y + h / 2 + 46)
    c.line_to(x - w / 2 - 40, y + h / 2 + 46); c.close_path(); c.set_source_rgba(*METAL, a); c.fill()
    # price line scrolling
    c.save(); rrect(c, x - w / 2, y - h / 2, w, h, 10); c.clip()
    c.set_source_rgba(*SKYB, a); c.set_line_width(4)
    for i in range(41):
        px = x - w / 2 + 20 + i * (w - 40) / 40; v = math.sin(i * 0.5 + lt * 3) * 0.5 + math.sin(i * 0.23 + lt * 1.3) * 0.5
        (c.move_to if i == 0 else c.line_to)(px, y - 20 - v * h * 0.22)
    c.stroke(); c.restore()
    for k, (lab, col) in enumerate((("BUY", SKYB), ("SELL", ORANGE))):
        bx = x - 90 + k * 180; rrect(c, bx - 70, y + h / 2 - 66, 140, 46, 23); c.set_source_rgba(*col, a); c.fill()
        text(c, lab, bx, y + h / 2 - 33, 24, SPACE, a, GH)


def tank(c, x, y, w, h, level, a, g):
    """a glass vault of coins that drains (level 1 full .. 0 empty); outlet pipe on the right at the bottom"""
    if a <= 0: return
    rrect(c, x - w / 2, y - h, w, h, 26); c.set_source_rgba(*ICE, 0.08 * a); c.fill_preserve(); c.set_source_rgba(*ICE, 0.7 * a); c.set_line_width(4); c.stroke()
    lh = (h - 16) * clamp(level)
    if lh > 2:
        c.save(); rrect(c, x - w / 2 + 8, y - 8 - lh, w - 16, lh, 18); c.clip()
        c.set_source_rgba(*lerp3(ORANGE, SPACE, 0.35), a); c.paint_with_alpha(a)
        rr = random.Random(9)
        for k in range(60):
            cx_ = x - w / 2 + 20 + rr.random() * (w - 40); cy_ = y - 16 - rr.random() * (h - 30)
            if cy_ > y - 8 - lh: c.new_sub_path(); c.arc(cx_, cy_, 13, 0, 6.2832); c.set_source_rgba(*ORANGE, 0.9 * a); c.fill()
        wv = 6 * math.sin(g * 4)
        c.set_source_rgba(*hexc("#FFB08F"), a); c.rectangle(x - w / 2, y - 8 - lh + wv * 0.2, w, 5); c.fill()
        c.restore()
    c.set_source_rgba(*METAL, a); c.rectangle(x + w / 2, y - 40, 110, 28); c.fill()


def ghost_hacker(c, x, y, s, a, g):
    """a faceless hooded figure (no real person) behind a laptop"""
    if a <= 0: return
    c.save(); c.translate(x, y + 4 * math.sin(g * 2)); c.scale(s, s)
    c.set_source_rgba(*SLATE, a)
    c.move_to(-90, 60); c.curve_to(-90, -40, -60, -150, 0, -150); c.curve_to(60, -150, 90, -40, 90, 60); c.close_path(); c.fill()
    c.new_sub_path(); c.arc(0, -70, 42, 0, 6.2832); c.set_source_rgba(*SPACE, a); c.fill()
    for dx in (-15, 15): glow(c, dx, -72, 14, ORANGE, 0.9 * a)
    rrect(c, -110, 40, 220, 20, 6); c.set_source_rgba(*METAL, a); c.fill()
    c.move_to(-90, 40); c.line_to(-70, -40); c.line_to(70, -40); c.line_to(90, 40); c.close_path(); c.set_source_rgba(*hexc("#3A4A60"), a); c.fill()
    c.restore()


def ship_icon(c, x, y, s, a, col=METAL):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s); c.set_source_rgba(*col, a)
    c.move_to(-40, 0); c.line_to(40, 0); c.line_to(30, 16); c.line_to(-30, 16); c.close_path(); c.fill()
    for k in range(3): c.rectangle(-28 + k * 20, -14, 16, 14); c.fill()
    c.restore()


def risk_bar(c, x, y, w, v, a, g, label):
    if a <= 0: return
    glass(c, x - w / 2 - 30, y - 90, w + 60, 170, a, ORANGE)
    text(c, label, x, y - 40, 26, ICE, a, BODY, True, track=3)
    rrect(c, x - w / 2, y - 10, w, 30, 15); c.set_source_rgba(*STEEL, 0.35 * a); c.fill()
    rrect(c, x - w / 2, y - 10, max(30, w * v), 30, 15); c.set_source_rgba(*ORANGE, a); c.fill()
    for lab, k in (("2026", 0.0), ("2027", 1.0)):
        text(c, lab, x - w / 2 + w * k, y + 60, 26, ICE, 0.8 * a, GH, align="l" if k == 0 else "r")


def money_tile(c, x, y, v, sub, a, col=ORANGE, w=560):
    glass(c, x - w / 2, y - 95, w, 190, a, col)
    text(c, v, x, y + 26, 92, col, a, GH)
    text(c, sub, x, y + 74, 24, ICE, 0.85 * a, BODY, True, track=3)


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, KOREA, seg(lt, -0.2, 2.4))
    if G.R < 900: orbit(c, G, g, 0.22 * (1 - seg(lt, 0.2, 1.2)))
    earth(c, G, g, {"PRK": ORANGE}, 1, lift=6 + 6 * seg(lt, 0.6, 2.0))
    coin_rain_into(c, G, lt, 1.0, PY, n=14, spread=(260, 560) if G.R < 1500 else (380, 640))
    pin(c, G, *PY, "NORTH KOREA", g, 1, side=-1, dy=150)
    ts = wt(0, "shot?", d)
    topfade(c, 620)
    hl(c, "$7 BILLION STOLEN", "NO SHOT FIRED", ORANGE, lt + 0.7)
    pop(c, 540, 600, lt, ts - 0.4, lambda a: badge(c, "IN CRYPTO", 0, 0, a, ICE, 32))


def s1(c, lt, d, g):
    space(c, g)
    G = cam(KOREA, (127.6, 38.0, 3300, 540, 1010), seg(lt, 0, d))
    earth(c, G, g, HOT, 1, lift=8)
    tsp = wt(1, "spy", d); tr = wt(1, "record", d); tc = wt(1, "crypto", d)
    k = clamp(seg(lt, tsp - 0.3, tsp + 0.2))
    pin(c, G, *SEOUL, "SEOUL", g, k, side=1, dy=110, col=SKYB)
    if k > 0:   # the agency's scan beam sweeping north
        sx, sy, _ = G.p(*SEOUL); px, py, _ = G.p(*PY)
        u = (g * 0.8) % 1
        c.set_dash([12, 10]); c.set_source_rgba(*SKYB, 0.8 * k); c.set_line_width(4); c.move_to(sx, sy); c.line_to(px, py); c.stroke(); c.set_dash([])
        glow(c, lerp(sx, px, u), lerp(sy, py, u), 30, SKYB, 0.9 * k)
    pin(c, G, *PY, "", g, 1)
    topfade(c, 600)
    hl(c, "SOUTH KOREA'S", "SPY AGENCY SAYS", SKYB, lt)
    kv = ease(seg(lt, tr - 0.4, tc + 0.3))
    v = 7.0 * kv
    pop(c, 540, 640, lt, tr - 0.5, lambda a: money_tile(c, 0, 0, f"${v:.1f} BILLION", "RECORD, IN 2026", a))


def s2(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, 127 + lt * 0.5, -10)
    tb = wt(2, "binance,", d); te = wt(2, "exchange,", d); tt = wt(2, "trade", d)
    fa = 1 - seg(lt, tb - 0.5, tb - 0.1)
    if fa > 0:   # digital money: a spinning coin with code behind it
        hacker_code(c, 290, 700, 500, 420, lt, 0.5 * fa)
        coin(c, 540, 900, 1.8 * back(seg(lt, 0, 0.5)), clamp(seg(lt, 0, 0.3)) * fa, g, spin=g * 2.2)
        pop(c, 540, 600, lt, 0.3, lambda a: badge(c, "DIGITAL MONEY", 0, 0, a * fa, ORANGE, 32))
    fb = clamp(seg(lt, tb - 0.3, tb + 0.1))
    if fb > 0:
        screen(c, 540, 860, 520, 300, fb, g, lt)
        text(c, "BINANCE", 540, 760, 40, ICE, fb, GH)
        kt = clamp(seg(lt, tt - 0.4, tt))
        person(c, 160, 1130, 1.3, kt, SKYB); person(c, 880, 1130, 1.3, kt, ORANGE)
        if kt > 0:
            for k in range(3):
                u = (g * 0.6 + k / 3) % 1
                coin(c, lerp(220, 820, u), 1060 - 120 * math.sin(u * math.pi), 0.3, kt, g, spin=g * 3)
                coin(c, lerp(820, 220, u), 1100 - 80 * math.sin(u * math.pi), 0.24, kt * 0.7, g, spin=g * 3 + 1)
        pop(c, 540, 600, lt, te - 0.3, lambda a: badge(c, "THE BIGGEST EXCHANGE", 0, 0, a, ICE, 30))
    topfade(c, 560)
    if lt < tb - 0.3: hl(c, "WHAT IS", "CRYPTO?", ORANGE, lt)
    else: hl(c, "MOST CAME", "FROM BINANCE", ORANGE, lt - tb + 0.3)


def s3(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, 128 + lt * 0.4, -10)
    td = wt(3, "drained", d); tf = wt(3, "four", d); tj = wt(3, "june.", d); tp = wt(3, "preparing", d)
    level = 1 - 0.92 * ease(seg(lt, td - 0.1, tf + 1.0))
    tank(c, 300, 1150, 300, 420, level, clamp(seg(lt, 0, 0.3)), g)
    text(c, "EXCHANGE", 300, 1195, 26, ICE, clamp(seg(lt, 0, 0.3)), BODY, True, track=3)
    flow = clamp(seg(lt, td - 0.1, td + 0.2)) * (1 - seg(lt, tf + 1.0, tf + 1.3))
    if flow > 0:   # coins pour out of the pipe to the hidden hacker
        for k in range(6):
            u = (g * 1.4 + k / 6) % 1
            bolt_in(c, 560, 1124, 730, 1000, u, flow)
    ghost_hacker(c, 790, 1040, 0.9, clamp(seg(lt, td - 0.4, td)), g)
    hrs = 4 * ease(seg(lt, td, tf + 0.6))
    hh = int(hrs); mm = (hrs - hh) * 60
    pop(c, 760, 690, lt, td + 0.1, lambda a: clockface(c, 0, 0, 92, a, hh, mm, ORANGE, f"{hrs:.0f} HOURS" if hrs >= 0.5 else "0 HOURS"))
    v = 6.0 * ease(seg(lt, td, tf + 0.8))
    topfade(c, 560)
    hl(c, f"${v:.1f} BILLION", "GONE IN OCTOBER", ORANGE, lt)
    pop(c, 300, 640, lt, tp - 0.2, lambda a: badge(c, "PLANNED SINCE JUNE", 0, 0, a, ICE, 26))


def s4(c, lt, d, g):
    space(c, g)
    G = cam((-90, 36, 700, 540, 960), (-205, 44, 620, 540, 960), seg(lt, -0.2, 1.8))
    earth(c, G, g, {"PRK": ORANGE, "USA": USAC}, 1, lift=6)
    great_arc(c, G, DC, PY, seg(lt, 0.4, 2.0), 1.0, ICE)
    pin(c, G, *DC, "FBI, WASHINGTON", g, 1, side=-1, dy=130, col=ICE)
    tb = wt(4, "blamed", d)
    px, py, pz = G.p(*PY)
    if pz > 0:
        pin(c, G, *PY, "", g, 1)
        stamp(c, px - 60, py - 60, 0.7, 1, "BLAMED", seg(lt, tb, tb + 0.35))
    topfade(c, 600)
    hl(c, "THE FBI BLAMES", "NORTH KOREA LINKS", ORANGE, lt)
    pop(c, 540, 600, lt, wt(4, "federal", d) - 0.3, lambda a: badge(c, "AMERICA'S FEDERAL POLICE", 0, 0, a, ICE, 28))


def s5(c, lt, d, g):
    space(c, g)
    G = cam(KOREA, WIDE, seg(lt, 0, 2.0))
    earth(c, G, g, {"PRK": ORANGE}, 1, lift=8)
    tsn = wt(5, "sanctions", d); tbk = wt(5, "block", d); th = wt(5, "hacking", d)
    px, py, pz = G.p(*PY)
    dests = [(152, 46), (145, 29), (104, 43), (114, 26), (134, 52)]
    ka = clamp(seg(lt, 0.1, 0.5)) * (1 - seg(lt, th - 0.2, th + 0.3))
    blk = clamp(seg(lt, tbk - 0.2, tbk + 0.2))
    for i, dst in enumerate(dests):
        if ka <= 0: break
        u = 0.6 * clamp(seg(lt, 0.2 + i * 0.1, tbk + 0.1)) if blk < 1 else 0.6
        great_arc(c, G, PY, dst, 0.6, 0.35 * ka, STEEL)
        lo, la = gc(PY, dst, u); x, y, z = G.p(lo, la)
        if z > 0:
            ship_icon(c, x, y, 0.9, ka)
            no_sign(c, x, y - 4, 46, ka * blk)
    if lt > th - 0.3:
        coin_rain_into(c, G, lt, clamp(seg(lt, th - 0.3, th + 0.1)), PY, n=16, spread=(240, 520))
    pin(c, G, *PY, "", g, 1)
    topfade(c, 600)
    if lt < tsn - 0.2: hl(c, "WHY", "STEAL?", ORANGE, lt)
    elif lt < th - 0.3: hl(c, "SANCTIONS", "BLOCK MOST TRADE", ORANGE, lt - tsn + 0.2)
    else: hl(c, "HACKING BRINGS", "FOREIGN MONEY", ORANGE, lt - th + 0.3)


def s6(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, 126 + lt * 0.4, -10)
    tden = wt(6, "denies", d); tab = wt(6, "absurd.", d)
    def doc(a):
        listdoc(c, 0, 0, 1.15, a, "$7 BILLION CLAIM", rows=4, mark=1, hot_row=1)
    pop(c, 540, 930, lt, 0.0, doc)
    stamp(c, 540, 930, 1.0, 1, "DENIED", seg(lt, tden + 0.1, tden + 0.45))
    pop(c, 540, 640, lt, tab - 0.4, lambda a: badge(c, "NORTH KOREA: \"ABSURD\"", 0, 0, a, ORANGE, 32))
    topfade(c, 560)
    hl(c, "NORTH KOREA", "DENIES IT", ORANGE, lt)


def s7(c, lt, d, g):
    space(c, g)
    tai = wt(7, "artificial", d); tb = wt(7, "bigger", d); ts = wt(7, "send", d)
    fa = 1 - seg(lt, ts - 0.3, ts + 0.2)
    if fa > 0:
        horizon(c, g, 0.45 * fa, 127 + lt * 0.4, -10)
        chip(c, 540, 870, 1.25 * back(seg(lt, tai - 0.3, tai + 0.2)), clamp(seg(lt, tai - 0.3, tai)) * fa, g, label="AI", col=ORANGE)
        if lt > tai:   # attack streaks leaving the chip
            rr = random.Random(4)
            for k in range(10):
                ang = rr.uniform(0, 6.2832); u = (lt * rr.uniform(0.6, 1.0) + rr.random()) % 1
                bolt_in(c, 540, 870, 540 + 520 * math.cos(ang), 870 + 420 * math.sin(ang), u, fa * clamp(seg(lt, tai, tai + 0.4)))
        pop(c, 540, 1110, lt, tb - 0.6, lambda a: risk_bar(c, 0, 0, 520, 0.25 + 0.7 * ease(seg(lt, tb - 0.4, tb + 0.8)), a * fa, g, "RISK OF BIGGER ATTACKS"))
    fb = clamp(seg(lt, ts - 0.3, ts + 0.2))
    if fb > 0:
        G = cam(KOREA, (110, 25, 470, 540, 900), seg(lt, ts - 0.2, d - 0.8))
        if G.R < 900: orbit(c, G, g, 0.25 * seg(lt, d - 1.6, d - 0.6) * fb)
        earth(c, G, g, {"PRK": ORANGE}, fb, dim=fb, lift=6)
        coin_rain_into(c, G, lt, fb, PY, n=14, spread=(200, 420))
        pin(c, G, *PY, "", g, fb)
    topfade(c, 600)
    if lt < ts - 0.3: hl(c, "SEOUL WARNS", "AI MEANS BIGGER HACKS", ORANGE, lt)
    else: hl(c, "SEND THIS TO A FRIEND", "WHO HOLDS CRYPTO", ORANGE, lt - ts + 0.3)
    pop(c, 540, 1130, lt, d - 1.5, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -27) for s in starts[1:8]]
    fx += [(starts[1] + wt(1, "record", durs[1]), "coin", -32),
           (starts[3] + wt(3, "drained", durs[3]), "coins_pour", -33),
           (starts[4] + wt(4, "blamed", durs[4]) + 0.1, "stomp", -31),
           (starts[6] + wt(6, "denies", durs[6]) + 0.15, "stomp", -32),
           (starts[7] + durs[7] - 1.3, "chest", -28)]
    return fx


EP = {"voice": "wd_nkcrypto_en", "lines": LINES, "tempo": 1.0, "lead": 0.2, "gap": 0.15, "tail": 1.4, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m06_news_pulse.mp3", "music_vol": 0.11, "sfx": sfx,
      "keys": ("seven", "billion", "dollars", "shot?", "spy", "agency", "north", "korea", "record", "crypto", "digital", "money.",
               "binance,", "exchange,", "trade", "drained", "six", "four", "hours,", "june.", "fbi,", "federal", "police,", "blamed",
               "sanctions", "block", "hacking", "foreign", "denies", "absurd.", "artificial", "intelligence", "bigger", "send", "friend")}
