"""World Decoded (GLOBE look): the US chip export bill Trump says he will sign, and China's threat to hit back (25 Dec 2026).
Sources published 25 Dec 2026: The Korea Times (Reuters, 8:31 am KST) "Trump to sign bill restricting China's access to AI chips; Beijing
threatens retaliation"; The Express Tribune (Reuters, 06:34 UTC); Fox Business (Landon Mion, 3:51 am EST) "Trump plans to sign sweeping AI chip
export bill as China threatens countermeasures"; Chip Dispatch (Nathan Brooks, 25 Dec). Also Yahoo top stories 25 Dec.
Facts used (each in at least two of the 25 Dec sources): Trump said on Thursday he would sign the bill; it passed both chambers of Congress
unanimously (no dissenting vote); it strengthens export controls on advanced AI chips and chipmaking equipment; companies must track their chips
to prevent smuggling; it mandates tighter restrictions on chipmaking equipment exports to China by US allies; Japan and the Netherlands host
major chipmaking equipment suppliers; China says it will take "resolute countermeasures"; Reuters reported China is considering sweeping rare
earth export restrictions, possibly an outright ban; rare earths and the magnets made from them are essential across US industry; the US and
China extended their trade truce by six months and the extension does not cover export controls.
Dropped: 331 House votes and the 10 July date (one source only), the Nvidia affair story (gossip about real people), IEA shares (not dated today)."""
import math, random
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop
from mk_eps.wd_starship import counter
from mk_eps.wd_polandcash import padlock
from mk_eps.wd_ustroops import capitol
from mk_eps.wd_glasses import calendar


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=340)


LINES = ["America is about to lock China out of its best AI chips... and China says it will hit back.",
         "On Thursday, Trump said he will sign the bill. Congress passed it with no votes against.",
         "These chips are the brains of AI. Each one must be tracked, so none get smuggled into China.",
         "The bill also pushes Japan and the Netherlands, who build chipmaking machines, to stop selling to China.",
         "China promises resolute countermeasures... meaning it will strike back.",
         "Reports say it could even ban rare earths, metals for the strong magnets American factories need.",
         "Both sides just paused their trade fight for six more months... but not for chips.",
         "Save this, and send it to a friend who works in tech."]

CN = (104.0, 35.0); US = (-98.0, 39.0); DC = (-77.0, 38.9); JP = (138.5, 36.5); NLc = (5.3, 52.2); BJ = (116.4, 39.9)
FAR = (40, 25, 470, 540, 940)
CNC = (106, 33, 1450, 540, 1040)
USC = (262, 39, 1250, 540, 1080)       # USA written as 262 so the camera spins east across the Pacific
SKYB = hexc("#5AA9FF"); SLATE = hexc("#22324A"); CHIPG = hexc("#132238")
HOT = {"CHN": ORANGE}


def wt(i, word, d):
    """time in a line when a word is spoken (same formula as the captions)"""
    ws = LINES[i].replace("...", "").split(); lens = [len(w) + 2 for w in ws]; tot = sum(lens); acc = 0
    for w, L in zip(ws, lens):
        if w.strip(".,?!").lower() == word.strip(".,?!").lower(): return acc / tot * d * 0.94
        acc += L
    return 0.0


def gc(a_ll, b_ll, t):
    lo1, la1 = map(math.radians, a_ll); lo2, la2 = map(math.radians, b_ll)
    p1 = (math.cos(la1) * math.cos(lo1), math.cos(la1) * math.sin(lo1), math.sin(la1)); p2 = (math.cos(la2) * math.cos(lo2), math.cos(la2) * math.sin(lo2), math.sin(la2))
    om = math.acos(max(-1, min(1, sum(x * y for x, y in zip(p1, p2))))) or 1e-6
    s1 = math.sin((1 - t) * om) / math.sin(om); s2 = math.sin(t * om) / math.sin(om)
    v = [s1 * x + s2 * y for x, y in zip(p1, p2)]
    return math.degrees(math.atan2(v[1], v[0])), math.degrees(math.asin(max(-1, min(1, v[2]))))


# ---------------- props ----------------
def badge(c, s, x, y, a, col=ORANGE, size=28, fg=None):
    font(c, GH, size); tw = c.text_extents(s)[4]
    rrect(c, x - tw / 2 - 30, y - 30, tw + 60, 60, 30); c.set_source_rgba(*col, a); c.fill(); text(c, s, x, y + 11, size, fg or SPACE, a, GH)


