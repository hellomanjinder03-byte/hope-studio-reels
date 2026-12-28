"""NEWS 28 Dec 2026: Strategy (the biggest company holder of bitcoin) bought no bitcoin in the week of 21 to 27 Dec.
Checked with same day sources (28 Dec 2026): The Block (Kyle Baird), Benzinga (Parshwa Turakhiya), Quartz (Cris Tolomia), Fortune (bitcoin price).
- 855,000 BTC held, unchanged (The Block, Benzinga). 855,000 / 21,000,000 = 4.07% (Benzinga: about 4.07% of max supply).
- Eight week buying streak ended (Quartz headline, Benzinga).
- Raised $300M by selling about 4.87M common shares (The Block, Benzinga, Quartz).
- $242.6M bought back 2.48M STRC preferred shares; $57.4M to cash (all three).
- Average cost $75,340 per coin (The Block, Benzinga). Total cost $64.42B (Benzinga; 855,000 x 75,340 = $64.4B).
- Bitcoin about $48,500 (The Block); $48,232 at 6:45 ET (Fortune).
- Paper loss: 855,000 x (75,340 - 48,500) = $22.9B; The Block: over $23.1B at its quoted price -> "about 23 billion".
No reason was given in the filing; we do not guess one. No real person is shown; the company is a plain building and a vault, no logo."""
import math, random
from mk import *
from mk_eps.trillion import cam, room
from mk_eps.btchalf import btc, pop
from mk_eps.millioneach import pill, backdrop

LINES = ["The company with more bitcoin than any other company just stopped buying. After eight weeks in a row.",
         "It's called Strategy. It holds 855,000 bitcoin. About four percent of all the bitcoin that will ever exist.",
         "The trick: sell its own shares, then turn the cash into more coins.",
         "Last week it raised 300 million dollars. Bitcoin bought? Zero.",
         "243 million went to buy back its own special shares. 57 million went into cash.",
         "Here's why people noticed. It paid about 75,000 dollars per coin. Today, one bitcoin is about 48,500.",
         "On paper, that's a loss of about 23 billion dollars. But it only becomes a real loss if it sells.",
         "Nervous, or just waiting? Comment BUY or WAIT, and send this to your crypto friend."]


def blink(g, o=0): return 1.0 if (g + o) % 2.6 < 0.1 else 0


def vault(c, x, y, w, h, fill, g, a=1.0, door=0.0, label=None):
    """big vault seen front on, glass window showing the coin pile at height `fill` (0..1)"""
    rrect(c, x - w / 2 - 20, y - h - 20, w + 40, h + 40, 30); c.set_source_rgba(*hexc("#2A2C34"), a); c.fill()
    rrect(c, x - w / 2, y - h, w, h, 22); c.set_source_rgba(*hexc("#0E0F16"), a); c.fill()
    c.save(); rrect(c, x - w / 2, y - h, w, h, 22); c.clip()
    top = y - h * fill
    vgrad(c, x - w / 2, top, w, y - top, hexc("#C99A4E"), hexc("#7A5A2C"), a, a)
    r = random.Random(3)
    for i in range(int(60 * fill) + 6):
        cx = x - w / 2 + r.uniform(0, w); cy = top + r.uniform(0, max(10, y - top))
        btc(c, cx, cy, 26, 0.9 * a, r.uniform(-0.6, 0.6) + 0.1 * math.sin(g * 2 + i))
    glow(c, x, top, w * 0.6, GOLD, 0.3 * a)
    c.restore()
    for k in range(5):
        c.set_source_rgba(*PAPER, 0.06 * a); c.rectangle(x - w / 2 + 10 + k * w / 5, y - h, 6, h); c.fill()
    if label:
        font(c, BODY, 26, True); tw = c.text_extents(label)[4]
        rrect(c, x - tw / 2 - 26, y - h - 82, tw + 52, 50, 10); c.set_source_rgba(*BRONZE, a); c.fill()
        text(c, label, x, y - h - 47, 26, BASE, a, BODY, True, track=3)


