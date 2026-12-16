"""THE EXIT DOOR: an original short squeeze reel for the XAU pages (owner, 16 Dec 2026: "make a reel about squeeze,
whatever is best for reach, put extra effort"). Our own metaphor, not the @wot.daily squeeze: a room of traders
who sold gold they don't own, ONE narrow exit door whose button says BUY, and a gold price gauge on the wall.
Every trader who has to get out must press BUY, which pushes the gauge up and forces the next one out.
Opens on the climax (payoff on frame 1), then rewinds. ~40 s. python3 exitdoor.py <en|hi> out.mp4 [still out.png t..]
"""
import math, os, subprocess, sys, tempfile, zlib
import numpy as np
import cairocffi as cairo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import newsreel
from street import ease, eob, seg, rr, shape, font, text, tag, word_times, INK, GOLD, GREEN, RED, BLUE

W, H, FPS = 1080, 1920, 30
FLOOR = 1330
DOOR_X0, DOOR_X1 = 70, 230
BTN = (265, 1150)
GX, GTOP, GBOT = 860, 660, 1300          # gauge tube centre x, top, bottom
SKIN = [(0.84, 0.62, 0.47), (0.62, 0.42, 0.30), (0.93, 0.76, 0.62), (0.72, 0.52, 0.38), (0.88, 0.68, 0.52),
        (0.55, 0.37, 0.27)]
JACK = [(0.30, 0.45, 0.80), (0.82, 0.40, 0.35), (0.40, 0.65, 0.50), (0.55, 0.40, 0.75), (0.90, 0.62, 0.25),
        (0.35, 0.35, 0.42)]
HAIR = [(0.15, 0.12, 0.12), (0.35, 0.22, 0.12), (0.12, 0.10, 0.10), (0.55, 0.40, 0.20), (0.20, 0.16, 0.14),
        (0.10, 0.08, 0.08)]
HOME = [330, 410, 490, 570, 650, 730]