def chip(c, x, y, s, a, g, lit=1.0, label="AI", col=None):
    """a processor chip seen from above: pins, dark die, glowing circuit traces"""
    if a <= 0: return
    col = col or SKYB
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, 0, 230, col, 0.28 * a * lit)
    c.set_source_rgba(*STEEL, a); c.set_line_width(9)
    for k in range(6):
        o = -85 + k * 34
        for (x1, y1, x2, y2) in ((o, -112, o, -140), (o, 112, o, 140), (-112, o, -140, o), (112, o, 140, o)):
            c.move_to(x1, y1); c.line_to(x2, y2); c.stroke()
    rrect(c, -112, -112, 224, 224, 24); c.set_source_rgba(*CHIPG, a); c.fill_preserve(); c.set_source_rgba(*col, a); c.set_line_width(5); c.stroke()
    # traces with pulses running along them
    c.set_line_width(3)
    for k in range(4):
        yy = -70 + k * 46
        c.set_source_rgba(*col, 0.35 * a); c.move_to(-95, yy); c.line_to(-55, yy); c.line_to(-40, yy + 14); c.stroke()
        c.move_to(95, yy); c.line_to(55, yy); c.line_to(40, yy - 14); c.stroke()
        u = (g * 0.9 + k * 0.27) % 1
        c.arc(lerp(-95, -55, u), yy, 4, 0, 6.2832); c.set_source_rgba(*ICE, 0.9 * a * lit); c.fill()
        c.arc(lerp(95, 55, u), yy, 4, 0, 6.2832); c.fill()
    rrect(c, -50, -50, 100, 100, 12); c.set_source_rgba(*lerp3(col, SPACE, 0.55), a); c.fill()
    if label: text(c, label, 0, 20, 56 if len(label) <= 2 else 34, ICE, a, GH)
    c.restore()


def mini_chip(c, x, y, s, a, col=SKYB):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*STEEL, a); c.set_line_width(4)
    for k in range(4):
        o = -24 + k * 16
        for (x1, y1, x2, y2) in ((o, -34, o, -46), (o, 34, o, 46), (-34, o, -46, o), (34, o, 46, o)):
            c.move_to(x1, y1); c.line_to(x2, y2); c.stroke()
    rrect(c, -34, -34, 68, 68, 8); c.set_source_rgba(*CHIPG, a); c.fill_preserve(); c.set_source_rgba(*col, a); c.set_line_width(3); c.stroke()
    rrect(c, -14, -14, 28, 28, 4); c.set_source_rgba(*col, 0.7 * a); c.fill()
    c.restore()


def tracker(c, x, y, g, a, k=0):
    """locator rings around a tracked chip"""
    for j in range(2):
        u = (g * 1.1 + j / 2 + k * 0.13) % 1
        c.new_sub_path(); c.arc(x, y, 40 + 46 * u, 0, 6.2832); c.set_source_rgba(*SKYB, (1 - u) * 0.8 * a); c.set_line_width(3); c.stroke()


def box(c, x, y, s, a, shake_=0.0):
    """a smuggler's shipping box"""
    if a <= 0: return
    c.save(); c.translate(x + shake_, y); c.scale(s, s)
    rrect(c, -90, -70, 180, 140, 10); c.set_source_rgba(*hexc("#8A6A4A"), a); c.fill()
    c.set_source_rgba(*hexc("#5E4630"), a); c.rectangle(-90, -70, 180, 30); c.fill()
    c.set_source_rgba(*hexc("#C9A878"), 0.7 * a); c.rectangle(-14, -70, 28, 140); c.fill()
    c.restore()


def no_sign(c, x, y, r, a, col=ORANGE):
    if a <= 0: return
    c.new_sub_path(); c.arc(x, y, r, 0, 6.2832); c.set_source_rgba(*col, a); c.set_line_width(r * 0.22); c.stroke()
    c.move_to(x - r * 0.7, y - r * 0.7); c.line_to(x + r * 0.7, y + r * 0.7); c.stroke()


