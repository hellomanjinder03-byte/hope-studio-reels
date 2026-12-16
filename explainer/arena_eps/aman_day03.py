"""Aman Day 3 in the Bull vs Bear arena: one green day is not a trend (higher highs and higher lows)."""
from arena import *
from street_eps.aman_day03 import EP as OLD
import copy
EN_CAP = list(OLD["en"]["cap"]); HI_CAP = list(OLD["hi"]["cap"]); HI_VO = list(OLD["hi"]["vo"])
EN_CAP[1] = "He never checked the trend. In an uptrend, each high is higher than the last... and each low is higher too. Like stairs going up."
EN_CAP[2] = "A downtrend is the opposite. Each high is lower than the last... and each low is lower too. Stairs going down."
HI_CAP[1] = "Usne trend check nahi kiya. Uptrend mein har high pichhle high se upar hota hai... aur har low bhi pichhle low se upar. Upar jaati seedhiyan."
HI_CAP[2] = "Downtrend ulta hai. Har high pichhle high se neeche... aur har low bhi neeche. Neeche jaati seedhiyan."
HI_VO[1] = "उसने ट्रेंड चेक नहीं किया। अपट्रेंड में हर हाई पिछले हाई से ऊपर होता है... और हर लो भी पिछले लो से ऊपर। ऊपर जाती सीढ़ियाँ।"
HI_VO[2] = "डाउनट्रेंड उल्टा है। हर हाई पिछले हाई से नीचे... और हर लो भी नीचे। नीचे जाती सीढ़ियाँ।"

# ---- the story chart: a downtrend, Aman buys one green candle, the trend wins
_down = legs_to_candles([4070, 4046, 4056, 4030, 4040, 4014], per_leg=2, seed=3)
STORY = _down + [[4014, 4026, 4011, 4024], [4024, 4027, 3996, 3999], [3999, 4003, 3982, 3985]]
CH0 = Chart(STORY, 3972, 4078, slots=15, axis=[3980, 4000, 4020, 4040, 4060])
GREEN_I = 10
# swing points of the downtrend (index, kind)
SW0 = [(3, "LH"), (5, "LL"), (7, "LH"), (9, "LL")]

UPC = legs_to_candles([4004, 4030, 4016, 4046, 4032, 4062], per_leg=[3, 2, 3, 2, 3], seed=5)
CH1 = Chart(UPC, 3990, 4076, slots=14, axis=[4000, 4020, 4040, 4060])
SW1 = [(2, None), (4, "HL"), (7, "HH"), (9, "HL"), (12, "HH")]

DNC = legs_to_candles([4062, 4036, 4050, 4020, 4034, 4004], per_leg=[3, 2, 3, 2, 3], seed=8)
CH2 = Chart(DNC, 3990, 4076, slots=14, axis=[4000, 4020, 4040, 4060])
SW2 = [(2, None), (4, "LH"), (7, "LL"), (9, "LH"), (12, "LL")]

MINI_UP = Chart(legs_to_candles([4000, 4024, 4012, 4036, 4026, 4050], per_leg=2, seed=11), 3990, 4058, slots=11,
                rect=(PX + 50, PY + 120, 420, 300))
MINI_DN = Chart(legs_to_candles([4050, 4026, 4038, 4014, 4024, 4000], per_leg=2, seed=12), 3990, 4058, slots=11,
                rect=(PX + 494, PY + 120, 420, 300))


def swing_tags(c, ch, sw, prog, a=1.0, base_t=None):
    """tags pop as each swing candle completes; returns the zigzag points shown so far"""
    pts = []
    for i, kind in sw:
        is_hi = kind in ("HH", "LH") or (kind is None and ch.cs[i][3] > ch.cs[i][0])
        p = ch.hi_pt(i) if is_hi else ch.lo_pt(i)
        if prog >= i + 1:
            pts.append(p)
            if kind:
                k = clamp((prog - (i + 1)) * 2.5)
                col = UP if kind in ("HH", "HL") else DN
                pill(c, kind, p[0], p[1] - 40 if is_hi else p[1] + 44, k * a, bg=col, fg=INK, size=26)
    return pts


def chart_panel(x):
    panel(x.c, PX, PY, PW, PH)