TXT = {
    "en": {"handle": "@xauexplained", "hook": ["GOLD +$80 IN MINUTES", "THE BUYERS DIDN'T WANT GOLD"],
           "save": "SAVE + SHARE", "savesub": "this trap catches beginners every week",
           "room": "SOLD GOLD THEY DON'T OWN", "bet": "BET: GOLD FALLS", "exit": "EXIT", "btn": "BUY",
           "limit": "LIMIT", "stamp": "SHORT SQUEEZE", "empty": "NOBODY LEFT TO BUY", "gauge": "GOLD",
           "end1": "GOLD RIPS WITH NO NEWS?", "end2": "ASK WHO IS FORCED TO BUY", "follow": "FOLLOW",
           "note": "Illustration, not market data. Education only.",
           "cap": ["Gold jumped eighty dollars in minutes, and the people buying didn't even want gold.",
                   "Save this, or send it to a friend. This trap catches beginners every week.",
                   "Rewind. These traders sold gold they don't own. They're betting it falls, so one day they must buy it back.",
                   "Gold ticks up. The first trader's loss hits his limit. The only way out is this door, and the door says buy.",
                   "His buy pushes gold higher. Now the next trader hits his limit, and he has to buy too.",
                   "Every exit is a buy, and every buy forces the next exit. Everyone runs for the same door. That's a short squeeze.",
                   "But when the room is empty, nobody is left buying, and price often falls right back.",
                   "So when gold rips with no news, ask who is being forced to buy. Follow for more gold secrets."]},
    "hi": {"handle": "@xauexplainedhindi", "hook": ["GOLD +$80 KUCH MINUTE MEIN", "KHAREEDNE WALE GOLD NAHI CHAHTE THE"],
           "save": "SAVE + SHARE", "savesub": "ye trap har hafte beginners ko pakadta hai",
           "room": "BINA GOLD KE GOLD BECHA", "bet": "SHART: GOLD GIREGA", "exit": "EXIT", "btn": "BUY",
           "limit": "LIMIT", "stamp": "SHORT SQUEEZE", "empty": "KHAREEDNE KO KOI NAHI BACHA", "gauge": "GOLD",
           "end1": "BINA NEWS GOLD UDA?", "end2": "POOCHO KAUN MAJBOORI MEIN KHAREED RAHA HAI", "follow": "FOLLOW",
           "note": "Illustration, market data nahi. Sirf education.",
           "cap": ["Gold kuch hi minute mein assi dollar upar gaya, aur jo log khareed rahe the, unhe gold chahiye hi nahi tha.",
                   "Ise save karo, ya kisi dost ko bhejo. Ye trap har hafte beginners ko pakadta hai.",
                   "Rewind. In traders ne wo gold becha jo unke paas hai hi nahi. Shart hai ki gold girega, isliye ek din inhe wapas khareedna hi padega.",
                   "Gold thoda upar gaya. Pehle trader ka loss uski limit tak pahunch gaya. Bahar nikalne ka ek hi darwaza hai, aur us darwaze par likha hai buy.",
                   "Uske buy se gold aur upar gaya. Ab agle trader ki limit hit hui, aur use bhi khareedna pada.",
                   "Har exit ek buy hai, aur har buy agla exit karwata hai. Sab ek hi darwaze ki taraf bhaagte hain. Yahi hai short squeeze.",
                   "Lekin jab kamra khaali ho jaata hai, to khareedne wala koi nahi bachta, aur price aksar wapas gir jaata hai.",
                   "To jab bina news ke gold ude, poocho kaun majboori mein khareed raha hai. Aur gold ke aise secrets ke liye follow karo."],
           "vo": ["गोल्ड कुछ ही मिनट में अस्सी डॉलर ऊपर गया, और जो लोग ख़रीद रहे थे, उन्हें गोल्ड चाहिए ही नहीं था।",
                  "इसे सेव करो, या किसी दोस्त को भेजो। ये ट्रैप हर हफ़्ते बिगिनर्स को पकड़ता है।",
                  "रिवाइंड। इन ट्रेडर्स ने वो गोल्ड बेचा जो उनके पास है ही नहीं। शर्त है कि गोल्ड गिरेगा, इसलिए एक दिन इन्हें वापस ख़रीदना ही पड़ेगा।",
                  "गोल्ड थोड़ा ऊपर गया। पहले ट्रेडर का लॉस उसकी लिमिट तक पहुँच गया। बाहर निकलने का एक ही दरवाज़ा है, और उस दरवाज़े पर लिखा है बाय।",
                  "उसके बाय से गोल्ड और ऊपर गया। अब अगले ट्रेडर की लिमिट हिट हुई, और उसे भी ख़रीदना पड़ा।",
                  "हर एग्ज़िट एक बाय है, और हर बाय अगला एग्ज़िट करवाता है। सब एक ही दरवाज़े की तरफ़ भागते हैं। यही है शॉर्ट स्क्वीज़।",
                  "लेकिन जब कमरा ख़ाली हो जाता है, तो ख़रीदने वाला कोई नहीं बचता, और प्राइस अक्सर वापस गिर जाता है।",
                  "तो जब बिना न्यूज़ के गोल्ड उड़े, पूछो कौन मजबूरी में ख़रीद रहा है। और गोल्ड के ऐसे सीक्रेट्स के लिए फ़ॉलो करो।"]},
}