def machine(c, x, y, s, a, g):
    """a chipmaking machine: a big boxy tool with a light beam printing onto a wafer"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -170, -150, 340, 230, 20); c.set_source_rgba(*hexc("#C9D6E6"), a); c.fill()
    rrect(c, -150, -130, 300, 40, 8); c.set_source_rgba(*SLATE, a); c.fill()
    for k in range(5):
        on = (int(g * 4) + k) % 5 == 0
        c.arc(-120 + k * 30, -110, 7, 0, 6.2832); c.set_source_rgba(*(SKYB if on else STEEL), a); c.fill()
    rrect(c, -60, -70, 120, 90, 10); c.set_source_rgba(*SLATE, a); c.fill()
    # beam
    b = 0.6 + 0.4 * math.sin(g * 8)
    c.move_to(-10, -40); c.line_to(10, -40); c.line_to(40, 10); c.line_to(-40, 10); c.close_path(); c.set_source_rgba(*SKY, 0.5 * a * b); c.fill()
    c.save(); c.translate(0, 14); c.rotate(g * 1.5); c.scale(1, 1)
    c.arc(0, 0, 40, 0, 6.2832); c.set_source_rgba(*hexc("#8E9AAE"), a); c.fill()
    c.set_source_rgba(*SKYB, 0.6 * a); c.set_line_width(1.5)
    for k in range(-3, 4): c.move_to(k * 10, -38); c.line_to(k * 10, 38); c.stroke()
    c.restore()
    rrect(c, -190, 80, 380, 24, 6); c.set_source_rgba(*STEEL, a); c.fill()
    c.restore()


def ore(c, x, y, s, a, g):
    """rare earth ore: a pile of dark rocks with bright mineral flecks"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    R = random.Random(3)
    for k in range(9):
        rx = R.uniform(-110, 110); ry = R.uniform(-20, 40) - (110 - abs(rx)) * 0.5; rr = R.uniform(38, 60)
        c.save(); c.translate(rx, ry); c.rotate(R.uniform(0, 3))
        c.move_to(-rr, 0); c.line_to(-rr * 0.4, -rr * 0.8); c.line_to(rr * 0.6, -rr * 0.6); c.line_to(rr, 0.1 * rr); c.line_to(rr * 0.3, rr * 0.7); c.line_to(-rr * 0.7, rr * 0.5); c.close_path()
        c.set_source_rgba(*lerp3(hexc("#4A5566"), hexc("#7F8EA3"), R.random() * 0.5), a); c.fill()
        c.restore()
    for k in range(14):
        fx, fy = R.uniform(-120, 120), R.uniform(-80, 40)
        tw = 0.5 + 0.5 * math.sin(g * 4 + k * 1.3)
        c.arc(fx, fy, 4, 0, 6.2832); c.set_source_rgba(*ORANGE, a * tw); c.fill()
    c.restore()


