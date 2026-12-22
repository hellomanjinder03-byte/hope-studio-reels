"""World Decoded (GLOBE look): for the first time in 81 years a woman will run the UN (22 Dec 2026).
Sources, both published 22 Dec 2026: Al Jazeera ("UN Security Council recommends Catherine Pollard as interim chief") and
ABC News Australia ("UN Security Council recommends Catherine Pollard as interim secretary-general"). Also The National,
France 24, Business Standard, ANI (21 and 22 Dec). Facts used (each in both): Council unanimously recommended Pollard on Mon 21 Dec
(New York); she is from Guyana, 66, at the UN since 1989 (ABC: 37 year career), runs the budget; caretaker 1 Jan to 28 Feb;
the resolution says she cannot be considered for the permanent post; the 193 member General Assembly must approve; she would be
the first woman to lead the UN in its 81 year history; Guterres leaves 31 Dec. Al Jazeera: 11 failed attempts, none of the
final candidates won all 5 veto powers. Veto powers: US, UK, France, Russia, China (Al Jazeera)."""
import math
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop, label_at, xmark, boom
from mk_eps.wd_unleader import chair, seat, council, panel, DOTS, P5, P5K
from mk_eps.wd_gitmo import padlock, soft


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=302)


LINES = ["For the first time in eighty one years, a woman will run the United Nations.",
         "Last night the Security Council, the fifteen countries that pick the UN's leader, chose Catherine Pollard, from Guyana.",
         "They voted eleven times for a full time leader... and never agreed.",
         "Five big powers each hold a veto. One single no, and that person is blocked.",
         "So Pollard is a stand in. She runs the UN for two months, January and February.",
         "She's worked there since 1989 and runs its budget... but the rules say she can't keep the job.",
         "Next, all 193 member countries must approve her. Then the search starts again.",
         "Eighty one years, and the first woman at the top. Save this, and send it to a friend."]

FAR = (-48, 6, 470, 540, 860)
NYC = (-74.0, 40.7)
GUY = (-58.9, 4.9)
MID = (-66, 22, 1250, 540, 900)
DARKP = hexc("#16263A")


def bust(c, x, y, s, a, col, ring=0.0):
    """a small leader token: head and shoulders"""
    if a <= 0: return
    if ring > 0: glow(c, x, y - 10 * s, 70 * s, col, 0.6 * a * ring)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_sub_path(); c.arc(0, -26, 15, 0, 6.2832); c.set_source_rgba(*col, a); c.fill()
    c.new_sub_path(); c.arc(0, 18, 27, math.pi, 0); c.close_path(); c.fill()
    c.restore()


def gflag(c, x, y, w, a, wave=0.0, g=0.0):
    """Guyana flag, simplified: green field, golden arrowhead, red triangle, centred at (x, y)"""
    if a <= 0: return
    h = w * 0.6
    c.save(); c.translate(x - w / 2, y - h / 2)
    c.rectangle(0, 0, w, h); c.set_source_rgba(*hexc("#009E49"), a); c.fill()
    c.move_to(0, 0); c.line_to(w, h / 2); c.line_to(0, h); c.close_path(); c.set_source_rgba(*ICE, a); c.fill()
    c.move_to(0, h * .04); c.line_to(w * .94, h / 2); c.line_to(0, h * .96); c.close_path(); c.set_source_rgba(*hexc("#FCD116"), a); c.fill()
    c.move_to(0, 0); c.line_to(w / 2, h / 2); c.line_to(0, h); c.close_path(); c.set_source_rgba(*SPACE, a); c.fill()
    c.move_to(0, h * .05); c.line_to(w * .45, h / 2); c.line_to(0, h * .95); c.close_path(); c.set_source_rgba(*hexc("#CE1126"), a); c.fill()
    c.rectangle(0, 0, w, h); c.set_source_rgba(*ICE, .7 * a); c.set_line_width(3); c.stroke()
    c.restore()


