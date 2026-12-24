"""World Decoded (GLOBE look): why the US military tracks Santa every Christmas Eve (NORAD Tracks Santa, 71st year, 24 Dec 2026).
Sources published 24 Dec 2026: CBS News "Where is Santa right now? NORAD tracker maps his 2026 Christmas flight" (Czachor, Osborne,
6:49 AM EST), Yahoo News Australia live blog "Norad Santa tracker 2026 live" (updated 11:18 UTC), Yahoo News US "NORAD Santa Tracker 2026:
How to follow Santa Claus's sleigh" (updated 09:46 UTC); UPI "NORAD tracks Santa Claus' journey for a 71st year" (24 Dec, headline only).
Facts used (each in at least two of the 24 Dec sources): 1955 a child trying to reach Santa called a Colorado military command by mistake
after a store's newspaper ad (CBS: Sears ad; Yahoo AU: department store advert with a misprinted number); Col. Harry Shoup answered and had
staff check the radar for Santa (CBS, Yahoo US; Yahoo AU: he told the child he was Santa); the command was CONAD, NORAD replaced it in 1958
and kept the tradition (all three); 71st year (CBS, Yahoo US, UPI); more than / about 1,000 volunteers (CBS, Yahoo AU); North Warning System,
49 radar installations across Alaska and northern Canada (CBS, Yahoo AU); satellites (CBS, Yahoo AU, Yahoo US); US and Canadian fighter jets
fly with the sleigh (CBS, Yahoo AU, Yahoo US). Dropped (one source only): 440,000 calls last year, 9 languages, no tax money, route order."""
import math, random
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop, label_at
from mk_eps.wd_starship import counter, badge
from mk_eps.wd_gitmo import plane


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=340)


LINES = ["In 1955, a child dialed a wrong number... and reached the US military, asking for Santa.",
         "A store's newspaper ad printed a number for Santa... but it rang at an air defense center in Colorado.",
         "Colonel Harry Shoup answered, and told his team to check the radar, the system that spots planes, for Santa.",
         "In 1958, that center became NORAD, guarding the skies over the US and Canada. The tradition stayed.",
         "Tonight is year seventy one, with more than a thousand volunteers on the phones.",
         "They watch 49 radar stations and satellites in space... while fighter jets fly beside the sleigh.",
         "All because one call... went to the wrong place.",
         "Save this, and send it to someone who still tracks Santa."]

COS = (-104.8, 38.8)          # Colorado Springs
FAR = (-40, 25, 470, 540, 880)
NAM = (-102, 42, 1250, 540, 1060)
NAM2 = (-100, 45, 1000, 540, 1080)
ARC = (-110, 72, 900, 540, 980)     # looking down over the Arctic
RED_ = hexc("#FF4A4A"); DARKP = hexc("#1B2430"); PHONE = hexc("#2B3646"); PAPERC = hexc("#E9E4D8")


# ---------------- props ----------------
def rings_out(c, x, y, g, a, col=ORANGE, n=3, r0=60, r1=170):
    for k in range(n):
        u = (g * 1.4 + k / n) % 1
        c.new_sub_path(); c.arc(x, y, r0 + (r1 - r0) * u, -2.4, -0.7); c.set_source_rgba(*col, (1 - u) * 0.8 * a); c.set_line_width(6); c.stroke()
        c.new_sub_path(); c.arc(x, y, r0 + (r1 - r0) * u, math.pi + 0.7, math.pi + 2.4); c.stroke()