def magnet(c, x, y, s, a, g, power=1.0):
    """horseshoe magnet with pulsing field lines"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(3):
        u = (g * 0.7 + k / 3) % 1; r = 70 + 90 * u
        c.new_sub_path(); c.arc(0, 90, r, math.pi * 1.05, math.pi * 1.95); c.set_source_rgba(*SKY, (1 - u) * 0.6 * a * power); c.set_line_width(3); c.stroke()
    c.set_line_width(56); c.set_line_cap(cairo.LINE_CAP_BUTT)
    c.new_sub_path(); c.arc(0, -10, 80, math.pi, 0); c.set_source_rgba(*hexc("#C9D6E6"), a); c.stroke()
    c.rectangle(-108, -10, 56, 80); c.fill(); c.rectangle(52, -10, 56, 80); c.fill()
    c.set_source_rgba(*ORANGE, a); c.rectangle(-108, 70, 56, 44); c.fill(); c.rectangle(52, 70, 56, 44); c.fill()
    c.restore()


def factory(c, x, y, s, a, g, run=1.0):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*hexc("#C9D6E6"), a)
    c.move_to(-120, 60); c.line_to(-120, -40); c.line_to(-70, -80); c.line_to(-70, -40); c.line_to(-20, -80); c.line_to(-20, -40); c.line_to(30, -80); c.line_to(30, -40)
    c.line_to(120, -40); c.line_to(120, 60); c.close_path(); c.fill()
    c.rectangle(70, -140, 30, 100); c.fill()
    for k in range(3):   # smoke puffs while it runs
        u = (g * 0.5 + k / 3) % 1
        c.arc(85 + 20 * u, -150 - 70 * u, 14 + 14 * u, 0, 6.2832); c.set_source_rgba(*STEEL, (1 - u) * 0.6 * a * run); c.fill()
    # gear
    c.save(); c.translate(-40, 15); c.rotate(g * 1.6 * run)
    c.set_source_rgba(*SLATE, a)
    for k in range(8):
        c.save(); c.rotate(k * math.pi / 4); c.rectangle(-7, -34, 14, 14); c.fill(); c.restore()
    c.arc(0, 0, 24, 0, 6.2832); c.fill(); c.arc(0, 0, 8, 0, 6.2832); c.set_source_rgba(*hexc("#C9D6E6"), a); c.fill()
    c.restore()
    for k in range(2):
        rrect(c, 20 + k * 45, -10, 30, 30, 4); c.set_source_rgba(*(SKYB if run > 0.5 else SLATE), a); c.fill()
    c.restore()


def bill_doc(c, x, y, s, a, g, ink=0.0):
    """the bill: a paper with lines and a signature line that gets signed (ink 0..1)"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(-0.06); c.scale(s, s)
    rrect(c, -120, -160, 240, 320, 12); c.set_source_rgba(*ICE, a); c.fill()
    text(c, "CHIP BILL", 0, -110, 30, SPACE, a, GH)
    c.set_source_rgba(*STEEL, a)
    for k in range(6): c.rectangle(-90, -80 + k * 26, 180 - (k % 3) * 30, 8); c.fill()
    c.set_source_rgba(*SPACE, a); c.rectangle(-90, 112, 180, 3); c.fill()
    if ink > 0:   # signature squiggle
        c.set_source_rgba(*hexc("#1D4F82"), a); c.set_line_width(4)
        n = int(30 * ink)
        for i in range(n + 1):
            t = i / 30; px = -80 + 160 * t; py = 100 - 14 * math.sin(t * 18) * (1 - t * 0.5)
            (c.move_to if i == 0 else c.line_to)(px, py)
        c.stroke()
    # pen
    t = clamp(ink); px = -80 + 160 * t; py = 100 - 14 * math.sin(t * 18) * (1 - t * 0.5)
    if ink <= 0: px, py = 40 + 10 * math.sin(g * 2), 60 + 8 * math.cos(g * 2.4)
    c.save(); c.translate(px, py); c.rotate(-0.7)
    rrect(c, -8, -130, 16, 120, 6); c.set_source_rgba(*SLATE, a); c.fill()
    c.move_to(-8, -10); c.line_to(8, -10); c.line_to(0, 6); c.close_path(); c.set_source_rgba(*ORANGE, a); c.fill()
    c.restore()
    c.restore()


def quake(c, G, lon, lat, lt, t0, g, a=1.0):
    x, y, z = G.p(lon, lat)
    if lt < t0 or z < 0: return
    for k in range(3):
        u = ((lt - t0) * 0.8 + k / 3) % 1
        c.new_sub_path(); c.arc(x, y, 30 + 300 * u, 0, 6.2832); c.set_source_rgba(*ORANGE, (1 - u) * 0.7 * a); c.set_line_width(4); c.stroke()


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, CNC, seg(lt, 0.0, 3.0))
    orbit(c, G, g, 0.22 * (1 - seg(lt, 1.4, 2.4)))
    earth(c, G, g, HOT, 1, lift=6 + 6 * seg(lt, 2, 3))
    pin(c, G, *BJ, "CHINA", g, eout(seg(lt, 2.4, 2.9)), side=1, dy=-110)
    topfade(c, 600)
    hl(c, "AI CHIPS", "LOCKED OUT", ORANGE, lt + 0.7)
    tl = wt(0, "lock", d); tb = wt(0, "back.", d)
    def chippanel(a):
        glass(c, -200, -170, 400, 340, a, SKYB)
        chip(c, 0, 0, 0.82, a, g, 1 - 0.6 * seg(lt, tl + 0.3, tl + 0.8))
        padlock(c, 0, 10, 0.75, a * clamp(seg(lt, tl, tl + 0.3)), seg(lt, tl + 0.1, tl + 0.6))
    pop(c, 300, 1030, lt, -0.6, chippanel)
    pop(c, 720, 960, lt, 1.2, lambda a: badge(c, "MADE IN THE US", 0, 0, a, SKYB))
    pop(c, 720, 1060, lt, tb - 0.4, lambda a: badge(c, "CHINA HITS BACK", 0, 0, a))


