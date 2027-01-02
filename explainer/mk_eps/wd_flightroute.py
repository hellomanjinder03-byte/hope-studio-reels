"""Why flights change route. Sources 2 Jan 2027: Dubai Airports via Gulf News and The National (temporary partial closure of UAE airspace,
delays and cancellations), GCAA via Gulf Business, Airways (diversions)."""
from mk_eps.wd_safe import *
LINES = ["Why do flights suddenly change route?",
         "Airspace is the sky above a country. When there is a risk, a country can close part of it.",
         "On January 2nd, part of UAE airspace closed for a short time.",
         "So some Dubai flights were delayed, cancelled, or sent another way. It is done to keep passengers safe.",
         "Flying soon? Check with your airline before you leave home.",
         "Save this, and send it to someone with a flight this week."]
wt = wtf(LINES); HOT = {"ARE": ORANGE}
ROUTES = [((-0.4, 51.5), (77.1, 28.6)), ((28.8, 41.0), (72.8, 19.1)), ((101.7, 2.7), (8.5, 50.0)), ((39.2, 21.7), (103.9, 1.3)), ((31.4, 30.1), (72.8, 19.1)), ((36.9, -1.3), (77.1, 28.6))]


def bend(c, G, lt, a=1.0, t0=0.0, p=(30, 42), q=(70, 12), mid=(47, 17)):
    """a flight that was heading straight on, then bends round"""
    pts = []
    k = ease(seg(lt, t0, t0 + 0.9))
    for j in range(61):
        u = j / 60; sx, sy = gc(p, q, u); w = math.sin(math.pi * u) ** 1.5
        mx, my = gc(p, q, 0.5); pts.append((sx + (mid[0] - mx) * w * k, sy + (mid[1] - my) * w * k))
    great_arc_plain(c, G, p, q, 0.5 * a, STEEL)
    c.set_source_rgba(*ORANGE, a); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for j, pt in enumerate(pts): (c.move_to if j == 0 else c.line_to)(*G.p(*pt)[:2])
    c.stroke()
    u = (0.25 + lt * 0.13) % 1; j = min(58, int(u * 60)); x, y, _ = G.p(*pts[j]); x2, y2, _ = G.p(*pts[j + 1]); f = u * 60 - j
    plane_top(c, lerp(x, x2, f), lerp(y, y2, f), math.atan2(y2 - y, x2 - x), 1.7, a)


def s0(c, lt, d, g):
    space(c, g); G = cam((40, 22, 560, 540, 900), (50, 26, 1150, 540, 900), seg(lt, -0.2, d))
    orbit(c, G, g, 0.2 * (1 - seg(lt, 0, 1))); earth(c, G, g, {"ARE": SKYB}, 1, lift=4)
    planes(c, G, ROUTES, lt + 2, 0.9); bend(c, G, lt, 1, 0.3)
    topfade(c, 620); hl(c, "WHY DO FLIGHTS", "CHANGE ROUTE?", ORANGE, lt + 0.7)