def s0(c, lt, d, g):
    # HOOK: weekly feed ticks WEEK 1..8 BOUGHT (every 0.32 s) -> WEEK 9 "0 BTC" slams red, shake, coin rain freezes
    tS = 0.35 + 8 * 0.32 + 0.1
    z = punch(lt, (0.35, 1.3, tS), 0.06); sx, sy = shake(lt, tS, tS + 0.45, 13)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    backdrop(c, g, 0.4)
    # coins pouring into the vault until the stop
    if lt < tS:
        rain(c, lt, 0.0, 16, 5, "coin", x0=600, x1=980, y_end=1100, speed=800)
    vault(c, 790, 1220, 330, 520, 0.55 + 0.25 * ease(seg(lt, 0, tS)), g, 1, label="COMPANY VAULT")
    c.restore()
    headline(c, "THE BIGGEST BUYER", "JUST STOPPED", RED, lt)
    # weekly feed card on the left
    x0, y0 = 70, 560
    rrect(c, x0, y0, 470, 640, 26); c.set_source_rgba(*NIGHT, 0.95); c.fill_preserve(); c.set_source_rgba(*PAPER, 0.2); c.set_line_width(2); c.stroke()
    text(c, "BITCOIN BOUGHT", x0 + 235, y0 + 55, 26, SAGE, 1, BODY, True, track=3)
    n = int(clamp((lt - 0.35) / 0.32, 0, 8))
    for i in range(8):
        if i >= n and lt < 0.35 + i * 0.32: continue
        yy = y0 + 90 + i * 56
        k = eout(seg(lt, 0.35 + i * 0.32, 0.55 + i * 0.32))
        text(c, f"WEEK {i + 1}", x0 + 40, yy + 38, 30, PAPER, k, BODY, True, align="l")
        text(c, "BOUGHT ✓", x0 + 430, yy + 38, 30, LIME, k, BODY, True, align="r")
    if lt > tS:
        k = back(seg(lt, tS, tS + 0.35)); a = clamp(seg(lt, tS, tS + 0.2))
        c.save(); c.translate(540, 1110); c.rotate(-0.05); c.scale(max(k, 0.02), max(k, 0.02))
        glow(c, 0, 0, 380, RED, 0.25 * a)
        rrect(c, -300, -70, 600, 140, 24); c.set_source_rgba(*WINE, 0.9 * a); c.fill_preserve(); c.set_source_rgba(*RED, a); c.set_line_width(5); c.stroke()
        text(c, "THIS WEEK: 0 BTC", 0, 26, 68, PAPER, a)
        c.restore()
    flash(c, lt, tS, RED, 0.25)


def s1(c, lt, d, g):
    backdrop(c, g, 0.35)
    # company building plaque + vault filling with the counter
    n = int(lerp(800000, 855000, ease(seg(lt, 1.0, 3.0))) / 1000) * 1000
    vault(c, 540, 1200, 600, 330, 0.15 + 0.7 * ease(seg(lt, 1.0, 3.0)), g, 1, label="STRATEGY")
    k = eout(seg(lt, 0.9, 1.3))
    text(c, f"{n:,}", 540, 420, 150, GOLD, k)
    text(c, "BITCOIN HELD", 540, 480, 34, SAGE, k, BODY, True, track=4)
    # 4% ring of all bitcoin ever
    t4 = 3.6
    if lt > t4:
        a = eout(seg(lt, t4, t4 + 0.3)); sw = 0.0407 * ease(seg(lt, t4 + 0.2, t4 + 1.3))
        c.set_source_rgba(*NIGHT, 0.9 * a); c.arc(300, 660, 110, 0, 6.2832); c.fill()
        c.set_source_rgba(*PAPER, 0.15 * a); c.set_line_width(24); c.arc(300, 660, 84, 0, 6.2832); c.stroke()
        c.set_source_rgba(*GOLD, a); c.arc(300, 660, 84, -math.pi / 2, -math.pi / 2 + 6.2832 * max(sw, 0.004)); c.stroke()
        text(c, "4%", 300, 682, 60, GOLD, a)
        text(c, "OF ALL THE BITCOIN", 690, 650, 36, PAPER, a, BODY, True)
        text(c, "THAT WILL EVER EXIST", 690, 700, 36, PAPER, a, BODY, True)
        text(c, "21 MILLION", 690, 760, 30, SAGE, a, BODY, True, track=3)


def certificate(c, x, y, s, a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -70, -48, 140, 96, 6); c.set_source_rgba(*PAPER, a); c.fill()
    rrect(c, -60, -38, 120, 76, 4); c.set_source_rgba(*BRONZE, a); c.set_line_width(3); c.stroke()
    text(c, "SHARE", 0, 8, 26, NAVY, a, BODY, True, track=2)
    c.restore()


