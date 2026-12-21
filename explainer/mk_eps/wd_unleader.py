"""World Decoded (GLOBE look): the United Nations has no agreed next leader, 10 days before the job is empty (21 Dec 2026).
Sources: MercoPress (21 Dec), Sudan Tribune (21 Dec), Al Jazeera (19 Dec), Kyiv Independent (19 Dec), Swissinfo / EFE (18 Dec).
Facts used (each in 2 or more): Guterres's term ends 31 Dec; Security Council has 15 members, 5 permanent ones can veto; 11 informal
votes, no winner; the top candidate got 10 of 15 votes with 2 permanent members against; Council meets again on Mon 21 Dec on a
caretaker for about two months; favourite Catherine Pollard (Guyana), would be the first woman to lead the UN; last case 1961."""
import math
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop, label_at, calendar, xmark, boom   # also lifts Crimea out of RUS
import wdx


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=302)   # low enough that the living camera never lifts it into the top bar

LINES = ["In ten days, the United Nations loses its leader... and they can't agree on a new one.",
         "The UN is 193 countries. Its top official, the secretary general, leaves on December 31.",
         "Fifteen countries, called the Security Council, pick the next one. They've voted eleven times.",
         "The problem? The veto. Five of them can each block anyone: America, Britain, France, Russia and China.",
         "One candidate won ten of the fifteen votes... and two of those five still said no.",
         "So today, they try to agree on a stand in, for about two months.",
         "The favourite: Catherine Pollard, from Guyana. She'd be the first woman to lead it.",
         "The last stand in was in 1961.",
         "Save this, and send it to a friend who wants the job."]

FAR = (20, 15, 470)
NYC = (-74.0, 40.7)
NY1 = (-80, 36, 1350, 540, 840)
GUY = (-58.9, 4.9)

DOTS = []
for _k, _v in wdx.world().items():
    _b = max(_v["polys"], key=lambda p: len(p[0]))[0]
    DOTS.append((sum(q[0] for q in _b) / len(_b), sum(q[1] for q in _b) / len(_b)))
DOTS.sort()