# ------------------------------------------------------------------ our own cartoon trader
def trader(c, x, y, s, i, mood="calm", run=0.0, reach=0.0, alpha=1.0, ticket=True, shake=0.0):
    if alpha <= 0.01:
        return
    sk, jk, hr = SKIN[i % 6], JACK[i % 6], HAIR[i % 6]
    c.save(); c.translate(x + shake, y); c.scale(s, s)
    sw = math.sin(run * 12) * 22 if run else 0
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    # shadow
    c.save(); c.scale(1, 0.2); c.arc(0, 0, 70, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0, 0, 0, 0.18 * alpha); c.fill()
    for side, off in ((-1, sw), (1, -sw)):           # legs
        c.move_to(side * 18, -150); c.line_to(side * 22 + off, -10)
        c.set_source_rgba(*INK, alpha); c.set_line_width(30); c.stroke()
        c.move_to(side * 18, -150); c.line_to(side * 22 + off, -10)
        c.set_source_rgba(0.22, 0.25, 0.36, alpha); c.set_line_width(22); c.stroke()
        c.save(); c.translate(side * 22 + off + side * 8, -6); c.scale(1, 0.55); c.arc(0, 0, 20, 0, 2 * math.pi); c.restore()
        shape(c, (0.15, 0.15, 0.18), 4, alpha)
    rr(c, -52, -290, 104, 150, 34); shape(c, jk, 5, alpha)      # body
    # arms: the right arm reaches forward/up when pressing, both swing when running
    for side in (-1, 1):
        sx_, sy_ = side * 48, -270
        if reach and side == -1:
            ex, ey = -150, -300
        elif run:
            ex, ey = side * 62 - sw * 0.8, -180
        else:
            ex, ey = side * 64, -170
        c.move_to(sx_, sy_); c.line_to(ex, ey); c.set_source_rgba(*INK, alpha); c.set_line_width(28); c.stroke()
        c.move_to(sx_, sy_); c.line_to(ex, ey); c.set_source_rgba(*jk, alpha); c.set_line_width(20); c.stroke()
        c.arc(ex, ey, 14, 0, 2 * math.pi); shape(c, sk, 4, alpha)
        if ticket and side == 1 and not run and not reach:
            c.save(); c.translate(ex + 4, ey - 34); c.rotate(0.15)
            rr(c, -26, -22, 52, 40, 5); shape(c, RED, 3, alpha)
            text(c, "SELL", 0, 6, 15, (1, 1, 1), alpha); c.restore()
    # head
    c.arc(0, -350, 62, 0, 2 * math.pi); shape(c, sk, 5, alpha)
    c.arc(0, -362, 62, math.pi * 1.05, math.pi * 1.95); c.close_path(); shape(c, hr, 4, alpha)
    eye = 1.25 if mood in ("panic", "shock") else 1.0
    for sx2 in (-1, 1):
        c.arc(sx2 * 22, -345, 11 * eye, 0, 2 * math.pi); shape(c, (1, 1, 1), 3, alpha)
        c.arc(sx2 * 22 + (-3 if run else 0), -343, 5.5 * eye, 0, 2 * math.pi); c.set_source_rgba(*INK, alpha); c.fill()
        by = -372 if mood in ("calm", "smug") else -378
        tilt = 0 if mood in ("calm", "smug") else 7
        c.move_to(sx2 * 10, by + (tilt if mood != "calm" else 0)); c.line_to(sx2 * 34, by - (tilt if mood != "calm" else 0))
        c.set_source_rgba(*INK, alpha); c.set_line_width(5); c.stroke()
    c.set_source_rgba(*INK, alpha); c.set_line_width(5)
    if mood == "smug":
        c.arc(0, -330, 16, 0.2 * math.pi, 0.8 * math.pi); c.stroke()
    elif mood in ("panic", "shock"):
        c.save(); c.translate(0, -315); c.scale(1, 1.2); c.arc(0, 0, 11, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.4, 0.1, 0.12, alpha); c.fill()
        # sweat drop
        c.move_to(58, -400); c.curve_to(50, -380, 54, -368, 62, -368); c.curve_to(70, -368, 74, -380, 58, -400)
        c.set_source_rgba(0.55, 0.82, 1, alpha); c.fill()
    else:
        c.move_to(-14, -318); c.curve_to(-6, -326, 6, -326, 14, -318); c.stroke()
    c.restore()


# ------------------------------------------------------------------ room, door, button, gauge
def room(c, T, alarm=0.0, dim=0.0):
    c.set_source_rgb(0.97, 0.94, 0.88); c.paint()
    for gx in range(0, W, 60):
        c.move_to(gx, 600); c.line_to(gx, FLOOR)
    c.set_source_rgba(0.3, 0.3, 0.4, 0.05); c.set_line_width(2); c.stroke()
    c.rectangle(0, 1180, W, FLOOR - 1180); c.set_source_rgba(0.86, 0.80, 0.70, 1); c.fill()      # wainscot
    c.move_to(0, 1180); c.line_to(W, 1180); c.set_source_rgba(*INK, 0.5); c.set_line_width(4); c.stroke()
    c.rectangle(0, FLOOR, W, H - FLOOR); c.set_source_rgba(0.70, 0.56, 0.42, 1); c.fill()          # floor
    for fx in range(0, W, 140):
        c.move_to(fx, FLOOR); c.line_to(fx - 40, FLOOR + 90)
    c.set_source_rgba(0, 0, 0, 0.12); c.set_line_width(3); c.stroke()
    c.move_to(0, FLOOR); c.line_to(W, FLOOR); c.set_source_rgba(*INK, 1); c.set_line_width(5); c.stroke()
    # alarm light on the ceiling, sweeping red when it goes off
    c.rectangle(500, 600, 80, 26); shape(c, (0.35, 0.35, 0.4), 4)
    on = alarm * (0.5 + 0.5 * math.sin(T * 14))
    c.arc(540, 640, 26, 0, math.pi); shape(c, (0.6 + 0.4 * on, 0.15, 0.15), 4)
    if alarm > 0.01:
        c.set_source_rgba(1, 0.15, 0.15, 0.10 * on); c.paint()
    if dim:
        c.set_source_rgba(0.97, 0.94, 0.88, dim); c.paint()