def s2(c, lt, d, g):
    backdrop(c, g, 0.3)
    headline(c, None, "THE TRICK", GOLD, lt, y=210)
    # three stations: SHARES -> CASH -> COINS, items flowing along a belt
    xs = [200, 540, 880]; y = 800
    labs = ["SELL SHARES", "GET CASH", "BUY COINS"]
    for i, x in enumerate(xs):
        k = back(seg(lt, 0.1 + i * 0.35, 0.5 + i * 0.35))
        if k <= 0: continue
        c.save(); c.translate(x, y); c.scale(max(k, 0.02), max(k, 0.02))
        c.arc(0, 0, 120, 0, 6.2832); c.set_source_rgba(*NIGHT, 0.95); c.fill_preserve(); c.set_source_rgba(*GOLD, 0.6); c.set_line_width(3); c.stroke()
        if i == 0: certificate(c, 0, 0, 1.1, 1, 0.08 * math.sin(g * 3))
        elif i == 1: bill(c, 0, 0, 0.1 * math.sin(g * 3), 1.2)
        else: btc(c, 0, 0, 62, 1, 0.3 * math.sin(g * 3))
        c.restore()
        tag(c, labs[i], x, y + 190, PAPER, clamp(seg(lt, 0.3 + i * 0.35, 0.6 + i * 0.35)))
    # arrows + travelling items
    for j in range(2):
        a = clamp(seg(lt, 0.8 + j * 0.35, 1.1 + j * 0.35))
        c.set_source_rgba(*GOLD, 0.7 * a); c.set_line_width(6)
        c.move_to(xs[j] + 135, y); c.line_to(xs[j + 1] - 145, y); c.stroke()
        c.move_to(xs[j + 1] - 145, y); c.line_to(xs[j + 1] - 165, y - 14); c.line_to(xs[j + 1] - 165, y + 14); c.close_path(); c.fill()
        u = ((lt - 1.2) * 0.9 + j * 0.5) % 1
        if lt > 1.2:
            px = lerp(xs[j] + 130, xs[j + 1] - 150, u)
            (certificate(c, px, y - 70, 0.5, 1) if j == 0 else bill(c, px, y - 70, 0, 0.6))
    # the loop arrow back
    a = clamp(seg(lt, 2.0, 2.4))
    if a > 0:
        c.set_source_rgba(*SAGE, 0.6 * a); c.set_line_width(4); c.set_dash([12, 10], -g * 30)
        c.move_to(880, 1010); c.curve_to(880, 1130, 200, 1130, 200, 1010); c.stroke(); c.set_dash([])
        text(c, "AGAIN AND AGAIN", 540, 1150, 30, SAGE, a, BODY, True, track=3)


def s3(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 900)
    backdrop(c, g, 0.35)
    c.restore()
    tag(c, "WEEK OF DEC 21 TO 27", 540, 260, PAPER)
    v = 300e6 * ease(seg(lt, 0.2, 1.6))
    k = eout(seg(lt, 0.1, 0.4))
    tag(c, "CASH RAISED", 540, 470, SAGE, k)
    text(c, "${:,.0f}".format(round(v / 1e5) * 1e5), 540, 620, 118, LIME, k)
    rain(c, lt, 0.3, 14, 7, "bill", dur=1.6, y_end=900)
    tS = 2.4
    if lt > tS:
        k = back(seg(lt, tS, tS + 0.35)); a = clamp(seg(lt, tS, tS + 0.2))
        c.save(); c.translate(540, 940); c.scale(max(k, 0.02), max(k, 0.02))
        card(c, -260, -110, 520, 220, "0", "BITCOIN BOUGHT", RED, a, 150)
        c.restore()
        flash(c, lt, tS, RED, 0.2)


def s4(c, lt, d, g):
    backdrop(c, g, 0.3)
    tag(c, "WHERE THE $300M WENT", 540, 260, PAPER)
    # one long bar that splits: 242.6 buyback, 57.4 cash
    x0, x1, y = 110, 970, 620; wfull = x1 - x0
    k = ease(seg(lt, 0.2, 1.0))
    rrect(c, x0, y, wfull * k, 110, 22); c.set_source_rgba(*LIME, 0.35); c.fill()
    sp = ease(seg(lt, 1.0, 1.6))
    wb = wfull * 242.6 / 300
    if sp > 0:
        rrect(c, x0, y, wb * sp, 110, 22); c.set_source_rgba(*GOLD, 1); c.fill()
        text(c, "$243M", x0 + 30, y + 75, 60, BASE, sp, align="l")
    k2 = ease(seg(lt, 2.6, 3.1))
    if k2 > 0:
        rrect(c, x0 + wb + 8, y, (wfull - wb - 8) * k2, 110, 22); c.set_source_rgba(*PAPER, 1); c.fill()
        text(c, "$57M", x0 + wb + 8 + (wfull - wb - 8) / 2, y + 75, 44, BASE, k2)
    # labels under the bar
    if sp > 0:
        certs = int(6 * ease(seg(lt, 1.0, 2.4)))
        for i in range(certs): certificate(c, 250 + i * 70, 930 - i * 6, 0.9, 1, 0.1 * math.sin(g * 2 + i))
        tag(c, "BOUGHT BACK ITS OWN SPECIAL SHARES", 430, 830, GOLD, sp)
    if k2 > 0:
        for i in range(3): bill(c, 860, 1000 - i * 20, 0.05 * i, 1.0, k2)
        tag(c, "INTO CASH", 860, 830, PAPER, k2)
    a = clamp(seg(lt, 3.6, 4.0))
    if a > 0:
        btc(c, 540, 1140, 60, a * 0.35)
        c.set_source_rgba(*RED, a); c.set_line_width(10); c.move_to(480, 1080); c.line_to(600, 1200); c.stroke()
        tag(c, "BITCOIN: NONE", 540, 1000, RED, a)


