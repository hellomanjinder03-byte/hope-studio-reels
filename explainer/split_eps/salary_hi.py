"""XAU HINDI: Papa ki 3,000 salary vs aapki 30,000, sone mein kaun aage? (remake of @whiteboard_wealth DhCSAv-ILkQ,
67,151 shares / 95,901 likes, 2.00M views, 367 s whiteboard story with a scoreboard). Same structure: the two
players (Papa 1995, a clerk on 3,000; you today on 30,000, 10 times more), round by round what one month's salary
buys, round 1 GOLD (Papa about 6 g, you about 2 g: 10x salary, 3x less gold), a round you win (petrol), the twist
(what you use up got cheaper, what you keep got dearer), then 'measure your salary in grams'. Cut to 40 s: gold round
in full, petrol as the one win, the twist, the close. Facts: 1995 India gold about Rs 4,658 per 10 g (about 466 a
gram); today's rate shown as an EXAMPLE (14,000 a gram), never a live rate or a call; petrol 1995 about Rs 23 a
litre, today about Rs 95 to 105. Bunty voice, saffron and teal look, scoreboard on top."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, CARD, PAPER, bar_gold, fmt
from split_eps.kit import save_box
from split_eps.kit30 import counter, guy, tile
from arena import stamp, bubble
from split_eps.scripts0101 import SALARY

CAP = {"hi": SALARY["cap"]}
SCORE = [(0, 0), (0, 0), (1, 0), (1, 1), (1, 1), (1, 1), (1, 1)]


def card(c, y0=560, y1=1260):
    rr(c, 110, y0, 860, y1 - y0, 24); c.set_source_rgba(*CARD, .92); c.fill_preserve(); c.set_source_rgba(*SAFF, .35); c.set_line_width(2.5); c.stroke()


def board(c, b, k, T):
    """scoreboard PAPA x : AAP y at the top of the card"""
    if k <= 0: return
    p, a = SCORE[b]
    rr(c, 300, 585, 480, 80, 18); c.set_source_rgba(.02, .02, .04, .95 * k); c.fill()
    text(c, f"PAPA {p}", 420, 642, 40, SAFF, k, "anton"); text(c, ":", 540, 642, 40, WHITE, k, "anton"); text(c, f"{a} AAP", 660, 642, 40, TEAL, k, "anton")


def coins(c, x, base, n, k, T):
    """a stack of n gold coins growing from the base"""
    for i in range(int(n + .999)):
        kk = clamp(n - i)
        y = base - i * 22 - 50 * (1 - eout(kk))
        c.save(); c.translate(x + 4 * math.sin(T * 3 + i), y); c.scale(1, .35)
        c.arc(0, 0, 60, 0, 2 * math.pi); c.set_source_rgba(*GOLD, kk); c.fill_preserve(); c.set_source_rgba(.6, .4, .05, kk); c.set_line_width(5); c.stroke(); c.restore()


def b0(x):
    c, T = x.c, x.T
    card(c)
    guy(c, 330, 1090, SAFF, 1, 1.5, T, arms=.2)
    guy(c, 750, 1090, TEAL, 1, 1.5, T, arms=.2 + .2 * math.sin(T * 3))
    text(c, "PAPA 1995", 330, 690, 38, SAFF, 1, "anton"); text(c, "AAP AAJ", 750, 690, 38, TEAL, 1, "anton")
    v1 = 3000 * eout(clamp(.3 + x.f * 2)); v2 = 30000 * eout(clamp(x.f * 2 - .1))
    pill(c, "Rs " + fmt(v1), 330, 770, 1, PAPER, INK, 36, 12)
    pill(c, "Rs " + fmt(v2), 750, 770, clamp(.3 + x.k(x.ws("aapki"), .1)), PAPER, INK, 36, 12)
    pill(c, "10 GUNA ZYADA", 750, 1170, x.k(x.ws("Das"), .1), TEAL, INK, 30, 12)
    kp = x.k(x.ws("Phir"), .1)
    if kp > 0:
        coins(c, 330, 1180, 3 * kp, 1, T)
        stamp(c, "SONE MEIN PAPA AAGE", 540, 860, kp, SAFF, 44)


def b1(x):
    c, T = x.c, x.T
    card(c); board(c, 1, 1, T)
    guy(c, 250, 1120, SAFF, 1, 1.3, T, arms=.4)
    pill(c, "1995: Rs 466 / GRAM", 600, 740, clamp(.4 + x.k(x.ws("466"), .1)), PAPER, INK, 34, 12)
    n = 6 * eout(clamp((x.f - x.ws("Papa")) * 1.8))
    coins(c, 600, 1160, n, 1, T)
    counter(c, f"{n:.0f} GRAM", 820, 1060, 64, GOLD, clamp(n))
    pill(c, "Rs 3,000", 250, 860, 1, SAFF, INK, 30, 12)


def b2(x):
    c, T = x.c, x.T
    card(c); board(c, 2, x.k(x.ws("kam"), .1), T)
    pill(c, "EXAMPLE RATE: Rs 14,000 / GRAM", 540, 740, clamp(.4 + x.k(0, .1)), PAPER, INK, 30, 12)
    coins(c, 330, 1120, 6, 1, T)
    n = 2 * eout(clamp((x.f - x.ws("salary")) * 2.5))
    coins(c, 750, 1120, n, 1, T)
    text(c, "PAPA: 6 G", 330, 1215, 38, SAFF, 1, "anton"); text(c, f"AAP: {n:.0f} G", 750, 1215, 38, TEAL, 1, "anton")
    stamp(c, "10 GUNA SALARY, 3 GUNA KAM SONA", 540, 860, x.k(x.ws("teen"), .1), DN, 38)


def can(c, x, base, h, col, lab, k, T):
    if k <= 0: return
    hh = h * eout(k)
    rr(c, x - 80, base - hh, 160, hh, 16); c.set_source_rgba(*col, .95); c.fill()
    wv = 6 * math.sin(T * 4 + x)
    c.set_source_rgba(1, 1, 1, .25); c.set_line_width(4); c.move_to(x - 70, base - hh + 18 + wv); c.line_to(x + 70, base - hh + 18 - wv); c.stroke()
    text(c, lab, x, base - hh - 20, 44, col, 1, "anton")


def b3(x):
    c, T = x.c, x.T
    card(c); board(c, 3, x.k(x.ws("jeete"), .1), T)
    pill(c, "PETROL ROUND", 330, 740, clamp(.4 + x.k(0, .1)), SAFF, INK, 34, 12)
    text(c, "Rs 23 / L", 330, 1215, 34, WHITE, clamp(.4 + x.k(x.ws("23"), .1)), "anton")
    text(c, "Rs 100 / L", 750, 1215, 34, WHITE, x.k(x.ws("100"), .1), "anton")
    can(c, 330, 1160, 160, SAFF, "130 L", clamp(.25 + x.k(x.ws("130"), .2)), T)
    can(c, 750, 1160, 290, TEAL, "300 L", clamp(.15 + x.k(x.ws("300"), .2)), T)
    stamp(c, "AAP JEETE", 720, 740, x.k(x.ws("jeete"), .1), UP, 48)


def b4(x):
    c, T = x.c, x.T
    card(c); board(c, 4, 1, T)
    pill(c, "SASTA HUA", 320, 740, clamp(.4 + x.k(0, .1)), UP, INK, 32, 12)
    pill(c, "MEHNGA HUA", 760, 740, x.k(x.ws("rakhi"), .1), DN, WHITE, 32, 12)
    for i, s in enumerate(("PETROL", "PHONE")):
        tile(c, 200, 820 + i * 170, 240, 140, (0.85, 0.95, 0.88), s, clamp(.4 + x.k(0, .1) - i * .2 + .2 * math.sin(T * 2 + i) * 0))
    for i, (s, w) in enumerate((("SONA", "sona"), ("GHAR", "ghar"))):
        tile(c, 640, 820 + i * 170, 240, 140, GOLD if i == 0 else PAPER, s, x.k(x.ws(w), .1))
    for i in range(6):   # a gold shimmer on the keep side
        sx = 760 + 110 * math.sin(T * 1.7 + i * 1.3); sy = 880 + 60 * math.cos(T * 1.2 + i)
        c.arc(sx, sy, 5, 0, 2 * math.pi); c.set_source_rgba(*GOLD, .8 * x.k(x.ws("sona"), .1)); c.fill()


def b5(x):
    c, T = x.c, x.T
    card(c)
    text(c, "SALARY", 540, 760, 60, WHITE, clamp(.4 + x.k(0, .1)), "anton")
    text(c, "Rs", 330, 900, 80, MUTED, clamp(.4 + x.k(0, .1)), "anton")
    c.set_source_rgba(*DN, x.k(x.ws("nahi"), .1)); c.set_line_width(12); c.move_to(250, 870); c.line_to(410, 870); c.stroke()
    kg = x.k(x.ws("gram"), .1)
    if kg > 0:
        c.save(); c.translate(720, 880); c.scale(eob(kg), eob(kg)); bar_gold(c, 0, 0, 1.6); c.restore()
        text(c, "GRAM", 720, 1000, 56, GOLD, kg, "anton")
    bubble(c, "MERI SALARY = ___ GRAM", 540, 1150, x.k(x.ws("Comment"), .1), PAPER, INK, 34)


def b6(x):
    c, T = x.c, x.T
    card(c)
    coins(c, 330, 900, 6, 1, T); coins(c, 750, 900, 2, 1, T)
    text(c, "6 G", 330, 960, 44, SAFF, 1, "anton"); text(c, "2 G", 750, 960, 44, TEAL, 1, "anton")
    save_box(c, clamp(.2 + x.k(x.ws("Save"), .1)), 1120)


EP = {"voice": {"hi": "salary_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.05}, "gap": 0.22,
      "hook": {"hi": ["PAPA 3,000 vs AAP 30,000", "SONE MEIN PAPA AAGE KYUN?"]},
      "foot": {"hi": "1995 rate lagbhag. Aaj ka rate sirf example. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (0.16, 0.78, 0.74))}, "music": "m07_indian_fusion.mp3",
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True}