def door(c, T, swing=0.0, glow=0.0):
    c.rectangle(DOOR_X0 - 14, 950, DOOR_X1 - DOOR_X0 + 28, FLOOR - 950); shape(c, (0.45, 0.32, 0.22), 5)
    c.rectangle(DOOR_X0, 964, DOOR_X1 - DOOR_X0, FLOOR - 964); c.set_source_rgb(0.12, 0.10, 0.10); c.fill()
    w = (DOOR_X1 - DOOR_X0) * (1 - 0.75 * swing)
    c.rectangle(DOOR_X0, 964, w, FLOOR - 964); shape(c, (0.62, 0.45, 0.30), 4)
    c.arc(DOOR_X0 + w - 18, 1160, 8, 0, 2 * math.pi); shape(c, GOLD, 3)
    rr(c, DOOR_X0 - 4, 900, DOOR_X1 - DOOR_X0 + 8, 46, 8); shape(c, (0.10, 0.62, 0.32), 4)
    text(c, LAB["exit"], (DOOR_X0 + DOOR_X1) / 2, 934, 30, (1, 1, 1))
    # the BUY button: the only way out
    bx, by = BTN
    if glow:
        c.arc(bx, by, 60 + 10 * glow, 0, 2 * math.pi); c.set_source_rgba(0.2, 0.85, 0.45, 0.35 * glow); c.fill()
    c.arc(bx, by, 44, 0, 2 * math.pi); shape(c, (0.92, 0.92, 0.94), 4)
    c.arc(bx, by + 2 * glow, 34, 0, 2 * math.pi); shape(c, GREEN, 4)
    text(c, LAB["btn"], bx, by + 9 + 2 * glow, 24, (1, 1, 1))


def gauge(c, T, lvl, shake=0.0, plus=None):
    x = GX + shake * math.sin(T * 60)
    rr(c, x - 52, GTOP - 20, 104, GBOT - GTOP + 70, 50); shape(c, (1, 1, 1), 5)
    inner_top, inner_bot = GTOP, GBOT
    h = (inner_bot - inner_top) * max(0.03, min(1, lvl))
    g = cairo.LinearGradient(0, inner_bot - h, 0, inner_bot)
    g.add_color_stop_rgb(0, 1.0, 0.82, 0.30); g.add_color_stop_rgb(1, 0.85, 0.58, 0.10)
    rr(c, x - 34, inner_bot - h, 68, h + 30, 30); c.set_source(g); c.fill()
    for k in range(9):
        yy = inner_bot - (inner_bot - inner_top) * k / 8
        c.move_to(x - 52, yy); c.line_to(x - 30, yy); c.set_source_rgba(*INK, 0.5); c.set_line_width(3); c.stroke()
    text(c, LAB["gauge"], x, GBOT + 30, 26)
    if plus:
        tag(c, plus, x - 130, inner_bot - h, 1.0, col=GREEN, fg=(1, 1, 1), size=32)


def stamp(c, s, k, T):
    if k <= 0.01:
        return
    c.save(); c.translate(560, 800); c.rotate(-0.08); c.scale(1.6 - 0.6 * min(1, k), 1.6 - 0.6 * min(1, k))
    font(c, 78, anton=True); w = c.text_extents(s)[4]
    rr(c, -w / 2 - 30, -70, w + 60, 110, 14)
    c.set_source_rgba(0.95, 0.20, 0.25, 0.92 * min(1, k)); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, min(1, k)); c.set_line_width(6); c.stroke()
    text(c, s, 0, 12, 78, (1, 1, 1), min(1, k), anton=True)
    c.restore()


def board(c, s, x, y, k, col=(1, 1, 1), fg=INK, size=34):
    if k <= 0.01:
        return
    font(c, size); w = c.text_extents(s)[4] + 50
    c.save(); c.translate(x, y); c.scale(k, k)
    rr(c, -w / 2, -36, w, 72, 14); shape(c, col, 4); text(c, s, 0, 12, size, fg)
    c.restore()