def b0(x):
    """Day 3. Aman saw one green day... and bought gold. Next morning, it fell."""
    c, f, ws = x.c, x.f, x.ws
    chart_panel(x)
    g0 = 0.03
    fell = ws("fell", 0.8) - 0.03
    prog = GREEN_I + seg(f, g0, g0 + 0.18) + seg(f, fell, fell + 0.12) + seg(f, fell + 0.12, fell + 0.22)
    x.grow = CH0.draw(c, prog)
    gx, gy = CH0.hi_pt(GREEN_I)
    pill(c, x.L["lab"]["green"], gx, gy - 46, eob(seg(f, ws("green", 0.15), ws("green", 0.15) + 0.06)), bg=UP, size=24)
    kb = seg(f, ws("bought", 0.35), ws("bought", 0.35) + 0.06)
    if kb > 0:
        c.arc(gx, CH0.y(STORY[GREEN_I][3]), 12, 0, 2 * math.pi); c.set_source_rgba(*GOLD, kb); c.fill()
        pill(c, x.L["lab"]["buy"], gx, CH0.y(STORY[GREEN_I][2]) + 56, kb, bg=GOLD, size=24)
    kf = seg(f, fell + 0.1, fell + 0.18)
    x.aman = ["phone", "happy"] if f < fell + 0.08 else ["idle", "shocked"]
    if f > fell + 0.2:
        x.bear = ["cheer", "smug"]; x.bull = ["tired", "worried"]
    x.after.append(lambda: bubble(c, "-$180", AMAN_X, FEET - 300, kf, col=DN, fg=WHITE, size=40))


def compare(c, ch, pts, k_list, label, col, up, a=1.0):
    """show swing points one by one; from the 2nd on, a dashed line at the LAST point's level and an arrow to the new
    one, with a pill naming it (HIGHER HIGH / LOWER LOW ...). pts: [(x, y)], k_list: pop progress for each point"""
    for j, ((px_, py_), k) in enumerate(zip(pts, k_list)):
        if k <= 0:
            continue
        c.arc(px_, py_, 20 * eob(min(1, k * 1.5)), 0, 2 * math.pi); c.set_line_width(5); c.set_source_rgba(*col, a); c.stroke()
        if j == 0:
            pill(c, label[0], px_, py_ + (-44 if up else 46), min(1, k * 2), bg=WHITE, fg=INK, size=22)
            continue
        qx, qy = pts[j - 1]
        kd = ease(seg(k, 0.0, 0.5))
        c.set_dash([10, 8]); c.move_to(qx, qy); c.line_to(qx + (px_ + 30 - qx) * kd, qy)
        c.set_line_width(3); c.set_source_rgba(1, 1, 1, 0.75 * a); c.stroke(); c.set_dash([])
        ka = ease(seg(k, 0.35, 0.75))
        if ka > 0:
            ax_ = px_ + 34
            c.move_to(ax_, qy); c.line_to(ax_, qy + (py_ - qy) * ka); c.set_line_width(6); c.set_source_rgba(*col, a); c.stroke()
            d = -1 if py_ < qy else 1
            ty = qy + (py_ - qy) * ka
            c.move_to(ax_ - 13, ty - d * 14); c.line_to(ax_, ty + d * 4); c.line_to(ax_ + 13, ty - d * 14); c.close_path(); c.fill()
        pill(c, label[1], px_, py_ + (-46 if up else 48), seg(k, 0.6, 0.9), bg=col, fg=INK if col == UP else WHITE, size=24)


def seq_k(f, t0, t1, n):
    """pop progress for n points spread from t0 to t1"""
    step = (t1 - t0) / n
    return [seg(f, t0 + j * step, t0 + j * step + step * 0.9) for j in range(n)]