def rotary(c, x, y, s, a, ring=0.0, g=0.0, lift=0.0):
    """vintage desk phone, base centre at (x, y)"""
    if a <= 0: return
    shk = 5 * math.sin(g * 60) * ring
    c.save(); c.translate(x + shk, y); c.scale(s, s)
    c.save(); c.scale(1, 0.15); glow(c, 0, 60, 200, (0, 0, 0), 0.6 * a); c.restore()
    # base
    c.move_to(-150, 40); c.line_to(-110, -80); c.line_to(110, -80); c.line_to(150, 40); c.close_path()
    c.set_source_rgba(*PHONE, a); c.fill_preserve(); c.set_source_rgba(*ICE, 0.25 * a); c.set_line_width(3); c.stroke()
    # dial
    c.arc(0, -15, 62, 0, 6.2832); c.set_source_rgba(*ICE, 0.92 * a); c.fill()
    for k in range(10):
        an = -1.2 + k * 0.5
        c.arc(42 * math.cos(an), -15 + 42 * math.sin(an), 9, 0, 6.2832); c.set_source_rgba(*PHONE, a); c.fill()
    c.arc(0, -15, 18, 0, 6.2832); c.set_source_rgba(*ORANGE, a); c.fill()
    # handset (lifts when answered)
    c.save(); c.translate(0, -105 - 90 * lift); c.rotate(-0.35 * lift)
    rrect(c, -130, -22, 260, 36, 18); c.set_source_rgba(*PHONE, a); c.fill()
    for sx in (-1, 1):
        c.arc(sx * 120, 2, 34, 0, 6.2832); c.fill()
    c.set_source_rgba(*ICE, 0.25 * a); rrect(c, -100, -18, 200, 8, 4); c.fill()
    c.restore()
    c.restore()
    if ring > 0: rings_out(c, x, y - 120 * s, g, ring * a, ORANGE, 3, 150 * s, 330 * s)


def newspaper(c, x, y, s, a, circle=0.0, g=0.0):
    """newspaper page with an ad box CALL SANTA + number, centre at (x, y)"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(-0.05); c.scale(s, s)
    rrect(c, -190, -250, 380, 500, 6); c.set_source_rgba(*PAPERC, a); c.fill()
    text(c, "THE DAILY", 0, -195, 40, DARKP, a, GH)
    c.set_source_rgba(*DARKP, a); c.rectangle(-165, -178, 330, 4); c.fill()
    c.set_source_rgba(*DARKP, 0.28 * a)
    for row in range(14):
        c.rectangle(-165, -160 + row * 26, 140, 9); c.fill()
    # ad box
    rrect(c, -10, -150, 175, 300, 8); c.set_source_rgba(*hexc("#F6F2E8"), a); c.fill_preserve()
    c.set_source_rgba(*DARKP, a); c.set_line_width(4); c.stroke()
    text(c, "CALL", 77, -100, 34, DARKP, a, GH); text(c, "SANTA", 77, -60, 36, RED_, a, GH)
    # simple hat icon
    c.move_to(30, 30); c.line_to(77, -40); c.line_to(125, 30); c.close_path(); c.set_source_rgba(*RED_, a); c.fill()
    rrect(c, 22, 24, 110, 18, 9); c.set_source_rgba(*DARKP, 0.15 * a); c.fill()
    c.arc(77, -42, 9, 0, 6.2832); c.set_source_rgba(*ICE, a); c.fill()
    text(c, "DIAL", 77, 82, 22, DARKP, a, GH)
    for k in range(6): c.arc(32 + k * 18, 104, 5, 0, 6.2832); c.set_source_rgba(*DARKP, a); c.fill()
    if circle > 0:
        c.set_source_rgba(*ORANGE, a); c.set_line_width(7); c.new_sub_path()
        c.save(); c.translate(77, 92); c.scale(1.2, 0.55); c.arc(0, 0, 80, -1.6, -1.6 + 6.4 * eout(circle)); c.restore(); c.stroke()
    c.restore()


def command(c, x, y, s, a, g, lit=0.0):
    """low military building with a radar dome, base at (x, y)"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, -120, 280, SKY, 0.15 * a)
    rrect(c, -200, -150, 400, 150, 8); c.set_source_rgba(*hexc("#5B6B80"), a); c.fill()
    rrect(c, -200, -160, 400, 20, 6); c.set_source_rgba(*hexc("#8796A8"), a); c.fill()
    for k in range(6):
        on = 0.35 + 0.65 * lit * (0.5 + 0.5 * math.sin(g * 5 + k * 1.3))
        rrect(c, -170 + k * 58, -110, 36, 40, 4); c.set_source_rgba(*lerp3(DARKP, hexc("#FFD9A0"), on), a); c.fill()
    # dome + mast
    c.arc(120, -160, 60, math.pi, 0); c.set_source_rgba(*ICE, a); c.fill()
    c.set_source_rgba(*ICE, a); c.set_line_width(6); c.move_to(-120, -160); c.line_to(-120, -260); c.stroke()
    an = g * 3
    c.save(); c.translate(-120, -260); c.scale(math.cos(an), 1)
    c.move_to(-40, -10); c.curve_to(-20, 20, 20, 20, 40, -10); c.set_line_width(8); c.stroke(); c.restore()
    c.restore()