def timeline(c, lt, t0, y, a=1.0):
    """1945 to 2026: nine grey leader tokens, then one orange token at the end"""
    k = eout(seg(lt, t0, t0 + 1.0)) * a
    if k <= 0: return
    x0, x1 = 130, 830
    c.set_source_rgba(*STEEL, .5 * k); rrect(c, x0, y - 5, x1 - x0, 10, 5); c.fill()
    c.set_source_rgba(*ORANGE, k); rrect(c, x0, y - 5, (x1 - x0) * eout(seg(lt, t0, t0 + 1.2)), 10, 5); c.fill()
    for i in range(9):
        u = back(seg(lt, t0 + 0.1 + i * 0.08, t0 + 0.4 + i * 0.08))
        bust(c, x0 + 20 + i * 72, y - 48, 0.95 * max(u, .01), clamp(u) * a, STEEL)
    u = back(seg(lt, t0 + 1.0, t0 + 1.4))
    bust(c, x1 + 10, y - 56, 1.4 * max(u, .01), clamp(u) * a, ORANGE, ring=1.0)
    text(c, "1945", x0 + 10, y + 52, 30, STEEL, k, GH)
    text(c, "2026", x1 + 8, y + 52, 30, ORANGE, k, GH)


def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, MID, seg(lt, 0.0, 2.4))
    orbit(c, G, g, 0.22 * (1 - seg(lt, 1.4, 2.4)))
    earth(c, G, g, {"GUY": ORANGE}, 0.6 + 0.4 * eout(seg(lt, 0.0, 0.6)))
    great_arc(c, G, GUY, NYC, seg(lt, 1.2, 2.2), 1 - seg(lt, 2.5, 2.8))
    pin(c, G, *NYC, "UN, NEW YORK", g, eout(seg(lt, 1.9, 2.2)) * (1 - seg(lt, 2.6, 2.9)), side=1, dy=110)
    label_at(c, G, GUY[0], GUY[1] - 3, "GUYANA", eout(seg(lt, 1.0, 1.4)) * (1 - seg(lt, 2.6, 2.9)), ICE, 34)
    if lt > 2.6:
        c.set_source_rgba(*SPACE, 0.6 * seg(lt, 2.6, 3.0)); c.paint()
        timeline(c, lt, 2.65, 1060)
        n = int(round(lerp(0, 81, eout(seg(lt, 2.7, 3.7)))))
        pop(c, 540, 760, lt, 2.7, lambda a: (text(c, str(n), 0, 40, 170, ICE, a, GH), text(c, "YEARS", 0, 100, 40, ORANGE, a, GH)))
    topfade(c, 520)
    hl(c, "FIRST WOMAN TO RUN", "THE UN IN 81 YEARS", ORANGE, lt + 0.7)


def s1(c, lt, d, g):
    space(c, g)
    if lt < 3.7:
        horizon(c, g, 0.7, -74 + 3 * lt, 36)
        hl(c, "SECURITY COUNCIL", "15 COUNTRIES", ORANGE, lt)
        states = {i: 1 for i in range(15) if lt > 2.0 + i * 0.09}
        council(c, g, lt, 0.0, states=states)
        if lt < 1.9:
            k = eout(seg(lt, 0.9, 1.2)); text(c, "PICKS THE", 540, 800, 44, ICE, k, GH); text(c, "UN LEADER", 540, 856, 44, ICE, k, GH)
        else:
            n = len(states); text(c, f"{n} OF 15", 540, 845, 76, ORANGE if n == 15 else ICE, eout(seg(lt, 1.9, 2.1)), GH)
            if n == 15: text(c, "ALL YES", 540, 905, 36, ICE, eout(seg(lt, 3.4, 3.6)), GH)
        return
    t = lt - 3.7
    G = cam((-66, 22, 1250, 540, 900), (-59, 6, 3400, 540, 960), seg(t, 0, 1.6))
    earth(c, G, g, {"GUY": ORANGE})
    topfade(c, 520)
    hl(c, "THEY CHOSE", "CATHERINE POLLARD", ORANGE, t)
    pin(c, G, *GUY, "", g, eout(seg(t, 0.8, 1.1)))
    pop(c, 540, 600, lt, 3.9, lambda a: (glass(c, -330, -70, 660, 140, a), text(c, "FROM GUYANA", 0, 2, 52, ICE, a, GH),
                                         text(c, "SOUTH AMERICA", 0, 46, 24, ORANGE, a, BODY, True, track=3)))
    pop(c, 540, 1110, lt, 4.6, lambda a: gflag(c, 0, 0, 200, a))