def chair(c, x, y, s, a, g, q=1.0):
    """the empty top chair, front on, feet at (x, y). q = the floating question mark"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, -190, 300, SKY, 0.22 * a)
    c.save(); c.scale(1, 0.16); glow(c, 0, 0, 170, SPACE, 0.9 * a); c.restore()
    wood, pad, rim = hexc("#26364C"), hexc("#3C6EA8"), ICE
    for sx in (-1, 1):
        c.set_source_rgba(*wood, a); rrect(c, sx * 84 - 10, -120, 20, 120, 6); c.fill_preserve(); c.set_source_rgba(*rim, 0.5 * a); c.set_line_width(2); c.stroke()
    rrect(c, -92, -400, 184, 270, 40); c.set_source_rgba(*wood, a); c.fill_preserve(); c.set_source_rgba(*rim, 0.9 * a); c.set_line_width(5); c.stroke()
    rrect(c, -68, -376, 136, 214, 28); c.set_source_rgba(*pad, a); c.fill()
    for bx, by in ((-30, -320), (30, -320), (0, -270), (-30, -220), (30, -220)):
        c.arc(bx, by, 5, 0, 6.2832); c.set_source_rgba(*rim, 0.6 * a); c.fill()
    rrect(c, -104, -160, 208, 52, 18); c.set_source_rgba(*pad, a); c.fill_preserve(); c.set_source_rgba(*rim, 0.8 * a); c.set_line_width(4); c.stroke()
    for sx in (-1, 1):
        rrect(c, sx * 112 - 14, -236, 28, 100, 12); c.set_source_rgba(*wood, a); c.fill_preserve(); c.set_source_rgba(*rim, 0.8 * a); c.set_line_width(4); c.stroke()
    if q > 0:
        c.save(); c.translate(0, -240 + 12 * math.sin(g * 3)); c.rotate(0.08 * math.sin(g * 2.2)); glow(c, 0, -40, 130, ORANGE, 0.55 * a * q)
        text(c, "?", 0, 24, 170, ORANGE, a * q, GH); c.restore()
    c.restore()


def seat(c, x, y, r, a, st, g):
    """one council seat: 0 waiting, 1 yes (tick), 2 veto (orange cross)"""
    if a <= 0: return
    col = (STEEL, ICE, ORANGE)[st]
    if st: glow(c, x, y, r * 1.9, SKY if st == 1 else ORANGE, 0.4 * a)
    c.new_sub_path(); c.arc(x, y, r, 0, 6.2832); c.set_source_rgba(*(hexc("#16263A") if st == 0 else col), a); c.fill_preserve()
    c.set_source_rgba(*col, a); c.set_line_width(4); c.stroke()
    if st == 1:
        c.set_source_rgba(*SPACE, a); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(x - r * .4, y); c.line_to(x - r * .1, y + r * .33); c.line_to(x + r * .42, y - r * .33); c.stroke()
    elif st == 2: xmark(c, x, y, r * .36, a, SPACE, 10)
    else:   # little person sitting at the desk
        c.arc(x, y - r * .22, r * .24, 0, 6.2832); c.set_source_rgba(*STEEL, a); c.fill()
        c.arc(x, y + r * .52, r * .42, math.pi, 0); c.fill()


def panel(c, x, y, w, big, sub, lt, t0, size=46, col=ICE, edge=ORANGE):
    def f(a):
        glass(c, -w / 2, -72, w, 144, a, edge); text(c, big, 0, 6, size, col, a, GH)
        text(c, sub, 0, 48, 25, ORANGE if col == ICE else ICE, a, BODY, True, track=2)
    pop(c, x, y, lt, t0, f)


def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, NY1, seg(lt, 0.0, 2.2))
    if G.R < 900: orbit(c, G, g, 0.22 * (1 - seg(lt, 1.2, 2.2)))
    earth(c, G, g, {"USA": ORANGE}, eout(seg(lt, 0.7, 1.6)))
    topfade(c, 520)
    hl(c, "THE UN LOSES ITS LEADER", "IN 10 DAYS", ORANGE, lt + 0.7)
    pin(c, G, *NYC, "UN, NEW YORK", g, eout(seg(lt, 1.4, 1.7)) * (1 - seg(lt, 2.8, 3.0)), side=-1, dy=-215)
    if lt > 2.85:
        k = back(seg(lt, 2.85, 3.3)); c.set_source_rgba(*SPACE, 0.5 * seg(lt, 2.85, 3.3)); c.paint()
        topfade(c, 520); hl(c, "THE UN LOSES ITS LEADER", "IN 10 DAYS", ORANGE, 9)
        chair(c, 540, lerp(1330, 1210, k), 1.45 * max(k, .05), clamp(seg(lt, 2.85, 3.1)), g, eout(seg(lt, 3.3, 3.6)))


def s1(c, lt, d, g):
    space(c, g)
    if lt < 2.75:
        G = Globe(-40 + 26 * lt, 18, 415, 540, 850); orbit(c, G, g, 0.2); earth(c, G, g)
        n = eout(seg(lt, 0.2, 1.8))
        for i, (lo, la) in enumerate(DOTS):
            u = seg(n * 1.15, i / len(DOTS), i / len(DOTS) + 0.1)
            if u <= 0: continue
            x, y, z = G.p(lo, la)
            if z > 0.05:
                glow(c, x, y, 26, ORANGE, 0.55 * u); c.arc(x, y, 5.5, 0, 6.2832); c.set_source_rgba(*ICE, u); c.fill()
        hl(c, "THE UN IS A CLUB OF", f"{int(193 * n)} COUNTRIES", ORANGE, lt)
        return
    horizon(c, g, 0.8, -40 + 4 * lt, 34)
    t = lt - 2.75
    hl(c, "ITS TOP OFFICIAL", "IS LEAVING", ORANGE, t)
    chair(c, 400, 1190, 1.15, eout(seg(t, 0, 0.35)), g, eout(seg(t, 2.2, 2.6)))
    # the official stands by the chair, then walks away
    w = seg(t, 1.1, 2.5); x = lerp(610, 980, w); st = math.sin(t * 11) * (1 if 0 < w < 1 else 0)
    person(c, x, 1200 - 6 * abs(st), 0.86, {"hoodie": False, "lapels": True, "top": hexc("#33445C"), "hair": "slick", "hair_col": hexc("#B9C2CC"),
           "look": 0.8 * seg(t, 0.9, 1.2), "arm_l": 0.15 + 0.35 * st, "arm_r": -0.15 - 0.35 * st, "lean": 0.03 * st, "smile": 0.1},
           a=eout(seg(t, 0.1, 0.5)) * (1 - seg(t, 2.1, 2.45)), rim=SKY)
    panel(c, 540, 510, 760, "SECRETARY GENERAL", "THE UN'S TOP JOB", lt, 2.95, 50)
    pop(c, 760, 760, lt, 5.1, lambda a: calendar(c, 0, 0, "31", "DEC", a, True, "LAST DAY"))


def council(c, g, lt, t0, cx=540, cy=790, states=None, step=0.06):
    """15 seats around a horseshoe table"""
    c.save(); c.translate(cx, cy + 40)
    a = eout(seg(lt, t0, t0 + 0.4)); c.set_source_rgba(*hexc("#22344C"), a); c.set_line_width(40)
    c.new_sub_path(); c.arc(0, 0, 215, math.pi * 0.86, math.pi * 2.14); c.stroke()
    c.set_source_rgba(*SKY, 0.5 * a); c.set_line_width(3); c.new_sub_path(); c.arc(0, 0, 236, math.pi * 0.86, math.pi * 2.14); c.stroke(); c.restore()
    for i in range(15):
        an = math.pi * (0.84 + 1.32 * i / 14); k = back(seg(lt, t0 + 0.1 + i * step, t0 + 0.4 + i * step))
        bob = 4 * math.sin(g * 3 + i * 1.3)
        seat(c, cx + 318 * math.cos(an), cy + 40 + 318 * math.sin(an) + bob, 36 * max(k, 0.01), clamp(k), (states or {}).get(i, 0), g)


def s2(c, lt, d, g):
    space(c, g); horizon(c, g, 0.7, -74 + 3 * lt, 36)
    hl(c, "15 COUNTRIES", "PICK THE NEXT ONE", ORANGE, lt)
    council(c, g, lt, 0.0)
    n = int(clamp((lt - 3.4) / 1.4) * 11)
    if lt < 3.3:
        k = eout(seg(lt, 1.0, 1.4)); text(c, "SECURITY", 540, 800, 48, ICE, k, GH); text(c, "COUNCIL", 540, 856, 48, ICE, k, GH)
    else:
        k = eout(seg(lt, 3.3, 3.6)); text(c, str(max(1, n)), 540, 840, 150, ORANGE, k, GH)
        text(c, "VOTES", 540, 895, 38, ICE, k, GH)
    for i in range(11):
        t0 = 3.4 + i * 0.127
        if lt > t0:
            k = back(seg(lt, t0, t0 + 0.25)); x = 540 + (i - 5) * 66
            rrect(c, x - 26 * k, 1100 - 32 * k, 52 * k, 64 * k, 8); c.set_source_rgba(*ICE, 0.95); c.fill(); xmark(c, x, 1100, 13 * k, 1, ORANGE, 8)
    if lt > 4.6: text(c, "NO WINNER YET", 540, 1200, 40, ICE, eout(seg(lt, 4.6, 4.9)), GH)


P5 = [("USA", "AMERICA", (-98, 39), 3.75, 0), ("GBR", "BRITAIN", (-2, 54), 4.3, -46), ("FRA", "FRANCE", (2.5, 46.5), 4.75, 46),
      ("RUS", "RUSSIA", (60, 60), 5.2, 0), ("CHN", "CHINA", (103, 35), 5.75, 0)]
P5K = [(0, -98, 36), (3.75, -92, 38), (4.35, -8, 48), (4.9, 4, 48), (5.35, 55, 50), (5.95, 95, 42), (9, 100, 40)]


def s3(c, lt, d, g):
    space(c, g)
    for (t1, lo1, la1), (t2, lo2, la2) in zip(P5K, P5K[1:]):
        if lt <= t2: u = ease(seg(lt, t1, t2)); lo, la = lerp(lo1, lo2, u), lerp(la1, la2, u); break
    else: lo, la = P5K[-1][1:]
    dimk = 1 - seg(lt, 3.0, 3.35)
    G = Globe(lo, la, lerp(540, 590, ease(seg(lt, 3.2, 4.2))), 540, 880); orbit(c, G, g, 0.15)
    earth(c, G, g, {k: ORANGE for k, _, _, t, _ in P5 if lt > t}, 1.0, dim=1 - 0.5 * dimk)
    topfade(c, 600)
    if lt < 3.35:
        hl(c, "THE PROBLEM", "THE VETO", ORANGE, lt)
        for i in range(5):
            k = back(seg(lt, 1.9 + i * 0.16, 2.2 + i * 0.16))
            if k > 0: seat(c, 240 + i * 150, 1130, 54 * k, dimk, 2, g)
        pop(c, 540, 760, lt, 0.8, lambda a: (c.rotate(-0.07), rrect(c, -330, -110, 660, 220, 18), c.set_source_rgba(*SPACE, 0.75 * a * dimk), c.fill_preserve(),
            c.set_source_rgba(*ORANGE, a * dimk), c.set_line_width(11), c.stroke(), text(c, "BLOCKED", 0, 20, 116, ORANGE, a * dimk, GH),
            text(c, "ONE NO IS ENOUGH", 0, 78, 32, ICE, a * dimk, BODY, True, track=3)))
    else:
        hl(c, "THESE 5 CAN", "BLOCK ANYONE", ORANGE, lt - 3.2)
        for i, (_, nm, ll, t, dy) in enumerate(P5):
            x, y, z = G.p(*ll)
            if z > 0.25 and lt > t and 150 < x < 920 and y > 470:
                a = eout(seg(lt, t, t + 0.25)); font(c, GH, 40); tw = c.text_extents(nm)[4]
                rrect(c, x - tw / 2 - 16, y + dy - 34, tw + 32, 50, 12); c.set_source_rgba(*SPACE, 0.78 * a); c.fill(); text(c, nm, x, y + dy + 6, 40, ICE, a, GH)
            on = lt > t; k = back(seg(lt, t, t + 0.3)) if on else 1
            seat(c, 240 + i * 150, 1160, 48 * max(k, .4), eout(seg(lt, 3.35, 3.6)), 2 if on else 0, g)


def s4(c, lt, d, g):
    space(c, g); horizon(c, g, 0.7, 10 + 3 * lt, 36)
    hl(c, "10 OF 15 VOTES", "STILL BLOCKED", ORANGE, lt) if lt > 3.0 else hl(c, "ONE CANDIDATE", "GOT 10 OF 15", ORANGE, lt)
    yes = [i for i in range(15) if i not in (1, 4, 7, 10, 13)]
    states = {i: 1 for j, i in enumerate(yes) if lt > 0.5 + j * 0.13}
    n = len(states)
    if lt > 2.9: states[4] = 2
    if lt > 3.25: states[10] = 2
    council(c, g, lt, -2.0, states=states)
    if lt < 2.8:
        text(c, str(n), 540, 850, 190, ICE, 1, GH); text(c, "YES", 540, 910, 40, SKY, 1, GH)
    else:
        nn = 1 if lt < 3.25 else 2; text(c, str(nn), 540, 850, 190, ORANGE, 1, GH); text(c, "VETOES" if nn == 2 else "VETO", 540, 910, 40, ICE, 1, GH)
        for j, i in enumerate((4, 10)):
            an = math.pi * (0.84 + 1.32 * i / 14); boom(c, 540 + 318 * math.cos(an), 830 + 318 * math.sin(an), seg(lt, 2.9 + .35 * j, 3.6 + .35 * j))
    # yes bar
    k = n / 15; rrect(c, 190, 1130, 700, 46, 23); c.set_source_rgba(*hexc("#16263A"), 1); c.fill()
    if n: rrect(c, 190, 1130, 700 * k, 46, 23); c.set_source_rgba(*ICE, 1); c.fill()
    if lt > 2.9:
        w = eout(seg(lt, 2.9, 3.4)); c.set_source_rgba(*ORANGE, 1); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(180, 1153); c.line_to(180 + 720 * w, 1153); c.stroke()
    text(c, "VOTES", 540, 1225, 28, STEEL, 1, BODY, True, track=4)


def s5(c, lt, d, g):
    space(c, g); horizon(c, g, 0.8, -74 + 3 * lt, 34)
    hl(c, "TODAY: FIND", "A STAND IN", ORANGE, lt)
    pop(c, 285, 670, lt, 0.1, lambda a: calendar(c, 0, 0, "21", "DEC", a, True, "TODAY"))
    chair(c, 660, 1040, 1.2, eout(seg(lt, 0.2, 0.6)), g, 1 - seg(lt, 1.3, 1.6))
    if lt > 1.4:
        pop(c, 660, 740, lt, 1.4, lambda a: (c.rotate(-0.1), rrect(c, -190, -50, 380, 100, 14), c.set_source_rgba(*ORANGE, a), c.fill(), text(c, "TEMPORARY", 0, 18, 50, SPACE, a, GH)))
    if lt > 2.0:
        a = eout(seg(lt, 2.0, 2.4)); u = seg(lt, 2.2, 3.5)
        for i, m in enumerate(("JAN", "FEB")):
            x = 200 + i * 345; rrect(c, x, 1115, 330, 90, 18); c.set_source_rgba(*hexc("#16263A"), a); c.fill()
            k = clamp(u * 2 - i)
            if k > 0.06: rrect(c, x, 1115, 330 * k, 90, 18); c.set_source_rgba(*ORANGE, a); c.fill()
            text(c, m, x + 165, 1177, 46, ICE, a, GH)


def s6(c, lt, d, g):
    space(c, g)
    G = cam((-74, 34, 900, 540, 800), (-60, 7, 2300, 540, 850), seg(lt, 0.2, 2.3)); earth(c, G, g, {"GUY": ORANGE})
    great_arc(c, G, NYC, GUY, seg(lt, 0.3, 1.4), 1 - seg(lt, 1.6, 2.1))
    topfade(c, 520)
    hl(c, "THE FAVOURITE", "IS FROM GUYANA", ORANGE, lt)
    label_at(c, G, GUY[0], GUY[1] - 1, "GUYANA", eout(seg(lt, 1.7, 2.1)), ICE, 34)
    panel(c, 540, 545, 760, "CATHERINE POLLARD", "SENIOR UN OFFICIAL", lt, 0.7, 50)
    panel(c, 540, 1130, 740, "FIRST WOMAN EVER", "TO LEAD THE UN, IF CHOSEN", lt, 2.4, 52, ORANGE)


def s7(c, lt, d, g):
    space(c, g); G = Globe(-60 - 90 * ease(seg(lt, 0, 2.2)), 15, 420, 540, 850); orbit(c, G, g, 0.3); earth(c, G, g, dim=0.6)
    hl(c, "THE LAST STAND IN", "LEADER WAS IN", ORANGE, lt)
    yr = int(round(lerp(2026, 1961, eout(seg(lt, 0.1, 1.5)))))
    for k in range(3):
        u = (g * 0.7 + k / 3) % 1; c.new_sub_path(); c.arc(540, 850, 200 + 190 * (1 - u), 0, 6.2832); c.set_source_rgba(*ORANGE, 0.35 * u); c.set_line_width(4); c.stroke()
    text(c, str(yr), 540, 915, 220, ICE if yr != 1961 else ORANGE, 1, GH)
    boom(c, 540, 850, seg(lt, 1.4, 2.1), 0.6)


def s8(c, lt, d, g):
    space(c, g)
    G = cam((-74, 25, 900, 540, 780), (-30, 15, 450, 540, 780), seg(lt, 0, d + 0.9)); orbit(c, G, g, 0.2); earth(c, G, g, {"USA": ORANGE}, 0.9, dim=0.75)
    chair(c, 540, 1010, 1.05, eout(seg(lt, 0.0, 0.4)), g)
    pop(c, 540, 1130, lt, 0.2, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))
    text(c, "SEND IT TO A FRIEND WHO WANTS THE JOB", 540, 1235, 26, ICE, clamp(seg(lt, 0.3, 0.6)), BODY, True, track=2)


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -24) for s in starts[1:]]
    fx += [(starts[3] + 1.0, "stomp", -26)]
    return fx


EP = {"voice": "wd_unleader_en", "lines": LINES, "tempo": 1.03, "lead": 0.2, "gap": 0.25, "tail": 0.9, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7, s8], "music": "m01_tense_cinematic.mp3", "music_vol": 0.15, "sfx": sfx,
      "keys": ("ten", "leader", "united", "nations", "193", "secretary", "general", "31", "fifteen", "security", "council", "eleven", "veto",
               "block", "two", "today", "stand", "months", "guyana", "woman", "1961")}