def s5(c, lt, d, g):
    backdrop(c, g, 0.3)
    k1 = back(seg(lt, 1.4, 1.8)); a1 = clamp(seg(lt, 1.4, 1.6))
    tag(c, "WHY PEOPLE NOTICED", 540, 260, PAPER, eout(seg(lt, 0, 0.4)))
    if a1 > 0:
        c.save(); c.translate(300, 560); c.scale(max(k1, 0.02), max(k1, 0.02)); card(c, -220, -100, 440, 200, "$75,340", "PAID PER COIN", GOLD, a1, 84); c.restore()
        btc(c, 300, 870, 110, a1, 0.2 * math.sin(g * 2))
    t2 = 3.6
    k2 = back(seg(lt, t2, t2 + 0.4)); a2 = clamp(seg(lt, t2, t2 + 0.2))
    if a2 > 0:
        v = lerp(75340, 48500, ease(seg(lt, t2, t2 + 1.4)))
        c.save(); c.translate(780, 560); c.scale(max(k2, 0.02), max(k2, 0.02)); card(c, -220, -100, 440, 200, "${:,.0f}".format(round(v / 100) * 100), "ONE BITCOIN TODAY", RED, a2, 84); c.restore()
        btc(c, 780, 870, 110 * v / 75340, a2, 0.2 * math.sin(g * 2))
        c.set_source_rgba(*RED, a2); c.set_line_width(8); c.move_to(450, 560); c.line_to(540, 560); c.stroke()
        c.move_to(556, 560); c.line_to(530, 542); c.line_to(530, 578); c.close_path(); c.fill()
        if lt > t2 + 1.5: tag(c, "DOWN ABOUT 36%", 780, 1080, RED, eout(seg(lt, t2 + 1.5, t2 + 1.8)))


def s6(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 900)
    backdrop(c, g, 0.25)
    glow(c, 540, 700, 600, WINE, 0.2)
    c.restore()
    v = 23e9 * ease(seg(lt, 0.2, 2.0))
    k = eout(seg(lt, 0.1, 0.4))
    tag(c, "ON PAPER", 540, 420, SAGE, k)
    text(c, "−${:,.1f} BILLION".format(v / 1e9).replace(".0 B", " B"), 540, 600, 110, RED, k)
    text(c, "855,000 × ($75,340 − $48,500)", 540, 680, 32, SAGE, k * 0.9, BODY, True)
    t2 = d * 0.5
    if lt > t2:
        kk = back(seg(lt, t2, t2 + 0.4)); a = clamp(seg(lt, t2, t2 + 0.25))
        c.save(); c.translate(540, 940); c.rotate(-0.06); c.scale(max(kk, 0.02), max(kk, 0.02))
        rrect(c, -330, -80, 660, 160, 22); c.set_source_rgba(*NIGHT, 0.9 * a); c.fill_preserve(); c.set_source_rgba(*GOLD, a); c.set_line_width(6); c.stroke()
        text(c, "REAL ONLY IF IT SELLS", 0, 24, 62, GOLD, a)
        c.restore()


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    room(c, g)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.2)
    person(c, 540, 1290, 1.35, {"phone": True, "arm_r": -0.35, "fore_r": 1.9, "arm_l": 0.12 + 0.1 * math.sin(g * 2), "fore_l": -0.1,
                                 "look": 0.3 * math.sin(g * 1.3), "blink": blink(g), "smile": 0.3})
    c.restore()
    headline(c, "NERVOUS, OR", "JUST WAITING?", GOLD, lt)
    pill(c, "COMMENT BUY OR WAIT", lt, 1.4, 1110, GOLD, 760, size=54)


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    out += [(starts[3] + 0.4, "register", -24), (starts[3] + 2.45, "stomp", -24), (starts[6] + durs[6] * 0.5, "stomp", -26)]
    return out


EP = {"voice": "btcpause2", "lines": LINES, "tempo": 1.08, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("bitcoin", "stopped", "strategy", "855,000", "trick", "zero", "noticed", "paper", "sells", "wait", "buy")}