def ballotbox(c, x, y, a):
    soft(c, x - 170, y - 130, 340, 260, 18, hexc("#13233A"), a, ICE, .7, 4)
    rrect(c, x - 110, y - 138, 220, 18, 9); c.set_source_rgba(*SPACE, a); c.fill()
    text(c, "VOTE", x, y + 30, 64, ICE, .9 * a, GH)


def s2(c, lt, d, g):
    space(c, g); horizon(c, g, 0.7, -70 + 3 * lt, 34)
    hl(c, "THEY VOTED", "11 TIMES", ORANGE, lt) if lt < 2.9 else hl(c, "AND NEVER", "AGREED", ORANGE, lt - 2.9)
    ballotbox(c, 540, 1030, eout(seg(lt, 0, 0.3)))
    n = 0
    for i in range(11):
        t0 = 0.3 + i * 0.22; u = seg(lt, t0, t0 + 0.3)
        if u <= 0: continue
        if u >= 1: n += 1; continue
        y = lerp(790, 905, ease(u)); rrect(c, 490, y - 40, 100, 80, 8); c.set_source_rgba(*ICE, 1); c.fill()
        c.set_source_rgba(*STEEL, 1); c.set_line_width(4); c.move_to(510, y - 14); c.line_to(570, y - 14); c.move_to(510, y + 10); c.line_to(560, y + 10); c.stroke()
    text(c, str(n), 540, 700, 150, ORANGE if n == 11 else ICE, eout(seg(lt, 0.3, 0.5)) * (1 if n else .3), GH)
    if lt > 2.9:
        pop(c, 540, 1040, lt, 2.9, lambda a: (c.rotate(-0.08), rrect(c, -260, -62, 520, 124, 16), c.set_source_rgba(*SPACE, .85 * a), c.fill_preserve(),
            c.set_source_rgba(*ORANGE, a), c.set_line_width(10), c.stroke(), text(c, "NO DEAL", 0, 26, 86, ORANGE, a, GH)))
        boom(c, 540, 1040, seg(lt, 2.9, 3.6))


def s3(c, lt, d, g):
    space(c, g)
    lo, la = P5K[-1][1:]
    # this line is shorter: run the 5 country lights 2.9 s earlier than yesterday's scene
    sh = 2.9; lt2 = lt + sh
    for (t1, lo1, la1), (t2, lo2, la2) in zip(P5K, P5K[1:]):
        if lt2 <= t2: u = ease(seg(lt2, t1, t2)); lo, la = lerp(lo1, lo2, u), lerp(la1, la2, u); break
    G = Globe(lo, la, 560, 540, 900); orbit(c, G, g, 0.15)
    earth(c, G, g, {k: ORANGE for k, _, _, t, _ in P5 if lt2 > t}, 1.0, dim=0.8)
    topfade(c, 600)
    hl(c, "5 POWERS", "HOLD A VETO", ORANGE, lt) if lt < 2.6 else hl(c, "ONE NO", "BLOCKS ANYONE", ORANGE, lt - 2.6)
    for i, (_, nm, ll, t, dy) in enumerate(P5):
        on = lt2 > t; k = back(seg(lt2, t, t + 0.3)) if on else 1
        seat(c, 240 + i * 150, 1150, 48 * max(k, .4), eout(seg(lt, 0.1, 0.4)), 2 if on else 0, g)
        if on: text(c, nm, 240 + i * 150, 1220, 22, ICE, eout(seg(lt2, t, t + 0.3)), BODY, True)
    if lt > 2.7:
        k = eout(seg(lt, 2.7, 3.0)); c.set_source_rgba(*SPACE, .72 * k); c.rectangle(0, 560, W, 540); c.fill()
        bust(c, 540, 900, 3.2, k, ICE)
        if lt > 3.3:
            xmark(c, 540, 860, 120 * back(seg(lt, 3.3, 3.6)), 1, ORANGE, 26); boom(c, 540, 860, seg(lt, 3.3, 4.0))
        pop(c, 540, 1040, lt, 3.6, lambda a: (rrect(c, -180, -40, 360, 80, 14), c.set_source_rgba(*ORANGE, a), c.fill(), text(c, "BLOCKED", 0, 18, 50, SPACE, a, GH)))