def b1(x):
    """He never checked the trend. In an uptrend, each high is higher than the last... and each low is higher too.
    Like stairs going up."""
    c, f, ws = x.c, x.f, x.ws
    a = ease(seg(f, 0.0, 0.06))
    panel(c, PX, PY, PW, PH, a)
    th, tl_, ts = ws("each", 0.3), ws("each", 0.6, 1), ws("like", ws("upar", 0.85))
    prog = len(UPC) * seg(f, 0.02, th - 0.01)
    dim = 0.5 if f > th else 1.0
    x.grow = CH1.draw(c, prog, a * dim)
    hi_pts = [CH1.hi_pt(i) for i in (2, 7, 12)]
    lo_pts = [CH1.lo_pt(i) for i in (0, 4, 9)]
    kh = seq_k(f, th, tl_ - 0.02, 3); kl = seq_k(f, tl_, ts - 0.02, 3)
    compare(c, CH1, hi_pts, kh, (x.L["lab"]["high"], x.L["lab"]["hh1"]), UP, True)
    compare(c, CH1, lo_pts, kl, (x.L["lab"]["low"], x.L["lab"]["hl1"]), UP, False)
    ks = ease(seg(f, ts, ts + 0.08))
    if ks > 0:   # gold stairs under the lows
        c.move_to(lo_pts[0][0] - 30, lo_pts[0][1] + 18)
        for (x1, y1), (x2, y2) in zip(lo_pts, lo_pts[1:]):
            c.line_to(x2 - 30, y1 + 18); c.line_to(x2 - 30, y2 + 18)
        c.line_to(PX + PW - 40, lo_pts[-1][1] + 18)
        c.set_line_width(10); c.set_source_rgba(*GOLD, 0.25 * ks); c.stroke_preserve()
        c.set_line_width(4); c.set_source_rgba(*GOLD, ks); c.stroke()
    hh = sum(1 for k in kh[1:] if k > 0.6); hl = sum(1 for k in kl[1:] if k > 0.6)
    kt = ease(seg(f, 0.05, 0.12))
    counter_box(c, 110, 236, 410, x.L["lab"]["hh"], str(hh), UP, kt)
    counter_box(c, 560, 236, 410, x.L["lab"]["hl"], str(hl), UP, kt)
    x.aman = ["idle", "confused"] if f < th else ["idle", "happy"]
    if f > ts:
        x.bull = ["cheer", "excited"]


def b2(x):
    """A downtrend is the opposite. Each high is lower than the last... and each low is lower too. Stairs going down."""
    c, f, ws = x.c, x.f, x.ws
    panel(c, PX, PY, PW, PH)
    th, tl_, ts = ws("each", 0.3), ws("each", 0.6, 1), ws("stairs", ws("neeche", 0.85, 1))
    prog = len(DNC) * seg(f, 0.02, th - 0.01)
    dim = 0.5 if f > th else 1.0
    x.grow = CH2.draw(c, prog, dim)
    hi_pts = [CH2.hi_pt(i) for i in (0, 4, 9)]
    lo_pts = [CH2.lo_pt(i) for i in (2, 7, 12)]
    kh = seq_k(f, th, tl_ - 0.02, 3); kl = seq_k(f, tl_, ts - 0.02, 3)
    compare(c, CH2, hi_pts, kh, (x.L["lab"]["high"], x.L["lab"]["lh1"]), DN, True)
    compare(c, CH2, lo_pts, kl, (x.L["lab"]["low"], x.L["lab"]["ll1"]), DN, False)
    lh = sum(1 for k in kh[1:] if k > 0.6); ll = sum(1 for k in kl[1:] if k > 0.6)
    counter_box(c, 110, 236, 410, x.L["lab"]["lh"], str(lh), DN, 1.0)
    counter_box(c, 560, 236, 410, x.L["lab"]["ll"], str(ll), DN, 1.0)
    x.aman = ["idle", "worried"]
    if f > ts:
        x.bear = ["cheer", "smug"]; x.bull = ["tired", "worried"]