def radar(c, x, y, r, a, g, blip=0.0, lab=""):
    """round radar scope with sweeping beam; blip appears near the top"""
    if a <= 0: return
    glow(c, x, y, r * 1.3, hexc("#3EE08F"), 0.12 * a)
    c.arc(x, y, r, 0, 6.2832); c.set_source_rgba(*hexc("#06140E"), a); c.fill_preserve()
    c.set_source_rgba(*hexc("#3EE08F"), 0.9 * a); c.set_line_width(5); c.stroke()
    c.set_line_width(2)
    for k in (0.33, 0.66):
        c.new_sub_path(); c.arc(x, y, r * k, 0, 6.2832); c.set_source_rgba(*hexc("#3EE08F"), 0.35 * a); c.stroke()
    c.move_to(x - r, y); c.line_to(x + r, y); c.move_to(x, y - r); c.line_to(x, y + r); c.stroke()
    an = g * 2.2
    for k in range(18):
        aa = an - k * 0.035
        c.move_to(x, y); c.line_to(x + r * math.cos(aa), y + r * math.sin(aa)); c.set_source_rgba(*hexc("#3EE08F"), (1 - k / 18) * 0.5 * a); c.set_line_width(5); c.stroke()
    if blip > 0:
        bx, by = x + r * 0.3, y - r * 0.6
        pul = 0.6 + 0.4 * math.sin(g * 8)
        glow(c, bx, by, 40, ORANGE, blip * a * pul); c.arc(bx, by, 10, 0, 6.2832); c.set_source_rgba(*ORANGE, blip * a); c.fill()
        if lab: text(c, lab, bx + 20, by - 26, 30, ORANGE, blip * a, GH)