def s4(c, lt, d, g):
    space(c, g); horizon(c, g, 0.8, -74 + 3 * lt, 34)
    hl(c, "A STAND IN", "FOR 2 MONTHS", ORANGE, lt)
    chair(c, 540, 930, 0.95, eout(seg(lt, 0.0, 0.4)), g, 0)
    bust(c, 540, lerp(700, 790, back(seg(lt, 0.5, 0.9))), 2.2, eout(seg(lt, 0.5, 0.8)), ORANGE, ring=1)
    pop(c, 540, 520, lt, 0.9, lambda a: (c.rotate(-0.05), rrect(c, -170, -42, 340, 84, 14), c.set_source_rgba(*ICE, a), c.fill(), text(c, "TEMPORARY", 0, 16, 44, SPACE, a, GH)))
    if lt > 1.6:
        a = eout(seg(lt, 1.6, 2.0)); u = seg(lt, 2.4, 4.4)
        for i, m in enumerate(("JAN", "FEB")):
            x = 200 + i * 345; rrect(c, x, 1050, 330, 100, 18); c.set_source_rgba(*DARKP, a); c.fill()
            k = clamp(u * 2 - i)
            if k > 0.06: rrect(c, x, 1050, 330 * k, 100, 18); c.set_source_rgba(*ORANGE, a); c.fill()
            text(c, m, x + 165, 1118, 50, ICE, a, GH)
        text(c, "1 JAN  TO  28 FEB", 540, 1200, 30, ICE, a * .9, BODY, True, track=2)


def budget(c, x, y, a, g, lt):
    """the UN budget book: a glass sheet with rising bars"""
    glass(c, x - 190, y - 140, 380, 280, a)
    text(c, "UN BUDGET", x, y - 82, 34, ICE, a, GH)
    for i, h in enumerate((70, 110, 90, 130, 100)):
        k = eout(seg(lt, 1.6 + i * .1, 2.0 + i * .1)); hh = h * k * (1 + .04 * math.sin(g * 3 + i))
        rrect(c, x - 150 + i * 64, y + 110 - hh, 44, hh, 6); c.set_source_rgba(*(ORANGE if i == 3 else SKY), a); c.fill()


def s5(c, lt, d, g):
    space(c, g); horizon(c, g, 0.7, -62 + 3 * lt, 30)
    if lt < 3.2:
        hl(c, "AT THE UN", "SINCE 1989", ORANGE, lt)
        yr = int(round(lerp(0, 37, eout(seg(lt, 0.2, 1.4)))))
        pop(c, 540, 640, lt, 0.1, lambda a: (text(c, str(yr), 0, 50, 150, ICE, a, GH), text(c, "YEARS AT THE UN", 0, 110, 32, ORANGE, a, BODY, True, track=2)))
        budget(c, 540, 1030, eout(seg(lt, 1.4, 1.8)), g, lt)
        return
    t = lt - 3.2
    hl(c, "BUT SHE CAN'T", "KEEP THE JOB", ORANGE, t)
    chair(c, 540, 1130, 0.9, 1, g, 0)
    padlock(c, 540, 820, 1.0, eout(seg(t, 0, 0.3)), seg(t, 0.4, 0.9))
    boom(c, 540, 800, seg(t, 0.85, 1.5))
    pop(c, 540, 600, lt, 3.9, lambda a: (rrect(c, -230, -36, 460, 72, 14), c.set_source_rgba(*SPACE, .8 * a), c.fill_preserve(), c.set_source_rgba(*ICE, .6 * a), c.set_line_width(2), c.stroke(),
                                         text(c, "THE RULES SAY SO", 0, 13, 34, ICE, a, BODY, True, track=2)))