def s1(c, lt, d, g):
    space(c, g)
    G = cam(CNC, USC, seg(lt, 0, 1.6))
    earth(c, G, g, {"USA": SKYB}, clamp(seg(lt, 0.6, 1.4)), lift=10)
    pin(c, G, *DC, "WASHINGTON", g, eout(seg(lt, 1.4, 1.8)), side=-1, dy=-120)
    topfade(c, 560)
    hl(c, "THE CHIP BILL", "TO BE SIGNED", ORANGE, lt)
    ts = wt(1, "sign", d); tc = wt(1, "congress", d); tv = wt(1, "votes", d)
    pop(c, 290, 1020, lt, 0.4, lambda a: (glass(c, -190, -190, 380, 380, a), bill_doc(c, 0, 0, 0.95, a, g, seg(lt, ts, ts + 1.2))))
    pop(c, 740, 920, lt, tc - 0.3, lambda a: (glass(c, -180, -150, 360, 220, a, SKYB), capitol(c, 0, 50, 0.6, a, g)))
    pop(c, 740, 1130, lt, tv - 0.2, lambda a: counter(c, 0, 0, "VOTES AGAINST", 0, a, ORANGE, w=330))


def s2(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 120 + lt, -40)
    topfade(c, 520)
    tt = wt(2, "tracked,", d); tsm = wt(2, "smuggled", d)
    hl(c, "THE BRAINS OF AI" if lt < tt - 0.2 else "EVERY CHIP", "" if lt < tt - 0.2 else "TRACKED", ORANGE, lt if lt < tt - 0.2 else lt - tt + 0.2)
    # big chip: shrinks and moves up once tracking starts
    k = ease(seg(lt, tt - 0.4, tt + 0.4))
    chip(c, lerp(540, 540, k), lerp(850, 640, k), lerp(1.25, 0.6, k), clamp(seg(lt, 0, 0.35)), g)
    if lt < tt:   # thinking sparks around the brain chip
        for i in range(10):
            an = i * 0.628 + g * 0.6; r = 260 + 30 * math.sin(g * 3 + i)
            x, y = 540 + r * math.cos(an), 850 + r * math.sin(an) * 0.8
            c.arc(x, y, 5, 0, 6.2832); c.set_source_rgba(*SKYB, 0.6 * (0.5 + 0.5 * math.sin(g * 5 + i))); c.fill()
    if lt > tt - 0.2:   # a belt of chips, each one tracked
        a = clamp(seg(lt, tt - 0.2, tt + 0.2))
        c.set_source_rgba(*STEEL, 0.5 * a); rrect(c, 110, 1000, 720, 14, 7); c.fill()
        for i in range(5):
            x = 140 + ((lt * 90 + i * 150) % 700)
            if lt > tsm and x > 610: continue
            mini_chip(c, x, 950, 0.8, a * clamp((800 - x) / 60)); tracker(c, x, 950, g, a, i)
        bx = 780
        box(c, bx, 940, 0.9, clamp(seg(lt, tsm - 0.6, tsm - 0.3)), 4 * math.sin(g * 30) * seg(lt, tsm, tsm + 0.2) * (1 - seg(lt, tsm + 0.4, tsm + 0.8)))
        pop(c, bx, 800, lt, tsm - 0.4, lambda a: badge(c, "TO CHINA", 0, 0, a, STEEL, 24))
        no_sign(c, bx, 940, 100 * eout(seg(lt, tsm, tsm + 0.35)), clamp(seg(lt, tsm, tsm + 0.2)))
        pop(c, 400, 1120, lt, tsm + 0.3, lambda a: badge(c, "NO SMUGGLING", 0, 0, a))


ALLY = [(JP, "JAPAN", "jap", -1, -120, (122, 33)), (NLc, "NETHERLANDS", "netherlands,", 1, -120, (80, 40))]