# ------------------------------------------------------------------ choreography
def level_for(b, f, out_count):
    if b in (0, 1):
        return 0.88 + 0.04 * math.sin(f * 20)
    if b == 2:
        return 0.14
    if b == 5:
        return 0.45 + 0.5 * ease(seg(f, 0.1, 0.8))
    if b == 6:
        return 0.95 - 0.45 * ease(seg(f, 0.2, 0.9))
    if b == 7:
        return 0.5
    return 0.14 + 0.16 * out_count


def draw_scene(c, b, f, tl, D, T):
    alarm = 1.0 if b in (0, 1) or (b == 5 and f > 0.35) else 0.0
    room(c, T, alarm=alarm * (1 - (b == 1) * 0.5))
    swing = 0.0
    glow = 0.0
    out_count = 0
    plus = None
    # the people
    ppl = []   # (x, mood, run, reach, alpha, ticket, shake)
    if b in (0, 1):
        for i in range(6):   # crushed at the door, jostling
            ppl.append((150 + i * 62 + 8 * math.sin(T * 9 + i * 2), "panic", T * 0.6 + i, 0.0, 1.0, False, 0))
        swing = 0.6 + 0.3 * math.sin(T * 8); glow = 1.0
    elif b == 2:
        for i in range(6):
            ppl.append((HOME[i], "smug", 0, 0, 1.0, True, 0))
    elif b in (3, 4):
        k = 0 if b == 3 else 1
        out_count = k
        for i in range(6):
            if i < k:
                continue
            if i == k:
                go = seg(f, 0.45, 0.75)
                x = HOME[i] + (BTN[0] + 60 - HOME[i]) * ease(go)
                press = seg(f, 0.75, 0.85)
                gone = seg(f, 0.88, 1.0)
                mood = "panic" if f > 0.25 else "calm"
                ppl.append((x, mood, T * 1.5 if 0.01 < go < 0.99 else 0, 1.0 if 0.75 < f < 0.9 else 0.0,
                            1 - gone, f < 0.45, 2 * math.sin(T * 30) * (0.25 < f < 0.45)))
                if press > 0:
                    glow = 1 - abs(press - 0.5) * 2; swing = gone
                    if f > 0.78:
                        out_count = k + 1; plus = "+$" + str(10 * (k + 1))
            else:
                ppl.append((HOME[i], "calm" if b == 3 else ("shock" if i == k + 1 else "calm"), 0, 0, 1.0, True, 0))
        if b == 4 and f > 0.8:
            plus = "+$20"
    elif b == 5:
        for i in range(2, 6):
            go = ease(seg(f, 0.05 + 0.05 * i, 0.5 + 0.05 * i))
            x = HOME[i] + (150 + (i - 2) * 60 - HOME[i]) * go
            ppl.append((x + 8 * math.sin(T * 9 + i) * go, "panic", T * 1.6, 0.0, 1 - seg(f, 0.8 + 0.03 * i, 0.9 + 0.03 * i), False, 0))
        swing = 0.7 + 0.25 * math.sin(T * 9); glow = 1.0 if f > 0.2 else 0.0
        plus = "+$80" if f > 0.7 else ("+$50" if f > 0.45 else None)
    lvl = level_for(b, f, out_count)
    door(c, T, swing=swing, glow=glow)
    gauge(c, T, lvl, shake=(1.0 if alarm else 0.0) * 3, plus=plus if b not in (0, 1) else "+$80")
    for (x, mood, run, reach, al, tk, sh), i in zip(ppl, range(len(ppl))):
        idx = i if b not in (3, 4, 5) else [j for j in range(6)][len([1 for _ in range(0)])]  # colour index set below
    # draw back to front so the crowd at the door overlaps nicely
    for n, (x, mood, run, reach, al, tk, sh) in enumerate(ppl):
        colour = n if b in (0, 1, 2) else (n + (b - 3 + 0 if b in (3, 4) else 2) if b != 5 else n + 2)
        if b == 4:
            colour = n + 1
        trader(c, x, FLOOR - 4, 0.56, colour, mood=mood, run=run, reach=reach, alpha=al, ticket=tk, shake=sh)
    # signs and stamps on the spoken words are set in render()
    return lvl