def s6(c, lt, d, g):
    space(c, g)
    G = Globe(-70 + 22 * lt, 18, 440, 540, 860); orbit(c, G, g, 0.2); earth(c, G, g, {"GUY": ORANGE}, dim=.85)
    n = eout(seg(lt, 0.3, 2.2))
    for i, (lo, la) in enumerate(DOTS):
        u = seg(n * 1.15, i / len(DOTS), i / len(DOTS) + 0.1)
        if u <= 0: continue
        x, y, z = G.p(lo, la)
        if z > 0.05:
            glow(c, x, y, 24, SKY, 0.5 * u); c.arc(x, y, 5.5, 0, 6.2832); c.set_source_rgba(*ICE, u); c.fill()
    topfade(c, 560)
    if lt < 2.7:
        hl(c, f"ALL {int(193 * n)} COUNTRIES", "MUST APPROVE", ORANGE, lt)
    else:
        hl(c, "THEN THE SEARCH", "STARTS AGAIN", ORANGE, lt - 2.7)
        # a magnifying glass sweeps the globe
        u = lt - 2.7; a = eout(seg(u, 0, 0.3)); mx, my = 540 + 230 * math.cos(u * 2.2), 860 + 150 * math.sin(u * 2.9)
        glow(c, mx, my, 160, SKY, .3 * a)
        c.new_sub_path(); c.arc(mx, my, 95, 0, 6.2832); c.set_source_rgba(*ICE, .12 * a); c.fill_preserve(); c.set_source_rgba(*ICE, a); c.set_line_width(14); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(26); c.move_to(mx + 68, my + 68); c.line_to(mx + 150, my + 150); c.stroke()
    pop(c, 540, 1150, lt, 0.4, lambda a: (glass(c, -300, -60, 600, 120, a), text(c, "ALL 193 MEMBERS VOTE", 0, 14, 38, ICE, a, GH)))


def s7(c, lt, d, g):
    space(c, g)
    G = cam((-59, 6, 2600, 540, 900), (-40, 12, 430, 540, 800), seg(lt, 0, 2.4)); orbit(c, G, g, 0.2 * seg(lt, 1.6, 2.4)); earth(c, G, g, {"GUY": ORANGE}, 1, dim=.85)
    topfade(c, 520)
    hl(c, "81 YEARS", "THE FIRST WOMAN", ORANGE, lt)
    pop(c, 540, 1110, lt, 1.8, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))
    text(c, "SEND IT TO A FRIEND", 540, 1220, 28, ICE, clamp(seg(lt, 2.1, 2.4)), BODY, True, track=3)


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -24) for s in starts[1:]]
    fx += [(starts[2] + 2.9, "stomp", -26), (starts[3] + 3.3, "stomp", -28), (starts[5] + 3.6, "chest", -28)]
    return fx


EP = {"voice": "wd_pollard_en", "lines": LINES, "tempo": 1.03, "lead": 0.2, "gap": 0.25, "tail": 0.9, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.15, "sfx": sfx,
      "keys": ("first", "woman", "eighty", "united", "nations", "security", "council", "fifteen", "pollard", "guyana", "eleven",
               "veto", "blocked", "stand", "two", "months", "1989", "budget", "193", "approve", "search")}