def b3(x):
    """Gold was in a downtrend. Aman bought one green candle, and the trend won."""
    c, f, ws = x.c, x.f, x.ws
    panel(c, PX, PY, PW, PH)
    tg = ws("green", 0.45)
    tw_ = ws("won", 0.85)
    prog = GREEN_I + seg(f, tg - 0.06, tg + 0.08) + seg(f, tw_ - 0.04, tw_ + 0.06) + seg(f, tw_ + 0.06, tw_ + 0.14)
    x.grow = CH0.draw(c, prog)
    # the downtrend, proven: its highs and lows tagged and joined
    kd = ease(seg(f, 0.03, 0.2))
    for i, kind in SW0:
        p = CH0.hi_pt(i) if kind == "LH" else CH0.lo_pt(i)
        pill(c, kind, p[0], p[1] - 40 if kind == "LH" else p[1] + 44, kd, bg=DN, size=24)
    dashed_path(c, [CH0.hi_pt(i) for i in (0, 3, 7)], kd, DN, 0.9)
    gx, gy = CH0.hi_pt(GREEN_I)
    kb = seg(f, tg, tg + 0.06)
    if kb > 0:
        pill(c, x.L["lab"]["buy"], gx, CH0.y(STORY[GREEN_I][2]) + 56, kb, bg=GOLD, size=24)
    counter_box(c, 110, 236, 410, x.L["lab"]["lh"], "2", DN, kd)
    counter_box(c, 560, 236, 410, x.L["lab"]["ll"], "2", DN, kd)
    ks = seg(f, tw_ + 0.08, tw_ + 0.16)
    x.after.append(lambda: stamp(c, x.L["lab"]["won"], 540, 850, ks, DN, 86))
    x.aman = ["phone", "happy"] if f < tw_ else ["idle", "shocked"]
    if f > tw_ + 0.12:
        x.bear = ["cheer", "smug"]; x.bull = ["tired", "worried"]


def _check(c, x, y, k, col):
    if k <= 0:
        return
    c.arc(x, y, 30 * eob(k), 0, 2 * math.pi); c.set_source_rgba(*col, 1); c.fill()
    c.move_to(x - 13, y); c.line_to(x - 3, y + 11); c.line_to(x + 15, y - 11)
    c.set_line_width(7); c.set_source_rgba(*INK, min(1, k)); c.stroke()


def b4(x):
    """So before you buy, check the lows. Are they getting higher? If not, wait."""
    c, f, ws = x.c, x.f, x.ws
    panel(c, PX, PY, PW, PH)
    k0 = ease(seg(f, 0.0, 0.1))
    text(c, x.L["lab"]["rule"], 540, 300, 96, GOLD, k0, "anton")
    text(c, x.L["lab"]["rule2"], 540, 370, 36, WHITE, k0, "bold")
    pill(c, x.L["lab"]["check"], 540, PY + 62, eob(seg(f, ws("check", 0.2), ws("check", 0.2) + 0.06)), bg=GOLD, size=32)
    MINI_UP.draw(c, 10 * seg(f, 0.02, 0.3)); MINI_DN.draw(c, 10 * seg(f, 0.02, 0.3))
    c.move_to(540, PY + 110); c.line_to(540, PY + PH - 30); c.set_source_rgba(1, 1, 1, 0.12); c.set_line_width(2); c.stroke()
    kl = seg(f, ws("lows", 0.35), ws("lows", 0.35) + 0.1)
    for ch, col in ((MINI_UP, UP), (MINI_DN, DN)):
        lows = [ch.lo_pt(i) for i in (1, 5, 9)]
        for j, (lx, ly) in enumerate(lows):
            kk = seg(kl, j * 0.25, j * 0.25 + 0.5)
            if kk > 0:
                c.arc(lx, ly, 22 * eob(kk), 0, 2 * math.pi); c.set_line_width(5); c.set_source_rgba(*col, 1); c.stroke()
        dashed_path(c, lows, seg(f, ws("higher", 0.55), ws("higher", 0.55) + 0.1), col, 1, 5)
    kh = seg(f, ws("higher", 0.55) + 0.05, ws("higher", 0.55) + 0.12)
    pill(c, x.L["lab"]["rising"], PX + 260, PY + PH - 34, kh, bg=UP, size=26)
    _check(c, PX + 420, PY + 165, kh, UP)
    kw = seg(f, ws("wait", 0.85), ws("wait", 0.85) + 0.06)
    pill(c, x.L["lab"]["falling"], PX + 704, PY + PH - 34, kh, bg=DN, fg=WHITE, size=26)
    x.after.append(lambda: stamp(c, x.L["lab"]["wait"], PX + 704, PY + 270, kw, DN, 70, 0.06))
    x.bull = ["point", "happy"]; x.bear = ["fold", "smug"]
    x.aman = ["idle", "confused"] if f < 0.5 else ["idle", "happy"]