def s3(c, lt, d, g):
    space(c, g)
    G = cam((262, 39, 1250, 540, 1080), (75, 42, 560, 540, 1000), seg(lt, 0, 1.8))
    tj = wt(3, "japan", d); tn = wt(3, "netherlands,", d); tm = wt(3, "machines,", d) or wt(3, "chipmaking", d); ts = wt(3, "stop", d)
    hot = dict(HOT)
    if lt > tj - 0.2: hot["JPN"] = SKYB
    if lt > tn - 0.2: hot["NLD"] = SKYB
    earth(c, G, g, hot, 1, lift=6)
    for ll, nm, w, side, dy, end in ALLY:
        t0 = tj if nm == "JAPAN" else tn
        pin(c, G, *ll, nm, g, eout(seg(lt, t0, t0 + 0.4)), side=side, col=SKYB, dy=dy)
        if lt > tm:
            prog = 0.82 * seg(lt, tm, tm + 0.8)
            great_arc(c, G, ll, CN, prog, 0.9 * (1 - 0.6 * seg(lt, ts, ts + 0.4)), SKYB)
            if lt > ts:
                lo, la = gc(ll, CN, 0.82); x, y, z = G.p(lo, la)
                if z > 0: no_sign(c, x, y, 34 * eout(seg(lt, ts, ts + 0.3)), 1.0)
    pin(c, G, *CN, "", g, 1.0)
    topfade(c, 600)
    hl(c, "THE MACHINES", "THAT MAKE CHIPS", ORANGE, lt)
    pop(c, 330, 1110, lt, tm - 0.3, lambda a: (glass(c, -210, -130, 420, 230, a, SKYB), machine(c, 0, 20, 0.85, a, g)))
    pop(c, 730, 1150, lt, ts, lambda a: badge(c, "NO SALES TO CHINA", 0, 0, a, ORANGE, 26))


def s4(c, lt, d, g):
    space(c, g)
    tr = wt(4, "resolute", d); tsb = wt(4, "strike", d)
    dx, dy = shake(lt, tsb, tsb + 0.5, 12) if lt > tsb else (0, 0)
    G = cam((80, 40, 900, 540 + dx, 1050 + dy), (105, 34, 1500, 540 + dx, 1060 + dy), seg(lt, 0, d))
    earth(c, G, g, HOT, 1, lift=8 + 6 * seg(lt, tsb, tsb + 0.3))
    quake(c, G, *CN, lt, tsb, g)
    topfade(c, 560)
    hl(c, "CHINA WILL", "STRIKE BACK", ORANGE, lt)
    def qc(a):
        glass(c, -380, -110, 760, 220, a, ORANGE)
        text(c, "CHINA PROMISES", -330, -32, 30, STEEL, a, GH, align="l")
        text(c, "RESOLUTE", -330, 26, 52, ICE, a, GH, align="l")
        text(c, "COUNTERMEASURES", -330, 82, 52, ICE, a, GH, align="l")
    pop(c, 520, 980, lt, max(0.2, tr - 0.5), qc)


def s5(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 100 + lt, -42)
    topfade(c, 520)
    tb = wt(5, "ban", d); tr = wt(5, "rare", d); tmg = wt(5, "magnets", d); tf = wt(5, "factories", d)
    hl(c, "RARE EARTHS", "COULD BE BANNED", ORANGE, lt)
    banned = seg(lt, tb, tb + 0.3)
    pop(c, 230, 960, lt, 0.1, lambda a: ore(c, 0, 0, 1.2, a, g))
    pop(c, 230, 1110, lt, tr - 0.2, lambda a: text(c, "RARE EARTHS", 0, 0, 30, ICE, a, GH))
    pop(c, 540, 880, lt, tmg - 0.8, lambda a: magnet(c, 0, 0, 1.05, a, g))
    pop(c, 540, 1110, lt, tmg - 0.3, lambda a: text(c, "MAGNETS", 0, 0, 30, ICE, a, GH))
    pop(c, 810, 960, lt, tf - 0.4, lambda a: factory(c, 0, 0, 1.05, a, g))
    # flecks flowing from the ore to the magnet, until the ban
    for i in range(8):
        u = (lt * 0.6 + i / 8) % 1; x = lerp(320, 450, u); y = 930 + 30 * math.sin(u * 6.28 + i)
        if lt > tb and x > 370: continue
        c.arc(x, y, 6, 0, 6.2832); c.set_source_rgba(*ORANGE, 0.9 * clamp(seg(lt, 0.4, 0.8)) * clamp(u * 6) * clamp((1 - u) * 6)); c.fill()
    if lt > tb:   # gate slams between the ore and the magnet
        k = eout(seg(lt, tb, tb + 0.3))
        c.set_source_rgba(*ORANGE, 1); rrect(c, 380, 940 - 160 * k, 22, 320 * k, 10); c.fill()
        pop(c, 391, 720, lt, tb + 0.15, lambda a: padlock(c, 0, 0, 0.55, a, 1.0))
    if 0 < lt - tb < 0.18: c.set_source_rgba(1, 1, 1, 0.12 * (1 - (lt - tb) / 0.18)); c.paint()


