"""Timeline of the conflict. Sources: Al Jazeera, NPR, Euronews 2 Jan 2027 (new strikes); Boston Globe timeline 8 Jul 2026, WTOP / AP Jul 2026,
Dawn (28 Feb strikes, 7 to 8 Apr ceasefire, US strikes again from 8 Jul). No casualty numbers, no sides, no strikes drawn."""
from mk_eps.wd_safe import *
LINES = ["How did the Iran war get here? The whole timeline, in thirty seconds.",
         "In February 2026, the US and Israel struck Iran. Iran then fired back across the region.",
         "In April came a ceasefire... an agreement to stop fighting.",
         "It did not last. By July, the US was striking Iran again.",
         "Talks stalled. Then, on January 2nd, the US and Israel began a major new round of strikes.",
         "Save this timeline, and send it to someone confused by the news."]
wt = wtf(LINES); HOT = {"IRN": ORANGE}; ALL = {"IRN": ORANGE, "ISR": SKYB, "USA": hexc("#2F5A86")}
ST = [("FEB", 0), ("APR", 2 / 11), ("JUL", 5 / 11), ("JAN", 1.0)]


def line(c, y, lt, n0, n1, a, g, d=0.8):
    """the running timeline: travels from stop n0 to stop n1"""
    X = lambda u: lerp(150, 850, u); k = ease(seg(lt, 0, d)); u = lerp(ST[n0][1], ST[n1][1], k)
    c.set_source_rgba(*STEEL, 0.45 * a); rrect(c, 150, y - 6, 700, 12, 6); c.fill(); c.set_source_rgba(*ORANGE, a); rrect(c, 150, y - 6, max(12, 700 * u), 12, 6); c.fill()
    for i, (m, p) in enumerate(ST):
        on = u >= p - 0.01; c.new_sub_path(); c.arc(X(p), y, 17 if on else 11, 0, 6.2832); c.set_source_rgba(*(ORANGE if on else STEEL), a); c.fill(); text(c, m, X(p), y + 58, 34, ICE if on else STEEL, a, GH)
    glow(c, X(u), y, 60 + 12 * math.sin(g * 6), ORANGE, 0.9 * a); c.new_sub_path(); c.arc(X(u), y, 9, 0, 6.2832); c.set_source_rgba(*ICE, a); c.fill()


def s0(c, lt, d, g):
    space(c, g); G = cam((35, 20, 500, 540, 860), (53, 31, 1500, 540, 860), seg(lt, -0.3, d - 0.3))
    if G.R < 900: orbit(c, G, g, 0.2)
    earth(c, G, g, HOT, 1, lift=6); rings_on(c, *G.p(53.5, 32.5)[:2], g, 1, 200, ICE)
    topfade(c, 620); c.set_source_rgba(*SPACE, 0.55); rrect(c, 90, 1070, 820, 160, 30); c.fill(); line(c, 1120, lt, 0, 3, 1, g, d)
    hl(c, "HOW DID THE IRAN WAR", "GET HERE?", ORANGE, lt + 0.7)


def s1(c, lt, d, g):
    space(c, g); ti = wt(1, "iran", d); tr = wt(1, "fired", d)
    G = cam((10, 34, 640, 540, 850), (48, 31, 1350, 540, 850), seg(lt, 0.6, 2.4)); earth(c, G, g, ALL, 1, lift=6)
    x, y, _ = G.p(53.5, 32.5); rings_on(c, x, y, g, seg(lt, ti - 0.2, ti + 0.1), 230, ICE)
    tag_at(c, G, 53.5, 32.5, "IRAN", clamp(seg(lt, ti - 0.2, ti + 0.1)), ICE, SPACE, 36); tag_at(c, G, 35, 31.5, "ISRAEL", clamp(seg(lt, ti - 0.6, ti - 0.3)), SKYB, SPACE, 28, dy=30)
    topfade(c, 560)
    if lt < tr - 0.3: hl(c, "FEBRUARY 2026", "US + ISRAEL STRIKE IRAN", ORANGE, lt)
    else: hl(c, "THEN IRAN", "FIRES BACK", ORANGE, lt - tr + 0.3)
    c.set_source_rgba(*SPACE, 0.55); rrect(c, 90, 1070, 820, 160, 30); c.fill(); line(c, 1120, lt, 0, 0, 1, g)


def s2(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 52 + lt * 0.5, -22); tc = wt(2, "ceasefire", d); ta = wt(2, "agreement", d)
    deal_doc(c, 500, 800 + 8 * math.sin(g * 2), 1.15, clamp(seg(lt, 0, 0.35)), 0, "CEASEFIRE"); tick(c, 620, 920, 1.6, seg(lt, tc, tc + 0.6))
    topfade(c, 540); hl(c, "APRIL", "A CEASEFIRE", GREEN, lt); line(c, 1120, lt, 0, 1, 1, g)
    pop(c, 500, 1045, lt, ta, lambda a: badge(c, "= AGREEING TO STOP FIGHTING", 0, 0, a, ICE, 32))


def s3(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 52 + lt * 0.5, -22)
    deal_doc(c, 500, 810 + 8 * math.sin(g * 2), 1.15, 1, seg(lt, 0.2, 0.9), "CEASEFIRE"); tj = wt(3, "july", d)
    topfade(c, 540)
    if lt < tj - 0.2: hl(c, "BUT IT DID", "NOT LAST", ORANGE, lt)
    else: hl(c, "JULY", "US STRIKES IRAN AGAIN", ORANGE, lt - tj + 0.2)
    line(c, 1120, lt - tj + 0.6, 1, 2, 1, g)


def s4(c, lt, d, g):
    space(c, g); tj = wt(4, "january", d); tm = wt(4, "major", d)
    G = cam((48, 31, 900, 540, 850), (50, 31, 1400, 540, 850), seg(lt, 0, d)); earth(c, G, g, {"IRN": ORANGE, "ISR": SKYB}, 1, lift=6); rings_on(c, *G.p(53.5, 32.5)[:2], g, seg(lt, tj, tj + 0.3), 260, ICE, 4)
    topfade(c, 560)
    if lt < tj - 0.3: hl(c, "THE TALKS", "STALLED", ICE, lt)
    else: hl(c, "2 JANUARY 2027", "A NEW ROUND BEGINS", ORANGE, lt - tj + 0.3)
    pop(c, 250, 720, lt, tj - 0.1, lambda a: calpage(c, 0, 0, a, "JAN", "2"))
    c.set_source_rgba(*SPACE, 0.55); rrect(c, 90, 1070, 820, 160, 30); c.fill(); line(c, 1120, lt - tj + 0.5, 2, 3, 1, g)


def s5(c, lt, d, g):
    end_scene(c, lt, d, g, HOT, "FEB, APRIL, JULY, JAN", "THE WHOLE TIMELINE", 0.3, (50, 31, 1400, 540, 820), None, (50, 22, 480, 540, 800))


EP = dict(BASE_EP, voice="wd_howwegothere_en", lines=LINES, scenes=[s0, s1, s2, s3, s4, s5],
          keys=("iran", "timeline,", "february", "israel", "april", "ceasefire", "july,", "stalled.", "january", "2nd,", "new", "save", "send"))
