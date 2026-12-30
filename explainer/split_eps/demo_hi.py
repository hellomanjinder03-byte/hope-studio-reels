"""XAU HINDI story: demo ka confidence, fees ke 15,000 (remake of @fx__biz DgW2_eao-Y0, 16,720 shares / 153K likes, 2.81M
views, a 95 s voiced cartoon episode). Same beats: last night's demo profit, the exam fees on the table, the friend
says don't, he puts it in live anyway, gold near a strong high, a big buy with no stop loss, two minutes of profit,
the move above the high was a trap, news, one red candle, 980 left in 10 minutes. The original ends on 'part 3'; ours
gives the answer it holds back: 3 rules (demo profit is not proof, only money you can afford to lose, stop loss before
entry) and 'fees ka paisa trading ka paisa nahi hota'. Our own student Sonu (no real people, no broker or app names).
Viraj voice (story), saffron and teal look."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, series, candles, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, CARD, PAPER, header, fmt
from split_eps.kit import save_box
from split_eps.kit30 import counter, guy, plan_row, chart_line
from arena import stamp, bubble
from split_eps.scripts30 import DEMO

CAP = {"hi": DEMO["cap"]}
R = (150, 600, 910, 1000)
HIGH = .62
PATH = [(0, .30), (.15, .45), (.28, .62), (.38, .50), (.5, .56), (.62, .60), (.72, .70), (.78, .64), (.84, .45), (.92, .18), (1, .10)]


def card(c, y0=560, y1=1260):
    rr(c, 110, y0, 840, y1 - y0, 24); c.set_source_rgba(*CARD, .92); c.fill_preserve(); c.set_source_rgba(*SAFF, .35); c.set_line_width(2.5); c.stroke()


def envelope(c, x, y, k, s=1.0, T=0, open_=0.0):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * eob(k), s * eob(k)); c.rotate(.03 * math.sin(T * 2))
    rr(c, -150, -90, 300, 180, 12); c.set_source_rgba(*PAPER, 1); c.fill()
    c.move_to(-150, -90); c.line_to(0, -10 - 120 * open_); c.line_to(150, -90); c.set_source_rgba(.75, .7, .6, 1); c.set_line_width(5); c.stroke()
    text(c, "EXAM FEES", 0, 30, 34, INK, 1, "anton"); text(c, "Rs 15,000", 0, 72, 30, DN, 1, "anton")
    c.restore()


def screen(c, x, y, w, h, title, col, k=1.0):
    if k <= 0: return
    rr(c, x - w / 2, y - h / 2, w, h, 20); c.set_source_rgba(.04, .05, .08, k); c.fill_preserve()
    c.set_source_rgba(*col, k); c.set_line_width(5); c.stroke()
    pill(c, title, x, y - h / 2 + 4, k, col, INK, 24, 10)


def b0(x):
    c, T = x.c, x.T
    card(c)
    guy(c, 260, 1230, SAFF, 1, 1.0, T, arms=.6, sad=T > 2.5)
    envelope(c, 690, 1100, 1, .9, T, clamp(T / 2))
    k = clamp((T - .4) / 4)
    v = 15000 - (15000 - 980) * ease(k)
    counter(c, f"Rs {fmt(v)}", 600, 780, 110, DN if k > .1 else WHITE, 1)
    text(c, f"{int(10 * k)} MINUTE", 600, 860, 36, MUTED, 1, "anton")


def b1(x):
    c, T = x.c, x.T
    card(c)
    screen(c, 540, 790, 640, 300, "DEMO ACCOUNT", UP)
    v = 10000 + 38000 * eout(clamp(.15 + x.f * 1.2))
    counter(c, f"+ Rs {fmt(v)}", 540, 830, 84, UP, 1)
    stamp(c, "NAKLI PAISA", 700, 700, x.k(x.ws("Nakli"), .1), GOLD, 40, .1)
    guy(c, 540, 1230, SAFF, 1, 1.0, T, arms=1 + .2 * math.sin(T * 6))
    pill(c, "KOI DAR NAHI", 820, 1050, x.k(x.ws("dar"), .1), TEAL, INK, 26, 12)


def b2(x):
    c, T = x.c, x.T
    card(c)
    envelope(c, 540, 760, 1, .9, T)
    guy(c, 300, 1230, SAFF, 1, 1.0, T, arms=.2)
    guy(c, 760, 1230, TEAL, clamp(.3 + x.k(x.ws("Dost"), .1)), 1.0, T, arms=.6)
    bubble(c, "MAT LAGA!", 760, 960, x.k(x.ws("mat"), .1), WHITE, INK, 34)
    kn = x.k(x.ws("nahi"), .1)
    if kn > 0:
        c.save(); c.translate(300, 1030); c.rotate(.25 * math.sin(T * 10) * kn)
        text(c, "NAHI", 0, 0, 44, DN, kn, "anton"); c.restore()


def chart(c, k, col_end=None):
    rr(c, R[0] - 20, R[1] - 20, R[2] - R[0] + 40, R[3] - R[1] + 40, 18); c.set_source_rgba(.03, .04, .07, 1); c.fill()
    yh = R[3] - HIGH * (R[3] - R[1])
    c.set_source_rgba(*GOLD, .9); c.set_line_width(3); c.set_dash([12, 8]); c.move_to(R[0], yh); c.line_to(R[2], yh); c.stroke(); c.set_dash([])
    text(c, "PURANA HIGH", R[0] + 10, yh - 14, 24, GOLD, 1, "bold", "l")
    return chart_line(c, R, PATH, k, col_end or WHITE)


def b3(x):
    c, T = x.c, x.T
    card(c)
    ex, ey = chart(c, clamp(.35 + x.f * .35) * .7)
    kb = x.k(x.ws("buy"), .1)
    pill(c, "BADA BUY", ex, ey - 60, kb, UP, INK, 28, 12)
    ks = x.k(x.ws("bina"), .1)
    stamp(c, "STOP LOSS: NAHI", 540, 1090, ks, DN, 50)
    pill(c, "STOP LOSS = NUKSAAN KI AUTOMATIC SEEMA", 540, 1195, x.k(x.ws("yaani"), .1), TEAL, INK, 24, 10)


def b4(x):
    c, T = x.c, x.T
    card(c)
    u = .7 + .3 * clamp((x.f - .05) / .8)
    ex, ey = chart(c, u, UP if u < .76 else DN)
    pill(c, "2 MINUTE PROFIT", 420, 650, x.k(0, .1) * (1 - x.k(x.ws("trap"), .1)), UP, INK, 26, 12)
    stamp(c, "TRAP", 720, 660, x.k(x.ws("trap"), .1), DN, 50)
    kc = x.k(x.ws("candle"), .2)
    if kc > 0:   # the big red news candle
        cx = R[0] + .9 * (R[2] - R[0]); ya = R[3] - .66 * (R[3] - R[1]); yb = R[3] - (.66 - .52 * eout(kc)) * (R[3] - R[1])
        c.set_source_rgba(*DN, .95); c.set_line_width(6); c.move_to(cx, ya - 20); c.line_to(cx, yb + 20); c.stroke()
        rr(c, cx - 30, ya, 60, max(8, yb - ya), 6); c.fill()
    kn = x.k(x.ws("News"), .1)
    pill(c, "NEWS!", 300, 1080, kn, DN, WHITE, 32, 14)
    lossk = clamp((x.f - x.ws("loss")) / .35) if x.ws("loss") < 1 else 0
    loss = 14020 * eout(lossk)
    counter(c, f"LOSS Rs {fmt(loss)}", 640, 1100, 60, DN, clamp(lossk * 4))
    text(c, f"BACHE: Rs {fmt(15000 - loss)}", 640, 1190, 34, WHITE, clamp(lossk * 4), "anton")


def b5(x):
    c, T = x.c, x.T
    card(c)
    header(c, "3 RULE", clamp(.4 + x.k(0, .1)), T, SAFF, 650)
    rows = [("DEMO PROFIT = SABOOT NAHI", "Demo"), ("SIRF UTNA JITNA KHO SAKO", "Sirf"), ("ENTRY SE PEHLE STOP LOSS", "entry")]
    for i, (s, w) in enumerate(rows):
        kw = x.k(x.ws(w, 0), .1)
        plan_row(c, i, s, clamp(.35 + kw) if i == 0 else kw, x.k(x.ws(w) + .12, .1), 790, 140, 780, 150, SAFF)


def b6(x):
    c, T = x.c, x.T
    card(c)
    envelope(c, 540, 1110, 1, .7, T)
    pill(c, "FEES KA PAISA, TRADING KA NAHI", 540, 660, clamp(.3 + x.k(0, .1)), PAPER, INK, 30, 12)
    save_box(c, x.k(x.ws("Save"), .1), 860)


EP = {"voice": {"hi": "demo_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.0}, "gap": 0.22,
      "hook": {"hi": ["DEMO PROFIT, PHIR FEES GAYI", "15,000 SE 980, SIRF 10 MINUTE"]},
      "foot": {"hi": "Kahani, asli log nahi. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (0.9, 0.3, 0.35))}, "music": "m04_dark_trap.mp3",
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True}
