"""8 US news that move gold (remake of the structure of @tradewith_gopal Dg1sQs7zILq, 197K views, 2,817 shares):
hook (gold can drop $100 in a minute, not because of the chart) -> a road journey past 8 numbered milestones, one news
event per board with its rule -> cheat sheet. Our words, our drawings, Aman walks the road. Education only."""
from paper import *

ITEMS = [  # (num, name, sub_en, sub_hi, cond_en, cond_hi, dir)
    (1, "NFP", "JOBS REPORT", "JOBS REPORT", "MORE JOBS", "ZYADA JOBS", -1),
    (2, "CPI", "INFLATION", "MEHNGAI", "HIGHER", "ZYADA", -1),
    (3, "FED", "RATE DECISION", "RATE DECISION", "HIKE TALK", "HIKE KI BAAT", -1),
    (4, "PCE", "FED'S INFLATION", "FED KI MEHNGAI", "HIGHER", "ZYADA", -1),
    (5, "PPI", "FACTORY PRICES", "FACTORY PRICES", "HIGHER", "ZYADA", -1),
    (6, "GDP", "ECONOMY", "ECONOMY", "WEAK", "KAMZOR", 1),
    (7, "CLAIMS", "JOBLESS CLAIMS", "JOBLESS CLAIMS", "HIGHER", "ZYADA", 1),
    (8, "RETAIL", "RETAIL SALES", "RETAIL SALES", "STRONG", "STRONG", -1),
]
BEAT_ITEMS = {1: [1, 2], 2: [3], 3: [4, 5], 4: [6, 7], 5: [8]}
NUM_EN = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight"}
NUM_HI = {1: "ek", 2: "do", 3: "teen", 4: "chaar", 5: "paanch", 6: "chhe", 7: "saat", 8: "aath"}
SPACING = 600
ROAD = 1010
SKY = (0.80, 0.88, 0.95)


def tri(c, x, y, s, d, col):
    """a solid up (d=1) or down (d=-1) triangle"""
    c.move_to(x - s, y + d * s * 0.6); c.line_to(x + s, y + d * s * 0.6); c.line_to(x, y - d * s * 0.9); c.close_path()
    c.set_source_rgb(*col); c.fill()


def gold_chip(c, x, y, d, k, L):
    if k <= 0:
        return
    sc = eob(k); col = GREEN if d > 0 else RED
    c.save(); c.translate(x, y); c.scale(sc, sc)
    rr(c, -86, -30, 172, 60, 12); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    text(c, "GOLD", -14, 12, 30, (1, 1, 1), 1, "bold", "c")
    tri(c, 52, 2, 14, d, (1, 1, 1))
    c.restore()


def cam_pos(x):
    """camera item position (float): which milestone is in front of the camera now"""
    b, f, ws, L = x.b, x.f, x.ws, x.L
    if b == 0:
        return 0.0
    prev = max([i for bb, its in BEAT_ITEMS.items() if bb < b for i in its] or [0])
    if b not in BEAT_ITEMS:
        return float(prev)
    p = float(prev)
    for it in BEAT_ITEMS[b]:
        ta = ws(L["num"][it], 0.3)
        p += ease(seg(f, ta - 0.06, ta + 0.06))
    return p


def item_k(x, it):
    """pop progress of a board: earlier beats = 1, this beat = from its number word"""
    b, f, ws, L = x.b, x.f, x.ws, x.L
    for bb, its in BEAT_ITEMS.items():
        if it in its:
            if bb < b:
                return 1.0
            if bb > b:
                return 0.0
            ta = ws(L["num"][it], 0.3)
            return seg(f, ta - 0.02, ta + 0.08)
    return 0.0


def rule_k(x, it):
    b, f, ws, L = x.b, x.f, x.ws, x.L
    for bb, its in BEAT_ITEMS.items():
        if it in its:
            if bb < b:
                return 1.0
            if bb > b:
                return 0.0
            ta = ws(L["num"][it], 0.3)
            # the rule lands on the word "gold" after the number word
            words = L["cap"][bb].split()
            return seg(f, ta + 0.1, ta + 0.2)
    return 0.0