def b5(x):
    """Tomorrow, support and resistance. Save this... and tell me, have you ever fought the trend?"""
    c, f, ws, T = x.c, x.f, x.ws, x.T
    panel(c, PX, PY, PW, PH)
    k1 = ease(seg(f, 0.02, 0.12))
    text(c, x.L["lab"]["next"], 540, PY + 110, 76, GOLD, k1, "anton")
    text(c, x.L["lab"]["next2"], 540, PY + 165, 34, WHITE, k1, "bold")
    # mini floor and ceiling preview: price bouncing between two lines
    y_c, y_f = PY + 230, PY + 360
    for yy, col in ((y_c, DN), (y_f, UP)):
        c.move_to(PX + 120, yy); c.line_to(PX + PW - 120, yy); c.set_line_width(6); c.set_source_rgba(*col, k1); c.stroke()
    pts = []
    for j in range(60):
        xx = PX + 120 + j * (PW - 240) / 59
        yy = (y_c + y_f) / 2 + (y_f - y_c) / 2 * 0.92 * math.sin(j * 0.42 + T * 2.2)
        pts.append((xx, yy))
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.set_source_rgba(*GOLD, k1); c.set_line_width(5); c.stroke()
    ksv = seg(f, ws("save", 0.3), ws("save", 0.3) + 0.06)
    pill(c, "SAVE + SHARE", 540, 320, ksv, bg=(0.26, 0.48, 0.98), fg=WHITE, size=58, pad=40)
    kq = seg(f, ws("tell", 0.5), ws("tell", 0.5) + 0.06)
    x.after.append(lambda: bubble(c, x.L["lab"]["q"], AMAN_X + 10, FEET - 300, kq, size=30))
    x.bull = ["wave", "happy"]; x.bear = ["cheer", "smug"]; x.aman = ["wave", "happy"]


LAB_EN = {"green": "1 GREEN DAY", "buy": "AMAN BUYS", "hh": "HIGHER HIGHS", "hl": "HIGHER LOWS", "lh": "LOWER HIGHS",
          "ll": "LOWER LOWS", "won": "THE TREND WON", "check": "CHECK THE LOWS", "rising": "LOWS RISING",
          "falling": "LOWS FALLING", "wait": "WAIT", "next": "DAY 4", "next2": "SUPPORT AND RESISTANCE",
          "q": "Ever fought the trend?", "high": "HIGH", "low": "LOW", "hh1": "HIGHER HIGH", "hl1": "HIGHER LOW", "lh1": "LOWER HIGH", "ll1": "LOWER LOW", "rule": "THE ONE RULE", "rule2": "before you buy"}
LAB_HI = {"green": "1 GREEN DIN", "buy": "AMAN NE KHAREEDA", "hh": "HIGHER HIGHS", "hl": "HIGHER LOWS",
          "lh": "LOWER HIGHS", "ll": "LOWER LOWS", "won": "TREND JEET GAYA", "check": "LOWS DEKHO",
          "rising": "LOWS UPAR JA RAHE", "falling": "LOWS NEECHE", "wait": "RUKO", "next": "DAY 4",
          "next2": "SUPPORT AUR RESISTANCE", "q": "Kabhi trend se lade ho?", "high": "HIGH", "low": "LOW", "hh1": "HIGHER HIGH", "hl1": "HIGHER LOW", "lh1": "LOWER HIGH", "ll1": "LOWER LOW", "rule": "EK RULE", "rule2": "khareedne se pehle"}

EP = {
    "voice": "aman_day03",
    "beats": [b0, b1, b2, b3, b4, b5],
    "en": {"hook": ["DAY 3: ONE GREEN DAY", "IS NOT A TREND"], "cap": EN_CAP, "vo": EN_CAP, "lab": LAB_EN,
           "handle": "@xauexplained"},
    "hi": {"hook": ["DAY 3: EK GREEN DIN", "TREND NAHI HOTA"], "cap": HI_CAP, "vo": HI_VO, "lab": LAB_HI,
           "w": {"each": "har", "bought": "khareed", "fell": "gir", "stairs": "seedhiyan", "won": "jeet", "check": "lows",
                 "higher": "upar", "wait": "ruko", "tell": "batao"},
           "handle": "@xauexplainedhindi"},
}