def sleigh(c, x, y, s, a, g=0.0, ang=0.0, trail=True):
    """small glowing sleigh with one reindeer, facing right"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    if trail:
        for k in range(10):
            c.arc(-70 - k * 22, 18 + 3 * math.sin(g * 5 + k), 7 - 0.5 * k, 0, 6.2832); c.set_source_rgba(*hexc("#FFD9A0"), a * (0.8 - k * 0.07)); c.fill()
    glow(c, 0, 0, 120, ORANGE, 0.25 * a)
    # sleigh body + runner
    c.move_to(-60, -10); c.line_to(-60, -40); c.curve_to(-40, -30, 10, -30, 20, -10); c.line_to(20, 12); c.line_to(-60, 12); c.close_path()
    c.set_source_rgba(*RED_, a); c.fill()
    c.set_source_rgba(*ICE, a); c.set_line_width(4); c.move_to(-70, 24); c.line_to(25, 24); c.curve_to(40, 24, 42, 10, 32, 6); c.stroke()
    c.arc(-35, -44, 13, 0, 6.2832); c.set_source_rgba(*RED_, a); c.fill()   # rider
    c.arc(-35, -60, 9, 0, 6.2832); c.set_source_rgba(*ICE, a); c.fill()
    # reins + reindeer
    c.set_source_rgba(*ICE, 0.6 * a); c.set_line_width(2); c.move_to(18, -8); c.line_to(70, -14); c.stroke()
    leg = 8 * math.sin(g * 10)
    c.set_source_rgba(*hexc("#B88A5A"), a); rrect(c, 60, -26, 56, 22, 11); c.fill()
    c.arc(122, -34, 10, 0, 6.2832); c.fill()
    c.set_line_width(4)
    for lx, ph in ((66, 1), (78, -1), (100, 1), (110, -1)):
        c.move_to(lx, -6); c.line_to(lx + ph * leg, 14); c.stroke()
    c.move_to(120, -42); c.line_to(114, -60); c.move_to(116, -52); c.line_to(106, -56); c.move_to(126, -42); c.line_to(132, -60); c.stroke()
    c.arc(130, -32, 4, 0, 6.2832); c.set_source_rgba(*RED_, a); c.fill()
    c.restore()


def satellite(c, x, y, s, a, ang=0.0):
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    rrect(c, -16, -16, 32, 32, 4); c.set_source_rgba(*ICE, a); c.fill()
    for sx in (-1, 1):
        c.rectangle(sx * 22 - (36 if sx < 0 else 0), -12, 36, 24); c.set_source_rgba(*SKY, a); c.fill()
        c.set_source_rgba(*SPACE, 0.6 * a); c.set_line_width(1.5)
        for k in range(1, 3): c.move_to(sx * 22 - (36 if sx < 0 else 0) + k * 12, -12); c.rel_line_to(0, 24); c.stroke()
    c.restore()


def headset_person(c, x, y, s, a, g, i):
    """volunteer at a desk with a headset, waist up, base at (x, y)"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    bob = 3 * math.sin(g * 3 + i)
    rrect(c, -55, -110 + bob, 110, 120, 40); c.set_source_rgba(*(ORANGE if i % 2 == 0 else STEEL), a); c.fill()
    c.arc(0, -150 + bob, 34, 0, 6.2832); c.set_source_rgba(*hexc("#E8C4A0") if i % 3 else hexc("#A8754E"), a); c.fill()
    c.set_source_rgba(*SPACE, a); c.set_line_width(6); c.new_sub_path(); c.arc(0, -152 + bob, 40, math.pi * 1.05, math.pi * 1.95); c.stroke()
    c.arc(-38, -150 + bob, 9, 0, 6.2832); c.fill()
    c.set_line_width(3); c.move_to(-38, -142 + bob); c.curve_to(-30, -120, -10, -120, 4, -125 + bob); c.stroke()
    rrect(c, -90, 0, 180, 20, 6); c.set_source_rgba(*hexc("#3A4A60"), a); c.fill()
    # speech blink
    if (g * 1.7 + i * 0.37) % 1 < 0.5:
        rrect(c, 30, -230 + bob, 54, 34, 12); c.set_source_rgba(*ICE, 0.9 * a); c.fill()
        for k in range(3): c.arc(44 + k * 13, -213 + bob, 3.5, 0, 6.2832); c.set_source_rgba(*SPACE, a); c.fill()
    c.restore()


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, NAM, seg(lt, 0.0, 3.0))
    orbit(c, G, g, 0.22 * (1 - seg(lt, 1.8, 2.8)))
    earth(c, G, g, {"USA": ORANGE}, 1)
    pin(c, G, *COS, "COLORADO", g, eout(seg(lt, 2.4, 2.9)), side=-1, dy=-150)
    # a sleigh circles the planet from frame 1
    an = 1.9 + lt * 0.9
    sx = G.cx + G.R * 1.15 * math.cos(an); sy = G.cy - G.R * 0.75 * math.sin(an) * 0.6 - G.R * 0.2
    if 60 < sx < 920: sleigh(c, sx, sy, 0.7, 1 - seg(lt, 2.2, 2.8), g, -0.15)
    topfade(c, 600)
    hl(c, "A WRONG NUMBER", "CALLED THE MILITARY", ORANGE, lt + 0.7)
    pop(c, 300, 1110, lt, 0.9, lambda a: (glass(c, -190, -120, 380, 240, a), rotary(c, 0, 80, 0.5, a, 1.0, g)))
    pop(c, 760, 1110, lt, 1.6, lambda a: counter(c, 0, 0, "THE YEAR", 1955, a, ICE, w=320))
    pop(c, 540, 590, lt, 3.6, lambda a: (rrect(c, -210, -30, 420, 60, 30), c.set_source_rgba(*ICE, a), c.fill(), text(c, "ASKING FOR SANTA", 0, 11, 28, SPACE, a, GH)))