def scene(x, cam, dim=0.0):
    c, T, L = x.c, x.T, x.L
    # sky, sun, clouds (parallax)
    sky = cairo.LinearGradient(0, 560, 0, ROAD)
    sky.add_color_stop_rgb(0, 0.70, 0.84, 0.96); sky.add_color_stop_rgb(1, 0.93, 0.92, 0.86)
    c.rectangle(40, 560, W - 80, ROAD - 560); c.set_source(sky); c.fill()
    c.arc(860, 660, 46, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.86, 0.35, 0.9); c.fill()
    for j in range(5):
        cx = ((j * 330 - cam * SPACING * 0.25 - T * 12) % 1300) - 110
        cy = 620 + (j % 3) * 50
        for dx, r in ((0, 26), (28, 34), (60, 24)):
            c.arc(cx + dx, cy, r, 0, 2 * math.pi)
        c.set_source_rgba(1, 1, 1, 0.9); c.fill()
    # far hills
    c.move_to(40, ROAD - 40)
    for j in range(0, 1100, 40):
        c.line_to(40 + j, ROAD - 40 - 22 * math.sin((j + cam * SPACING * 0.4) * 0.01))
    c.line_to(W - 40, ROAD); c.line_to(40, ROAD); c.close_path(); c.set_source_rgb(0.72, 0.80, 0.70); c.fill()
    # road
    c.rectangle(40, ROAD, W - 80, 70); c.set_source_rgb(0.86, 0.80, 0.66); c.fill()
    c.set_dash([40, 30], -(cam * SPACING) % 70)
    c.move_to(40, ROAD + 36); c.line_to(W - 40, ROAD + 36); c.set_source_rgb(1, 1, 1); c.set_line_width(5); c.stroke(); c.set_dash([])
    c.rectangle(40, ROAD + 70, W - 80, 4); c.set_source_rgb(*RED); c.fill()
    # boards
    for it in ITEMS:
        n = it[0]
        sx = 650 + (n - cam) * SPACING
        if sx < -300 or sx > W + 300:
            continue
        board(x, it, sx, item_k(x, n), rule_k(x, n))
    if dim > 0:
        c.rectangle(0, 540, W, 640); c.set_source_rgba(*PAPER, 0.85 * dim); c.fill()


def board(x, it, sx, k, kr):
    c, L = x.c, x.L
    n, name, sub_en, sub_hi, cond_en, cond_hi, d = it
    sub = sub_en if x.lang == "en" else sub_hi
    cond = cond_en if x.lang == "en" else cond_hi
    # milestone stone with the number (always there)
    stx = sx - 230
    c.move_to(stx - 34, ROAD + 4); c.line_to(stx - 34, ROAD - 60); c.arc(stx, ROAD - 60, 34, math.pi, 2 * math.pi)
    c.line_to(stx + 34, ROAD + 4); c.close_path(); c.set_source_rgb(0.96, 0.95, 0.92); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    c.rectangle(stx - 34, ROAD - 78, 68, 14); c.set_source_rgb(*RED); c.fill()
    mono(c, str(n), stx, ROAD - 16, 38, INK, 1, "c")
    if k <= 0:
        return
    # post + card
    c.rectangle(sx - 5, 880, 10, ROAD - 880); c.set_source_rgb(0.40, 0.30, 0.20); c.fill()
    sc = eob(k)
    c.save(); c.translate(sx, 780); c.scale(sc, sc)
    rr(c, -186, -116, 380, 236, 16); c.set_source_rgb(*INK); c.fill()
    rr(c, -190, -120, 380, 236, 16); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    rr(c, -190, -120, 380, 78, 16); c.set_source_rgb(*NAVY); c.fill(); c.rectangle(-190, -62, 380, 20); c.fill()
    text(c, name, -170, -64, 46, (1, 1, 1), 1, "bold", "l")
    mono(c, sub, 170, -70, 18, HL, 1, "r")
    if n == 3:   # the Fed has two outcomes
        for j, (cnd, dd) in enumerate(((cond, -1), (L["lab"]["cut"], 1))):
            yy = -2 + j * 62
            text(c, cnd, -170, yy + 12, 30, INK, min(1, kr * 1.5), "bold", "l", maxw=200)
            if kr > 0:
                gold_chip(c, 92, yy, dd, seg(kr, j * 0.3, j * 0.3 + 0.7), L)
    else:
        text(c, cond, -170, 40, 34, INK, min(1, kr * 1.5), "bold", "l", maxw=200)
        gold_chip(c, 92, 28, d, kr, L)
    c.restore()


def walker(x):
    c, T = x.c, x.T
    moving = 0 < x.b < 6
    bob = abs(math.sin(T * 7)) * 6 if moving else 0
    ST.aman(c, 250, ROAD + 20 - bob, 0.5, pose=x.aman[0], expr=x.aman[1], t=T)
    top = ROAD + 20 - bob - 330 * 0.5
    rr(c, 250 - 29, top + 15, 58, 43, 5); c.set_source_rgba(0.96, 0.95, 0.92, 1); c.fill()
    text(c, "AMAN", 250, top + 44, 20, (0.78, 0.55, 0.08), 1, "bold", "c")