def s6(c, lt, d, g):
    space(c, g)
    G = cam((105, 34, 1300, 540, 1060), (-170, 32, 430, 540, 980), seg(lt, 0, 2.0))
    tch = wt(6, "chips.", d)
    earth(c, G, g, {"CHN": ORANGE, "USA": SKYB}, 1, lift=6)
    great_arc(c, G, US, CN, seg(lt, 0.8, 1.6), 0.8, ICE)
    topfade(c, 600)
    hl(c, "TRADE FIGHT", "PAUSED", ORANGE, lt)
    m = int(6 * ease(seg(lt, 1.0, 2.4)))
    pop(c, 300, 1060, lt, 0.5, lambda a: counter(c, 0, 0, "MORE MONTHS", f"+{m}", a, ORANGE, w=320))
    def chipnot(a):
        glass(c, -190, -150, 380, 300, a, ORANGE)
        chip(c, 0, -20, 0.5, a, g, 0.6, "")
        no_sign(c, 0, -20, 0, 0)
        text(c, "NOT COVERED", 0, 110, 32, ORANGE, a, GH)
    pop(c, 740, 1040, lt, tch - 0.5, chipnot)


def s7(c, lt, d, g):
    space(c, g)
    G = cam((-170, 32, 430, 540, 980), (150, 30, 330, 540, 880), seg(lt, 0, 2.6)); orbit(c, G, g, 0.25 * seg(lt, 0.8, 1.8))
    earth(c, G, g, {"CHN": ORANGE, "USA": SKYB}, 1, dim=.85)
    an = 2.4 - lt * 1.1
    gx = G.cx + G.R * 1.3 * math.cos(an); gy = G.cy - G.R * 0.4 * math.sin(an) - 40
    if 140 < gx < 860: mini_chip(c, gx, gy, 0.7, clamp(seg(lt, 0.6, 1.0)))
    topfade(c, 620)
    hl(c, "CHIPS VS", "MAGNETS", ORANGE, lt)
    pop(c, 540, 1080, lt, 0.5, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))
    glass(c, 240, 1150, 600, 100, clamp(seg(lt, 0.9, 1.2)))
    text(c, "SEND IT TO A FRIEND", 540, 1192, 28, ICE, clamp(seg(lt, 0.9, 1.2)), BODY, True, track=2)
    text(c, "WHO WORKS IN TECH", 540, 1230, 28, ICE, clamp(seg(lt, 0.9, 1.2)), BODY, True, track=2)


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -24) for s in starts[2:]]
    fx += [(starts[0] + wt(0, "lock", durs[0]) + 0.5, "crack", -32), (starts[1] + wt(1, "sign", durs[1]), "stomp", -32),
           (starts[4] + wt(4, "strike", durs[4]), "stomp", -28), (starts[5] + wt(5, "ban", durs[5]), "crack", -30), (starts[7] + 0.6, "chest", -28)]
    return fx


EP = {"voice": "wd_aichips_en", "lines": LINES, "tempo": 1.0, "lead": 0.2, "gap": 0.25, "tail": 0.9, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.13, "sfx": sfx,
      "keys": ("america", "china", "ai", "chips", "back", "thursday", "trump", "sign", "bill", "congress", "no", "brains", "tracked", "smuggled",
               "japan", "netherlands", "machines", "chipmaking", "stop", "resolute", "countermeasures", "strike", "ban", "rare", "earths", "magnets",
               "six", "months", "save", "send", "tech")}
