"""What the UAE has officially said (2 Jan 2027). Sources: WAM 2 Jan (MoFA statement), Khaleej Times, UAE Ministry of Interior notice and
NCEMA advice via Gulf News, The National, Emirates 24|7, all 2 Jan 2027. Official statements only."""
from mk_eps.wd_safe import *
LINES = ["What has the UAE officially said about the conflict?",
         "Its foreign ministry strongly condemned the attack on the country, and called it a dangerous escalation.",
         "It says the UAE will not hesitate to protect its security and its sovereignty... its right to run its own affairs.",
         "Authorities ask everyone to trust official channels. Like NCEMA, the national emergency authority... and WAM, the state news agency.",
         "And please, do not film or share interceptions, and do not pass on rumours.",
         "Save this, and send it to someone you know in the UAE."]
wt = wtf(LINES); HOT = {"ARE": ORANGE}


def mic(c, x, y, s, a, g, lab, col=SKYB):
    c.save(); c.translate(x, y + 5 * math.sin(g * 2 + x)); c.scale(s, s)
    c.set_source_rgba(*METAL, a); rrect(c, -12, 0, 24, 190, 8); c.fill()
    c.new_sub_path(); c.arc(0, -40, 36, 0, 6.2832); c.set_source_rgba(*STEEL, a); c.fill()
    rrect(c, -46, -4, 92, 52, 10); c.set_source_rgba(*col, a); c.fill(); c.restore()


def s0(c, lt, d, g):
    space(c, g); G = cam(FAR, UAEC, seg(lt, -0.3, 2.6))
    if G.R < 900: orbit(c, G, g, 0.22)
    earth(c, G, g, HOT, 1, lift=6 + 6 * seg(lt, 0.4, 1.8))
    pin(c, G, *AUH, "", g, 1, col=ICE)
    tag_at(c, G, 54.37, 24.45, "UAE", clamp(seg(lt, 1.0, 1.4)), ICE, SPACE, 34, dy=90)
    topfade(c, 620); hl(c, "WHAT HAS THE UAE", "OFFICIALLY SAID?", ORANGE, lt + 0.7)


def s1(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 54 + lt * 0.5, -22)
    tc = wt(1, "condemned", d); te = wt(1, "dangerous", d)
    listdoc(c, 540, 830, 1.35, clamp(seg(lt, 0, 0.35)), "FOREIGN MINISTRY", rows=4, rot=-0.04 + 0.02 * math.sin(g * 1.4), hot_row=int(lt * 2) % 4, mark=0.35)
    for i, x in enumerate((230, 850)): mic(c, x, 960, 1.0, clamp(seg(lt, 0.2 + i * 0.2, 0.6 + i * 0.2)), g, "")
    stamp(c, 540, 850, 1.05, clamp(seg(lt, tc, tc + 0.2)), "CONDEMNED", seg(lt, tc, tc + 0.35))
    topfade(c, 560); hl(c, "FOREIGN MINISTRY", "CONDEMNS THE ATTACK", ORANGE, lt)
    pop(c, 540, 1165, lt, te, lambda a: badge(c, '"A DANGEROUS ESCALATION"', 0, 0, a, ICE, 34))


def s2(c, lt, d, g):
    space(c, g); G = cam(UAEC, (54.3, 24.2, 5200, 540, 940), seg(lt, 0, d))
    earth(c, G, g, HOT, 1, lift=10)
    tp = wt(2, "protect", d); ts = wt(2, "sovereignty", d); tr = wt(2, "right", d)
    rings_on(c, 540, 850, g, clamp(seg(lt, tp - 0.2, tp + 0.2)), 330, SKYB)
    pop(c, 540, 850, lt, tp - 0.2, lambda a: shield(c, 0, 0, 1.9, a, g))
    topfade(c, 560); hl(c, "THE UAE SAYS IT WILL", "PROTECT ITS SECURITY", ORANGE, lt)
    pop(c, 500, 1110, lt, ts - 0.1, lambda a: badge(c, "SOVEREIGNTY", 0, 0, a, ORANGE, 40))
    pop(c, 500, 1185, lt, tr, lambda a: badge(c, "= RUNNING ITS OWN AFFAIRS", 0, 0, a, ICE, 30))


def s3(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 54 + lt * 0.5, -22)
    tn, tw = wt(3, "ncema", d), wt(3, "wam", d)
    bob = lambda k: 6 * math.sin(g * 1.7 + k)
    pop(c, 540, 660 + bob(0), lt, 0.3, lambda a: tile(c, 0, 0, 760, 150, a, "UAE MINISTRIES", "OFFICIAL ACCOUNTS", SKYB, 50, seg(lt, 0.9, 1.4)))
    pop(c, 540, 850 + bob(1), lt, tn - 0.1, lambda a: tile(c, 0, 0, 760, 150, a, "NCEMA", "NATIONAL EMERGENCY AUTHORITY", ORANGE, 60, seg(lt, tn + 0.7, tn + 1.2)))
    pop(c, 540, 1040 + bob(2), lt, tw - 0.1, lambda a: tile(c, 0, 0, 760, 150, a, "WAM", "STATE NEWS AGENCY", ORANGE, 60, seg(lt, tw + 0.6, tw + 1.1)))
    topfade(c, 540); hl(c, "ONLY TRUST", "OFFICIAL CHANNELS", ORANGE, lt)


def s4(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 54 + lt * 0.5, -22)
    tf, tr = wt(4, "film", d), wt(4, "pass", d)

    def ui(c, a):
        # camera icon, then a forwarded message bubble
        a1 = a * (1 - seg(lt, tr - 0.3, tr)); a2 = a * seg(lt, tr - 0.2, tr + 0.2)
        rrect(c, -85, -60, 170, 120, 22); c.set_source_rgba(*ICE, a1); c.fill(); rrect(c, -35, -84, 70, 34, 10); c.fill()
        c.new_sub_path(); c.arc(0, 0, 40, 0, 6.2832); c.set_source_rgba(*DARKP, a1); c.fill()
        c.new_sub_path(); c.arc(0, 0, 24, 0, 6.2832); c.set_source_rgba(*SKYB, a1); c.fill()
        for j in range(3):
            yy = -120 + j * 90 + 6 * math.sin(g * 3 + j); rrect(c, -115, yy, 190 + 20 * (j % 2), 66, 20); c.set_source_rgba(*(SKYB if j != 1 else STEEL), a2); c.fill()
            text(c, "???", -50, yy + 46, 38, SPACE, a2, GH)
    phone_ui(c, 540, 840, 1.0, clamp(seg(lt, 0, 0.3)), g, ui)
    k = 1 + 0.03 * math.sin(g * 5)
    pop(c, 540, 840, lt, tf, lambda a: no_sign(c, 0, 0, 185 * k, a))
    topfade(c, 520)
    if lt < tr - 0.2: hl(c, "DO NOT FILM OR SHARE", "INTERCEPTIONS", ORANGE, lt)
    else: hl(c, "DO NOT PASS ON", "RUMOURS", ORANGE, lt - tr + 0.2)


def s5(c, lt, d, g): end_scene(c, lt, d, g, HOT, "SEND THIS TO", "SOMEONE IN THE UAE", 0.3, UAEC)


EP = dict(BASE_EP, voice="wd_uaesaid_en", lines=LINES, scenes=[s0, s1, s2, s3, s4, s5],
          keys=("uae", "officially", "condemned", "dangerous", "escalation.", "protect", "security", "sovereignty", "official", "ncema,", "wam,", "film", "share", "rumours.", "save", "send"))