def b0(x):
    """Gold can drop $100 in one minute. Not because of the chart, because of these 8 US news."""
    c, f, ws, L, T = x.c, x.f, x.ws, x.L, x.T
    x.hide_aman = True
    scene(x, 0.0)
    # hook card: a 1 minute gold chart that plunges
    k = ease(seg(f, 0.0, 0.08))
    card(c, 470, 610, 420, 300, k)
    if k > 0:
        mono(c, L["lab"]["min1"], 490, 650, 20, INK, k)
        pts = []
        drop = ease(seg(f, 0.05, 0.3))
        for j in range(40):
            xx = 495 + j * 9.5
            yy = 700 + 4 * math.sin(j * 1.3)
            if j > 22:
                yy += (j - 22) / 17 * 170 * drop
            pts.append((xx, yy))
        stroke_line(c, pts, 1.0, INK, 4)
        chip(c, "-$100", 800, 860, seg(f, 0.25, 0.32), bg=RED, fg=(1, 1, 1), size=30)
    kc = seg(f, ws("chart", 0.5), ws("chart", 0.5) + 0.06)
    if kc > 0:
        c.move_to(500, 640); c.line_to(860, 900); c.move_to(860, 640); c.line_to(500, 900)
        c.set_source_rgba(*RED, kc * 0.85); c.set_line_width(8); c.stroke()
    chip(c, L["lab"]["news8"], 680, 960, seg(f, ws("8", 0.8), ws("8", 0.8) + 0.06), bg=HL, size=28)
    x.aman = ["idle", "shocked"] if f > 0.3 else ["idle", "happy"]
    walker(x)


def mk_item_beat():
    def fn(x):
        x.hide_aman = True
        cam = cam_pos(x)
        scene(x, cam)
        x.aman = ["idle", "happy"]
        walker(x)
    return fn


def b5(x):
    """Eight, retail sales: strong, gold down. Check the calendar before every trade."""
    c, f, ws, L = x.c, x.f, x.ws, x.L
    x.hide_aman = True
    scene(x, cam_pos(x))
    x.aman = ["idle", "happy"]
    walker(x)
    kc = seg(f, ws("check", 0.6), ws("check", 0.6) + 0.06)
    chip(c, L["lab"]["calendar"], 540, 1140, kc, bg=HL, size=30)


def b6(x):
    """Save this cheat sheet, and share it with a trader friend."""
    c, f, ws, L = x.c, x.f, x.ws, x.L
    x.hide_aman = True
    scene(x, 8.0, dim=ease(seg(f, 0.0, 0.1)))
    k = ease(seg(f, 0.02, 0.12))
    card(c, 110, 560, 860, 600, k, fill=(1.0, 0.99, 0.95))
    if k > 0:
        rr(c, 110, 560, 860, 70, 14); c.set_source_rgba(*INK, k); c.fill()
        text(c, L["lab"]["sheet"], 140, 608, 34, HL, k, "bold", "l")
        for j, it in enumerate(ITEMS):
            n, name, sub_en, sub_hi, cond_en, cond_hi, d = it
            y = 680 + j * 58
            kk = seg(f, 0.06 + j * 0.03, 0.12 + j * 0.03)
            c.arc(155, y - 10, 18, 0, 2 * math.pi); c.set_source_rgba(*GREEN, kk); c.fill()
            c.move_to(146, y - 10); c.line_to(153, y - 3); c.line_to(166, y - 18); c.set_source_rgba(1, 1, 1, kk); c.set_line_width(4); c.stroke()
            text(c, name, 190, y, 28, INK, kk, "bold", "l")
            cond = (cond_en if x.lang == "en" else cond_hi) if n != 3 else (L["lab"]["fedrow"])
            text(c, cond, 400, y, 26, INK, kk, "reg", "l", maxw=330)
            if n == 3:
                tri(c, 880, y - 10, 12, -1, RED); tri(c, 920, y - 10, 12, 1, GREEN)
            else:
                tri(c, 900, y - 10, 13, d, GREEN if d > 0 else RED)
    ks = seg(f, ws("save", 0.1), ws("save", 0.1) + 0.06)
    if ks > 0:
        sc = eob(ks)
        c.save(); c.translate(540, 1240); c.scale(sc, sc)
        rr(c, -240, -48, 480, 96, 48); c.set_source_rgb(*NAVY); c.fill()
        text(c, "SAVE + SHARE", 0, 17, 44, (1, 1, 1), 1, "bold", "c")
        c.restore()
    x.aman = ["wave", "happy"]


LAB_EN = {"min1": "GOLD · 1 MINUTE", "news8": "8 US NEWS EVENTS", "cut": "RATE CUT", "calendar": "CHECK THE CALENDAR FIRST",
          "sheet": "GOLD CHEAT SHEET · US NEWS", "fedrow": "hike talk / rate cut"}
LAB_HI = {"min1": "GOLD · 1 MINUTE", "news8": "8 US NEWS", "cut": "RATE CUT", "calendar": "PEHLE CALENDAR CHECK",
          "sheet": "GOLD CHEAT SHEET · US NEWS", "fedrow": "hike ki baat / rate cut"}