def s1(c, lt, d, g):
    space(c, g); horizon(c, g, 0.55, -105 + lt, -40)
    ka = clamp(seg(lt, 0.1, 0.5)); slide = eout(seg(lt, 0.0, 0.7))
    newspaper(c, lerp(-150, 270, slide), 860, 0.95, ka, seg(lt, 1.2, 2.0), g)
    kb = clamp(seg(lt, 2.6, 3.0))
    command(c, 740, 1130, 0.9, kb, g, seg(lt, 3.8, 4.4))
    # phone line travels from the ad to the building
    if lt > 2.0:
        u = eout(seg(lt, 2.0, 3.8)); x0, y0, x1, y1, cxp, cyp = 350, 950, 760, 960, 560, 700
        c.set_source_rgba(*ORANGE, 0.95); c.set_line_width(6); c.set_dash([16, 10], -g * 60)
        pts = [((1 - t) ** 2 * x0 + 2 * (1 - t) * t * cxp + t * t * x1, (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cyp + t * t * y1) for t in [i / 40 * u for i in range(41)]]
        for i, (px, py) in enumerate(pts): (c.move_to if i == 0 else c.line_to)(px, py)
        c.stroke(); c.set_dash([]); px, py = pts[-1]; glow(c, px, py, 40, ORANGE, 0.9)
    if lt > 3.8: rings_out(c, 740, 900, g, clamp(seg(lt, 3.8, 4.2)), ORANGE, 3, 80, 200)
    topfade(c, 470)
    hl(c, "THE AD'S NUMBER", "RANG THE MILITARY", ORANGE, lt)
    pop(c, 740, 1190, lt, 3.6, lambda a: badge(c, "COLORADO", 0, 0, a))
    pop(c, 740, 620, lt, 4.2, lambda a: (rrect(c, -200, -30, 400, 60, 30), c.set_source_rgba(*ICE, a), c.fill(),
                                         text(c, "AIR DEFENSE CENTER", 0, 11, 26, SPACE, a, GH)))


def s2(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, -100 + lt, -40)
    ka = clamp(seg(lt, 0.1, 0.5))
    person(c, 260, 1200, 0.85, {"top": hexc("#4C5A3C"), "smile": 0.5 * seg(lt, 1.0, 1.6), "phone": True}, a=ka, rim=ORANGE)
    if lt < 1.0: rings_out(c, 260, 820, g, ka, ORANGE, 3, 80, 200)
    kb = clamp(seg(lt, 1.6, 2.0))
    radar(c, 720, 880, 190, kb, g, clamp(seg(lt, 3.6, 4.0)), "SANTA?")
    topfade(c, 470)
    hl(c, "HE CHECKED", "THE RADAR", ORANGE, lt)
    pop(c, 260, 600, lt, 0.6, lambda a: (rrect(c, -200, -30, 400, 60, 30), c.set_source_rgba(*ICE, a), c.fill(),
                                         text(c, "COL. HARRY SHOUP", 0, 11, 26, SPACE, a, GH)))
    pop(c, 720, 1145, lt, 2.6, lambda a: (rrect(c, -190, -30, 380, 60, 30), c.set_source_rgba(*ORANGE, a), c.fill(),
                                          text(c, "SPOTS PLANES", 0, 11, 28, SPACE, a, GH)))


def s3(c, lt, d, g):
    space(c, g)
    G = cam(NAM, NAM2, seg(lt, 0, d))
    can = eout(seg(lt, 2.4, 3.2))
    earth(c, G, g, {"USA": ORANGE, "CAN": lerp3(hexc("#3D5A4C"), ORANGE, can)}, 1, lift=8)
    label_at(c, G, -100, 39, "USA", eout(seg(lt, 0.6, 1.0)) * (1 - seg(lt, 4.3, 4.6)), SPACE, 40)
    label_at(c, G, -105, 58, "CANADA", eout(seg(lt, 2.6, 3.0)), SPACE, 40)
    pin(c, G, *COS, "NORAD", g, eout(seg(lt, 1.2, 1.6)) * (1 - 0.8 * seg(lt, 4.3, 4.6)), side=1, dy=-110)
    # a shield dome rises over the continent
    if lt > 3.2:
        k = eout(seg(lt, 3.2, 4.4)); x, y, _ = G.p(-100, 47)
        c.save(); c.translate(x, y + 120); c.scale(1, 0.75)
        c.new_sub_path(); c.arc(0, 0, 470 * k, math.pi, 2 * math.pi); c.set_source_rgba(*SKY, 0.10 * k); c.fill_preserve()
        c.set_source_rgba(*SKY, 0.7 * k); c.set_line_width(4); c.stroke(); c.restore()
        for j in range(3):
            u = (g * 0.6 + j / 3) % 1; c.save(); c.translate(x, y + 120); c.scale(1, 0.75)
            c.new_sub_path(); c.arc(0, 0, 470 * k * u, math.pi, 2 * math.pi); c.set_source_rgba(*SKY, 0.25 * (1 - u) * k); c.set_line_width(2); c.stroke(); c.restore()
    topfade(c, 640)
    hl(c, "1958: NORAD", "GUARDS THE SKIES", ORANGE, lt)
    yr = 1955 + int(3 * eout(seg(lt, 0.2, 1.2)))
    pop(c, 300, 1120, lt, 0.2, lambda a: counter(c, 0, 0, "YEAR", yr, a, ORANGE))
    pop(c, 740, 1120, lt, 4.6, lambda a: stat(c, 0, 0, "KEPT IT", "THE SANTA TRADITION", a, ICE, 380, 160, 64))


def s4(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, -98 + lt, -40)
    topfade(c, 470)
    hl(c, "TONIGHT", "YEAR 71", ORANGE, lt)
    yrs = 1 + int(70 * eout(seg(lt, 0.2, 1.6)))
    pop(c, 300, 640, lt, 0.2, lambda a: counter(c, 0, 0, "YEARS TRACKING", yrs, a, ORANGE, w=340))
    vol = int(1000 * eout(seg(lt, 1.6, 3.4)))
    pop(c, 740, 640, lt, 1.6, lambda a: counter(c, 0, 0, "VOLUNTEERS", f"{vol:,}+" if vol >= 1000 else f"{vol:,}", a, ICE, w=340))
    for i in range(5):
        k = clamp(seg(lt, 1.8 + i * 0.25, 2.2 + i * 0.25))
        headset_person(c, 150 + i * 175, 1150 + 30 * (1 - eout(k)), 0.95, k, g, i)


def s5(c, lt, d, g):
    space(c, g)
    G = cam((-100, 55, 700, 540, 900), ARC, seg(lt, 0, 1.6))
    earth(c, G, g, {"USA": ORANGE, "CAN": ORANGE}, 0.9, lift=6, dim=0.9)
    # 49 radar dots across Alaska and northern Canada
    n = int(49 * eout(seg(lt, 0.4, 2.4)))
    for k in range(n):
        lo = -160 + k * (100 / 48); la = 68.5 + 1.5 * math.sin(k * 0.9)
        x, y, z = G.p(lo, la)
        if z > 0:
            glow(c, x, y, 18, hexc("#3EE08F"), 0.7); c.arc(x, y, 4, 0, 6.2832); c.set_source_rgba(*ICE, 1); c.fill()
    # satellite on a ring
    if lt > 1.6:
        sa = clamp(seg(lt, 1.6, 2.0)); an = -0.6 + lt * 0.5
        sx, sy = G.cx + G.R * 1.08 * math.cos(an), G.cy - G.R * 0.55 + 120 * math.sin(an * 2)
        if 70 < sx < 900: satellite(c, sx, max(560, sy), 1.3, sa, an)
    # sleigh + 2 jets cross the frame
    if lt > 2.6:
        u = seg(lt, 2.6, d + 0.3); x = lerp(120, 860, u); y = lerp(1060, 760, u)
        sleigh(c, x, y, 1.0, clamp(seg(lt, 2.6, 2.9)), g, -0.38)
        for dx, dy in ((-60, -110), (-60, 110)):
            plane(c, x + dx * math.cos(-0.38) - dy * math.sin(-0.38) - 40, y + dx * math.sin(-0.38) + dy * math.cos(-0.38), -0.38, 0.8, clamp(seg(lt, 3.0, 3.4)))
    topfade(c, 520)
    hl(c, "49 RADARS", "SATELLITES + JETS", ORANGE, lt)
    pop(c, 280, 1150, lt, 0.4, lambda a: counter(c, 0, 0, "RADAR STATIONS", max(1, n), a, hexc("#3EE08F"), w=320))


def s6(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, -100 + lt, -40)
    topfade(c, 470)
    hl(c, "ONE WRONG CALL", "71 YEARS LATER", ORANGE, lt)
    rotary(c, 540, 1000, 0.95, clamp(seg(lt, 0.0, 0.3)), 1.0, g)
    pop(c, 540, 1160, lt, 1.0, lambda a: badge(c, "STILL RINGING", 0, 0, a))


def s7(c, lt, d, g):
    space(c, g)
    G = cam((-100, 40, 900, 540, 1120), (-60, 30, 400, 540, 880), seg(lt, 0, 2.2)); orbit(c, G, g, 0.25 * seg(lt, 1.0, 2.0))
    earth(c, G, g, {"USA": ORANGE, "CAN": ORANGE}, 1, dim=.85)
    an = 2.4 - lt * 1.1
    sx = G.cx + G.R * 1.25 * math.cos(an); sy = G.cy - G.R * 0.35 * math.sin(an) - 40
    if 60 < sx < 920: sleigh(c, sx, sy, 0.6, seg(lt, 0.6, 1.2), g, 0.1)
    topfade(c, 620)
    hl(c, "STILL TRACKING", "SANTA", ORANGE, lt)
    pop(c, 540, 1110, lt, 0.8, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))
    text(c, "SEND IT TO SOMEONE", 540, 1215, 28, ICE, clamp(seg(lt, 1.2, 1.5)), BODY, True, track=2)
    text(c, "WHO STILL TRACKS SANTA", 540, 1255, 28, ICE, clamp(seg(lt, 1.2, 1.5)), BODY, True, track=2)


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -24) for s in starts[1:]]
    fx += [(starts[1] + 3.8, "register", -32), (starts[2] + 3.6, "coin", -30), (starts[3] + 3.2, "stomp", -31),
           (starts[5] + 2.7, "whoosh", -27), (starts[6] + 1.0, "coin", -32), (starts[7] + 0.8, "chest", -28)]
    return fx


EP = {"voice": "wd_santa_en", "lines": LINES, "tempo": 1.06, "lead": 0.2, "gap": 0.2, "tail": 0.9, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m05_ambient_piano.mp3", "music_vol": 0.14, "sfx": sfx,
      "keys": ("1955", "wrong", "number", "military", "santa", "newspaper", "ad", "defense", "colorado", "harry", "shoup", "radar",
               "planes", "norad", "us", "canada", "tradition", "tonight", "seventy", "one", "thousand", "volunteers", "49", "satellites",
               "jets", "sleigh", "call", "save", "tracks")}