def render(lang, out, still=None):
    global LAB
    LAB = TXT[lang]
    fs, ds = [], []
    i = 0
    while True:
        p = os.path.join(HERE, "media", "gold_voice", f"exitdoor_{lang}_{i}.mp3")
        if not os.path.exists(p):
            break
        o = subprocess.run([newsreel.ffmpeg(), "-i", p], capture_output=True, text=True).stderr
        hms = o.split("Duration: ")[1].split(",")[0].split(":")
        fs.append(p); ds.append(float(hms[0]) * 3600 + float(hms[1]) * 60 + float(hms[2])); i += 1
    gap = 0.18
    starts, tt = [], 0.05
    for d in ds:
        starts.append(tt); tt += d + gap
    total = tt + 0.5
    words = [word_times(l, d) for l, d in zip(LAB["cap"], ds)]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)

    def wfrac(b, word, D, default):
        for t0, w in words[b]:
            if w.lower().strip(".,?!").startswith(word.lower()):
                return t0 / D
        return default

    def draw_at(T):
        b = max(0, sum(1 for s in starts if s <= T) - 1)
        tl = T - starts[b]; D = ds[b] + gap; f = max(0.0, min(1.0, tl / D))
        # slow camera push on every beat (motion gate) + a hard shake in the squeeze
        z = 1.0 + 0.05 * f + (0.04 if b in (0, 5) else 0)
        sh = (6 * math.sin(T * 47) if (b == 0 or (b == 5 and f > 0.4)) else 0)
        c.save(); c.translate(540 + sh, 1000); c.scale(z, z); c.translate(-540, -1000)
        draw_scene(c, b, f, tl, D, T)
        if b == 2:
            board(c, LAB["room"], 540, 760, eob(seg(f, wfrac(b, "sold" if lang == "en" else "becha", D, 0.2), wfrac(b, "sold" if lang == "en" else "becha", D, 0.2) + 0.08)), size=36)
            board(c, LAB["bet"], 540, 860, eob(seg(f, wfrac(b, "betting" if lang == "en" else "shart", D, 0.5), wfrac(b, "betting" if lang == "en" else "shart", D, 0.5) + 0.08)), col=(0.95, 0.2, 0.25), fg=(1, 1, 1), size=32)
        if b == 3:
            board(c, LAB["limit"], HOME[0], 880, eob(seg(f, 0.25, 0.33)), col=(0.95, 0.2, 0.25), fg=(1, 1, 1), size=30)
        if b == 4:
            board(c, LAB["limit"], HOME[1], 880, eob(seg(f, 0.3, 0.38)), col=(0.95, 0.2, 0.25), fg=(1, 1, 1), size=30)
        if b == 5:
            stamp(c, LAB["stamp"], eob(seg(f, wfrac(b, "short", D, 0.75), wfrac(b, "short", D, 0.75) + 0.06)) if True else 0, T)
        if b == 6:
            board(c, LAB["empty"], 540, 820, eob(seg(f, 0.15, 0.25)), size=36)
        c.restore()
        if b == 7:
            c.set_source_rgba(0.06, 0.06, 0.09, 0.82 * ease(seg(f, 0.0, 0.12))); c.paint()
            k = eob(seg(f, 0.05, 0.16))
            if k > 0.01:
                c.save(); c.translate(540, 900); c.scale(k, k)
                font(c, 74, anton=True)
                text(c, LAB["end1"], 0, -40, 74, (1, 1, 1), anton=True, maxw=920)
                text(c, LAB["end2"], 0, 60, 60, (1.0, 0.82, 0.3), anton=True, maxw=920)
                c.restore()
            kf = eob(seg(f, 0.55, 0.65))
            if kf > 0.01:
                c.save(); c.translate(540, 1110); c.scale(kf, kf)
                rr(c, -150, -48, 300, 96, 48); shape(c, BLUE, 4); text(c, LAB["follow"], 0, 14, 40, (1, 1, 1))
                c.restore()
        if b == 1:   # ONE box, two words (owner rule)
            k = eob(seg(f, 0.04, 0.16))
            if k > 0.01:
                c.save(); c.translate(540, 900); c.scale(k, k)
                rr(c, -330, -95, 660, 190, 26); shape(c, (1, 1, 1), 5)
                text(c, LAB["save"], 0, -8, 70, INK, anton=True)
                text(c, LAB["savesub"], 0, 54, 28, (0.35, 0.35, 0.4), maxw=600)
                c.restore()
        if b == 2 and tl < 0.35:   # rewind wipe
            a = 1 - tl / 0.35
            for yy in range(0, H, 24):
                c.rectangle(0, yy, W, 10); c.set_source_rgba(0.1, 0.1, 0.15, 0.35 * a); c.fill()
            text(c, "REWIND", 540, 960, 90, (1, 1, 1), a, anton=True)
        # hook headline from frame 1 (payoff on screen)
        if b <= 1:
            ha = 1.0 if b == 0 else 1 - ease(seg(f, 0.85, 1.0))
            for k2, (ln, col) in enumerate(zip(LAB["hook"], ((1, 1, 1), (1.0, 0.85, 0.25)))):
                font(c, 84, anton=True); sz = 84
                while c.text_extents(ln)[4] > 940:
                    sz -= 4; font(c, sz, anton=True)
                w = c.text_extents(ln)[4]
                rr(c, 540 - w / 2 - 22, 214 + k2 * 106, w + 44, 98, 16); c.set_source_rgba(*INK, 0.9 * ha); c.fill()
                text(c, ln, 540, 294 + k2 * 106, sz, col, ha, anton=True)
        # caption chunk with the spoken word highlighted
        cur = 0
        for n, (t0, w) in enumerate(words[b]):
            if tl >= t0:
                cur = n
        if tl < ds[b] + 0.1:
            s0 = (cur // 5) * 5; chunk = words[b][s0:s0 + 5]
            font(c, 46); full = " ".join(w for _, w in chunk); tw = c.text_extents(full)[4]
            y = 520
            rr(c, 540 - tw / 2 - 26, y - 50, tw + 52, 70, 16); c.set_source_rgba(1, 1, 1, 0.94); c.fill()
            x = 540 - tw / 2
            for n, (t0, w) in enumerate(chunk):
                ww = c.text_extents(w + " ")[4]
                c.move_to(x, y); c.set_source_rgba(*((0.85, 0.52, 0.05) if s0 + n == cur else INK), 1)
                c.show_text(w); c.new_path(); x += ww
        text(c, LAB["note"], 540, 1372, 20, (0.4, 0.38, 0.4), 0.8)
        surf.flush()
        return np.ndarray((H, W, 4), np.uint8, buffer=surf.get_data())

    if still is not None:
        return [draw_at(T).copy() for T in still], starts, ds
    tmp = tempfile.mkdtemp(); vid = f"{tmp}/v.mp4"; FF = newsreel.ffmpeg()
    pr = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                           "-pix_fmt", "yuv420p", vid], stdin=subprocess.PIPE)
    for fi in range(int(total * FPS)):
        pr.stdin.write(draw_at(fi / FPS).tobytes())
    pr.stdin.close(); pr.wait()
    import soundfile as sf
    sr = 44100; mix = np.zeros(int(total * sr) + sr)
    for s0, fp in zip(starts, fs):
        w = f"{tmp}/a.wav"
        subprocess.run([FF, "-y", "-loglevel", "error", "-i", fp, "-ar", str(sr), "-ac", "1", w])
        a, _ = sf.read(w, dtype="float32"); i0 = int(s0 * sr); mix[i0:i0 + len(a)] += a[: len(mix) - i0]
    vp = f"{tmp}/voice.wav"; sf.write(vp, mix[: int(total * sr)] / max(1e-6, np.abs(mix).max()) * 0.95, sr)
    mdir = os.path.join(HERE, "media", "music")
    trk = os.path.join(mdir, sorted(x for x in os.listdir(mdir) if x.startswith("m01"))[0])
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", vid, "-i", vp, "-stream_loop", "-1", "-i", trk, "-filter_complex",
                    f"[1:a]aresample=44100,asplit=2[v][sc];[2:a]aresample=44100,volume=0.16,afade=t=out:st={total - 1:.2f}:d=1[m0];"
                    f"[m0][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[m];"
                    f"[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}",
                    "-movflags", "+faststart", out], check=True)
    print("REEL", out, round(total, 1), "s")


LAB = TXT["en"]
if __name__ == "__main__":
    lang = sys.argv[1]
    if sys.argv[2] == "still":
        import cv2
        ims, st, ds = render(lang, None, still=[float(x) for x in sys.argv[4:]])
        cv2.imwrite(sys.argv[3], np.hstack([cv2.resize(i[..., :3], (360, 640)) for i in ims]))
    else:
        render(lang, sys.argv[2])