EN_CAP = ["Gold can drop $100 in one minute. Not because of the chart, because of these 8 US news.",
          "One, NFP jobs: more jobs, gold down. Two, CPI inflation: higher, gold down.",
          "Three, the Fed: rate hike talk, gold down. A rate cut, gold up.",
          "Four, PCE inflation: higher, gold down. Five, PPI prices: higher, gold down.",
          "Six, GDP: weak economy, gold up. Seven, jobless claims: higher, gold up.",
          "Eight, retail sales: strong, gold down. Check the calendar before every trade.",
          "Save this cheat sheet, and share it with a trader friend."]
EN_VO = ["Gold can drop a hundred dollars in one minute. Not because of the chart, because of these eight U S news.",
         "One, N F P jobs: more jobs, gold down. Two, C P I inflation: higher, gold down.",
         "Three, the Fed: rate hike talk, gold down. A rate cut, gold up.",
         "Four, P C E inflation: higher, gold down. Five, P P I prices: higher, gold down.",
         "Six, G D P: weak economy, gold up. Seven, jobless claims: higher, gold up.",
         EN_CAP[5], EN_CAP[6]]
HI_CAP = ["Gold ek minute mein $100 gir sakta hai. Chart ki wajah se nahi, in 8 US news ki wajah se.",
          "Ek, NFP jobs: zyada jobs, gold neeche. Do, CPI mehngai: zyada, gold neeche.",
          "Teen, Fed: rate hike ki baat, gold neeche. Rate cut, gold upar.",
          "Chaar, PCE mehngai: zyada, gold neeche. Paanch, PPI: zyada, gold neeche.",
          "Chhe, GDP: kamzor economy, gold upar. Saat, jobless claims: zyada, gold upar.",
          "Aath, retail sales: strong, gold neeche. Har trade se pehle calendar check karo.",
          "Ye cheat sheet save karo, aur trader dost ko share karo."]
HI_VO = ["गोल्ड एक मिनट में सौ डॉलर गिर सकता है। चार्ट की वजह से नहीं, इन आठ यू एस न्यूज़ की वजह से।",
         "एक, एन एफ पी जॉब्स: ज़्यादा जॉब्स, गोल्ड नीचे। दो, सी पी आई महंगाई: ज़्यादा, गोल्ड नीचे।",
         "तीन, फ़ेड: रेट हाइक की बात, गोल्ड नीचे। रेट कट, गोल्ड ऊपर।",
         "चार, पी सी ई महंगाई: ज़्यादा, गोल्ड नीचे। पाँच, पी पी आई: ज़्यादा, गोल्ड नीचे।",
         "छह, जी डी पी: कमज़ोर इकॉनमी, गोल्ड ऊपर। सात, जॉबलेस क्लेम्स: ज़्यादा, गोल्ड ऊपर।",
         "आठ, रिटेल सेल्स: स्ट्रॉन्ग, गोल्ड नीचे। हर ट्रेड से पहले कैलेंडर चेक करो।",
         "ये चीट शीट सेव करो, और ट्रेडर दोस्त को शेयर करो।"]

SEC_EN = ["CHART NAHI · NEWS", "NEWS 1 + 2 · JOBS AND INFLATION", "NEWS 3 · THE FED", "NEWS 4 + 5 · INFLATION",
          "NEWS 6 + 7 · ECONOMY", "NEWS 8 · SPENDING", "CHEAT SHEET"]
SEC_EN[0] = "NOT THE CHART · THE NEWS"
SEC_HI = ["CHART NAHI · NEWS", "NEWS 1 + 2 · JOBS AUR MEHNGAI", "NEWS 3 · FED", "NEWS 4 + 5 · MEHNGAI",
          "NEWS 6 + 7 · ECONOMY", "NEWS 8 · KHARCHA", "CHEAT SHEET"]

EP = {
    "voice": "gold_news8",
    "beats": [b0, mk_item_beat(), mk_item_beat(), mk_item_beat(), mk_item_beat(), b5, b6],
    "en": {"cap": EN_CAP, "vo": EN_VO, "lab": LAB_EN, "sec": SEC_EN, "num": NUM_EN,
           "keys": {0: ["$100", "news."], 1: ["down."], 2: ["down.", "up."], 3: ["down."], 4: ["up."], 5: ["calendar"],
                    6: ["share"]}},
    "hi": {"cap": HI_CAP, "vo": HI_VO, "lab": LAB_HI, "sec": SEC_HI, "num": NUM_HI,
           "keys": {0: ["$100", "news"], 1: ["neeche."], 2: ["neeche.", "upar."], 3: ["neeche."], 4: ["upar."],
                    5: ["calendar"], 6: ["share"]},
           "w": {"chart": "chart", "8": "8", "check": "calendar", "save": "save"}},
}