def dome(c, x, y, r, a, g, closed=0.0):
    """airspace: a see through dome over a map disc; part of it turns orange when closed"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(1, 0.28); c.new_sub_path(); c.arc(0, 0, r, 0, 6.2832); c.restore(); c.set_source_rgba(*hexc("#33506B"), 0.9 * a); c.fill_preserve(); c.set_source_rgba(*ICE, 0.7 * a); c.set_line_width(3); c.stroke()
    gr = cairo.LinearGradient(0, y - r, 0, y); gr.add_color_stop_rgba(0, *SKYB, 0.42 * a); gr.add_color_stop_rgba(1, *SKYB, 0.08 * a)
    c.new_sub_path(); c.arc(x, y, r, math.pi, 0); c.close_path(); c.set_source(gr); c.fill_preserve(); c.set_source_rgba(*SKY, 0.9 * a); c.set_line_width(4); c.stroke()
    for k in range(1, 4):
        c.save(); c.translate(x, y); c.scale(k / 4, 1); c.new_sub_path(); c.arc(0, 0, r, math.pi, 0); c.restore(); c.set_source_rgba(*SKY, 0.25 * a); c.set_line_width(2); c.stroke()
    if closed > 0:
        c.move_to(x, y); c.arc(x, y, r, -math.pi * 0.5, -math.pi * 0.5 + math.pi * 0.5 * closed); c.close_path()
        c.set_source_rgba(*ORANGE, (0.45 + 0.1 * math.sin(g * 5)) * a); c.fill()


def s1(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 54 + lt * 0.5, -22)
    ts, tc = wt(1, "sky", d), wt(1, "close", d); k = seg(lt, tc - 0.2, tc + 0.5)
    dome(c, 500, 1080, 350, clamp(seg(lt, 0, 0.35)), g, k)
    u = (lt * 0.3) % 1
    plane_top(c, lerp(130, 480, u), 830 - 60 * math.sin(u * 3), -0.15, 1.5, min(1, u * 8, (1 - u) * 8))
    topfade(c, 560); hl(c, "AIRSPACE", "= SKY ABOVE A COUNTRY", ORANGE, lt)
    pop(c, 690, 900, lt, tc, lambda a: badge(c, "CLOSED", 0, 0, a, ORANGE, 40))
    pop(c, 500, 1175, lt, tc + 0.3, lambda a: badge(c, "ONLY PART OF IT", 0, 0, a, ICE, 32))


def s2(c, lt, d, g):
    space(c, g); G = cam(GULFC, (54.3, 24.4, 4600, 540, 900), seg(lt, 0, 2.2)); earth(c, G, g, HOT, 1, lift=10)
    planes(c, G, [((48, 29), (56.5, 27.5)), ((58.5, 20.5), (49.5, 20.0)), ((60, 27), (57.5, 20.5))], lt + 1, 1, 0.22, 1.3)
    x, y, _ = G.p(54.6, 24.6)
    tp, tt = wt(2, "part", d), wt(2, "short", d)
    c.set_dash([18, 14], g * 20); c.new_sub_path(); c.arc(x - 10, y + 10, (235 + 6 * math.sin(g * 4)) * G.R / 4600, 0, 6.2832); c.set_source_rgba(*ICE, clamp(seg(lt, tp - 0.2, tp + 0.3))); c.set_line_width(7); c.stroke(); c.set_dash([])
    topfade(c, 560); hl(c, "PART OF UAE AIRSPACE", "CLOSED", ORANGE, lt)
    pop(c, 230, 690, lt, -0.1, lambda a: calpage(c, 0, 0, a, "JAN", "2"))
    pop(c, 540, 1165, lt, tt - 0.2, lambda a: badge(c, "FOR A SHORT TIME", 0, 0, a, ICE, 40))


def s3(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 54 + lt * 0.5, -22)
    rows = [("DELAYED", wt(3, "delayed", d)), ("CANCELLED", wt(3, "cancelled", d)), ("SENT ANOTHER WAY", wt(3, "sent", d))]; tk = wt(3, "keep", d)
    glass(c, 130, 590, 770, 400, 1, SKYB); text(c, "SOME DUBAI FLIGHTS", 170, 655, 32, ICE, 1, GH, align="l")
    c.set_source_rgba(*ORANGE, 0.5 + 0.5 * math.sin(g * 5)); c.new_sub_path(); c.arc(850, 644, 10, 0, 6.2832); c.fill()
    for i, (s, t) in enumerate(rows):
        yy = 690 + i * 96; k = seg(lt, t - 0.15, t + 0.2)
        rrect(c, 160, yy, 710, 78, 12); c.set_source_rgba(*ICE, 0.07); c.fill()
        if k > 0:
            c.save(); c.translate(515, yy + 39); c.scale(1, max(0.05, back(k))); text(c, s, 0, 17, 48, ORANGE if i < 2 else SKYB, k, GH); c.restore()
    airliner(c, 515 + 60 * math.sin(g * 0.9), 1090 + 10 * math.sin(g * 1.7), 1.2, 1, g, ORANGE)
    topfade(c, 540)
    if lt < tk - 0.3: hl(c, "WHAT HAPPENED TO", "DUBAI FLIGHTS", ORANGE, lt)
    else: hl(c, "WHY?", "TO KEEP PASSENGERS SAFE", ORANGE, lt - tk + 0.3)


def s4(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 54 + lt * 0.5, -22); tc = wt(4, "check", d); tl = wt(4, "leave", d)

    def ui(c, a):
        text(c, "FLIGHT STATUS", 0, -215, 32, ICE, a, GH)
        plane_top(c, -90 + 180 * ((g * 0.35) % 1), -150, 0, 1.2, a)
        for j, s in enumerate(("FLIGHT TIME", "ROUTE", "GATE")):
            yy = -80 + j * 105; rrect(c, -125, yy - 38, 250, 84, 16); c.set_source_rgba(*ICE, 0.1 * a); c.fill()
            text(c, s, -108, yy + 14, 26, ICE, a, BODY, True, align="l"); tick(c, 90, yy + 4, 0.7, seg(lt, tc + 0.2 + j * 0.35, tc + 0.6 + j * 0.35), a=a)
    phone_ui(c, 540, 860, 1.0, clamp(seg(lt, 0, 0.3)), g, ui)
    topfade(c, 530); hl(c, "FLYING SOON?", "CHECK YOUR AIRLINE", ORANGE, lt)
    pop(c, 540, 1185, lt, tl, lambda a: badge(c, "BEFORE YOU LEAVE HOME", 0, 0, a, ORANGE, 34))


def s5(c, lt, d, g): end_scene(c, lt, d, g, {"ARE": SKYB}, "SEND THIS TO", "SOMEONE FLYING SOON", 0.3, (50, 26, 1150, 540, 860), lambda c, G, lt, g: (planes(c, G, ROUTES, lt + 2, 0.9), bend(c, G, lt + 2, 1, 0)))


EP = dict(BASE_EP, voice="wd_flightroute_en", lines=LINES, scenes=[s0, s1, s2, s3, s4, s5],
          keys=("flights", "route?", "airspace", "sky", "close", "closed", "delayed,", "cancelled,", "safe.", "check", "airline", "save", "send"))
