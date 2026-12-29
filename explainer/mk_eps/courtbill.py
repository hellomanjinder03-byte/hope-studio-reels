"""NEWS 29 Dec 2026: US federal appeals court rules Moderna does not owe Arbutus and Genevant the extra $1.3 billion from their March 2026
COVID vaccine patent settlement ($950M agreed, plus $1.3B only if Moderna's government contractor argument failed). Court: Federal Circuit,
law shielding government contractors (section 1498). Moderna closed up 6.9% at $251 (Reuters), about 7% (Yahoo Finance);
Arbutus fell 18.2% to $3.145 at the close (Reuters), down 24% midday (Yahoo quote, Everhint). Company names in plain type, no logos, no real people."""
import math, random
from mk import *

LINES = ["One court ruling just decided who keeps 1.3 billion dollars. One stock jumped... the other crashed.",
         "Moderna made vaccines for the US government. A smaller company, Arbutus, said Moderna used its patented technology.",
         "In March, they settled. 950 million dollars, plus 1.3 billion more if Moderna lost one last fight in court.",
         "Moderna's defense: a US law protects companies that make things for the government.",
         "On Tuesday, the appeals court agreed. The extra 1.3 billion is gone.",
         "Moderna jumped about 7 percent. Arbutus fell 18 percent in one day.",
         "A share price is a bet on future money. This one ruling moved 1.3 billion dollars of it.",
         "Would you own a stock that's waiting on a judge? Comment YES or NO."]

WOOD, WOOD2 = hexc("#4A3426"), hexc("#2A1D15")


def cam(c, lt, d, z0=1.0, z1=1.07, cx=540, cy=900):
    k = ease(lt / max(d, 0.1)); z = lerp(z0, z1, k); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)


def courtroom(c, g, dim=1.0):
    vgrad(c, 0, 0, W, H, hexc("#16141C"), BASE)
    window(c, 250, 300, 580, 620, g, 0.5 * dim)
    for x in (130, 950):        # columns
        vgrad(c, x - 45, 240, 90, 1050, lerp3(PAPER, BASE, 0.78), lerp3(PAPER, BASE, 0.9), dim, dim)
        c.set_source_rgba(*BASE, 0.25 * dim)
        for k in (-20, 0, 20): c.rectangle(x + k - 3, 260, 6, 1010); c.fill()
    vgrad(c, 0, 1000, W, 290, WOOD, WOOD2, dim, dim)            # wood panelling
    c.set_source_rgba(*GOLD, 0.25 * dim); c.rectangle(0, 1000, W, 4); c.fill()
    for i in range(8):
        rrect(c, 20 + i * 135, 1040, 110, 210, 8); c.set_source_rgba(*BASE, 0.18 * dim); c.set_line_width(3); c.stroke()
    floor(c, 1290)


def gavel(c, x, y, ang, s=1.0, a=1.0):
    """gavel pivoting at the end of its handle (x, y); ang 0 = head down on the block"""
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(ang)
    rrect(c, -14, -230, 28, 230, 10); c.set_source_rgba(*hexc("#6B4A32"), a); c.fill()
    c.save(); c.translate(0, -250)
    rrect(c, -95, -45, 190, 90, 22); c.set_source_rgba(*hexc("#7A5438"), a); c.fill()
    for sx in (-95, 77): rrect(c, sx, -50, 18, 100, 6); c.set_source_rgba(*GOLD, a); c.fill()
    c.restore(); c.restore()


def block(c, x, y, a=1.0):
    c.save(); c.translate(x, y); c.scale(1, 0.3); c.arc(0, 0, 110, 0, 6.2832); c.set_source_rgba(*hexc("#5A3E2B"), a); c.fill(); c.restore()
    rrect(c, x - 110, y - 4, 220, 34, 10); c.set_source_rgba(*hexc("#3E2A1D"), a); c.fill()


def cash(c, x, y, s=1.0, a=1.0, label="$1.3B"):
    """a stack of cash bundles with a gold label"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for r in range(4):
        for q in range(3 - (r % 2)):
            bx = -150 + q * 104 + (52 if r % 2 else 0); by = -40 - r * 42
            rrect(c, bx, by, 100, 40, 6); c.set_source_rgba(*hexc("#7FA86A"), a); c.fill()
            c.set_source_rgba(*PAPER, 0.85 * a); c.rectangle(bx + 40, by, 20, 40); c.fill()
            c.set_source_rgba(*hexc("#3E5E34"), a); c.set_line_width(2); rrect(c, bx, by, 100, 40, 6); c.stroke()
    if label:
        rrect(c, -110, -260, 220, 70, 16); c.set_source_rgba(*NIGHT, 0.95 * a); c.fill_preserve(); c.set_source_rgba(*GOLD, a); c.set_line_width(3); c.stroke()
        text(c, label, 0, -208, 52, GOLD, a)
    c.restore()


def balance(c, px, py, tilt, a=1.0, L=330, hang=200, left="MODERNA", right="ARBUTUS", load=None, load_u=0.5, load_label="$1.3B"):
    """balance scale: pivot (px, py), beam tilt (positive = left side down); load sits on the beam at u (0 left pan .. 1 right pan)"""
    c.set_source_rgba(*BRONZE, a); c.rectangle(px - 10, py, 20, 1180 - py); c.fill()
    rrect(c, px - 120, 1170, 240, 30, 10); c.fill()
    lx, ly = px - L * math.cos(tilt), py + L * math.sin(tilt)
    rx, ry = px + L * math.cos(tilt), py - L * math.sin(tilt)
    c.set_source_rgba(*GOLD, a); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(lx, ly); c.line_to(rx, ry); c.stroke()
    c.arc(px, py, 22, 0, 6.2832); c.fill()
    pans = []
    for (x, y, nm) in ((lx, ly, left), (rx, ry, right)):
        c.set_source_rgba(*PAPER, 0.5 * a); c.set_line_width(3)
        c.move_to(x, y); c.line_to(x - 100, y + hang); c.stroke(); c.move_to(x, y); c.line_to(x + 100, y + hang); c.stroke()
        c.move_to(x - 120, y + hang); c.curve_to(x - 90, y + hang + 50, x + 90, y + hang + 50, x + 120, y + hang); c.close_path()
        c.set_source_rgba(*BRONZE, a); c.fill()
        text(c, nm, x, y + hang + 100, 34, PAPER, a, BODY, True, track=2)
        pans.append((x, y + hang))
    if load is not None:
        x = lerp(pans[0][0], pans[1][0], load_u); y = lerp(pans[0][1], pans[1][1], load_u)
        cash(c, x, y, 0.55, a, load_label)
    return pans


def bigcard(c, x, y, big, sub, col, lt, t0, w=380, h=180, size=88):
    if lt < t0: return
    k = back(seg(lt, t0, t0 + 0.4)); a = clamp(seg(lt, t0, t0 + 0.25))
    c.save(); c.translate(x, y); c.scale(max(k, 0.02), max(k, 0.02)); card(c, -w / 2, -h / 2, w, h, big, sub, col, a, size); c.restore()


def updown(c, x, y, up, s=1.0, a=1.0, col=LIME):
    c.save(); c.translate(x, y); c.scale(s, s if up else -s)
    c.move_to(0, -24); c.line_to(22, 14); c.line_to(-22, 14); c.close_path(); c.set_source_rgba(*col, a); c.fill(); c.restore()


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: gavel slams (0.45) -> $1.3B drops onto a balance (1.0) -> it slides to MODERNA (2.2) -> UP 7% (3.7) -> DOWN 18% (4.9)
    t_up, t_dn = d * 0.62, d * 0.83
    z = punch(lt, (0.45, 1.05, t_up, t_dn), 0.06); sx, sy = shake(lt, 0.45, 0.85, 14); sx2, sy2 = shake(lt, t_dn, t_dn + 0.4, 12)
    c.save(); apply_punch(c, z, 540, 900, sx + sx2, sy + sy2)
    c.save(); cam(c, lt, d, 1.0, 1.07, 540, 900)
    courtroom(c, g)
    spotlight(c, 540, 0, 1290, 160, 700, g, 0.2)
    c.restore()
    slide = ease(seg(lt, 2.0, 3.3))
    tilt = 0.03 * math.sin(lt * 9) * (1 - clamp(seg(lt, 1.0, 2.0))) * clamp(seg(lt, 1.0, 1.1)) + 0.28 * slide
    drop = eout(seg(lt, 0.8, 1.05))
    if lt < 0.8:
        balance(c, 540, 600, 0.0)
    else:
        pans = balance(c, 540, 600, tilt, load=None)
        x = lerp(540, pans[0][0], slide); y0 = lerp(250, 580, drop) if slide == 0 else lerp(580, pans[0][1], slide)
        cash(c, x, y0, 0.6)
    # gavel
    if lt < 1.0:
        ang = -1.0 + 1.0 * ease(seg(lt, 0.1, 0.45)) if lt < 0.45 else -0.25 * math.sin(math.pi * seg(lt, 0.45, 0.8))
        a = clamp((1.0 - lt) / 0.2)
        block(c, 690, 1140, a); gavel(c, 420, 1150, 1.35 + ang, 1.1, a)
        rings(c, 690, 1120, lt, 0.45, 0.95, GOLD)
    c.restore()
    burst(c, lt, 1.05, 540, 560, 16, 3, "bill", spread=700, up=1100)
    headline(c, "ONE RULING", "$1.3 BILLION", GOLD, lt)
    bigcard(c, 300, 1000, "UP 7%", "MODERNA", LIME, lt, t_up)
    bigcard(c, 755, 1000, "DOWN 18%", "ARBUTUS", RED, lt, t_dn, w=350, size=76)
    flash(c, lt, 0.45, PAPER, 0.3); flash(c, lt, t_dn, RED, 0.2)


def building(c, x, y, w, h, name, a=1.0, g=0, col=NAVY):
    vgrad(c, x, y, w, h, lerp3(col, PAPER, 0.08), lerp3(col, BASE, 0.4), a, a)
    c.set_source_rgba(*PAPER, 0.18 * a); c.set_line_width(2); c.rectangle(x, y, w, h); c.stroke()
    for r in range(int((h - 120) // 70)):
        for q in range(int((w - 30) // 70)):
            on = math.sin(g * 1.3 + r * 3 + q * 7) > -0.6
            c.set_source_rgba(*(GOLD if on else NIGHT), (0.55 if on else 0.8) * a); c.rectangle(x + 24 + q * 70, y + 90 + r * 70, 40, 38); c.fill()
    rrect(c, x + w / 2 - 50, y + h - 110, 100, 110, 8); c.set_source_rgba(*BASE, a); c.fill()
    rrect(c, x + 14, y + 18, w - 28, 54, 10); c.set_source_rgba(*BASE, 0.85 * a); c.fill()
    text(c, name, x + w / 2, y + 58, 38, PAPER, a, BODY, True, track=2)


def vial(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -12, -50, 24, 60, 6); c.set_source_rgba(*PAPER, 0.85 * a); c.fill()
    c.set_source_rgba(*hexc("#8FA6D8"), a); c.rectangle(-10, -20, 20, 28); c.fill()
    rrect(c, -14, -62, 28, 14, 4); c.set_source_rgba(*RED, a); c.fill(); c.restore()


def patent(c, x, y, s=1.0, rot=0.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -90, -120, 180, 240, 10); c.set_source_rgba(*PAPER, a); c.fill()
    text(c, "PATENT", 0, -70, 34, BASE, a)
    c.set_source_rgba(*SAGE, a)
    for k in range(5): c.rectangle(-60, -40 + k * 24, 120 - (k % 2) * 30, 8); c.fill()
    c.arc(50, 90, 22, 0, 6.2832); c.set_source_rgba(*RED, a); c.fill()
    c.restore()


def s1(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 950)
    vgrad(c, 0, 0, W, H, hexc("#0B1226"), BASE)
    city(c, 0, 560, W, 460, g, 0.45)
    floor(c, 1180)
    ka = eout(seg(lt, 0.0, 0.4))
    building(c, 90, 600 + 40 * (1 - ka), 440, 580, "MODERNA", ka, g)
    # conveyor of vials into a government crate
    c.set_source_rgba(*SAGE, 0.5); c.rectangle(60, 1168, 700, 10); c.fill()
    for i in range(10):
        x = 120 + ((g * 110 + i * 70) % 620)
        if x < 700: vial(c, x, 1160, 0.9)
    rrect(c, 640, 1060, 260, 120, 10); c.set_source_rgba(*hexc("#6B4A32"), 1); c.fill()
    text(c, "US GOVERNMENT", 770, 1132, 26, PAPER, 1, BODY, True, track=1)
    ta = d * 0.42
    if lt > ta:
        k = back(seg(lt, ta, ta + 0.45)); a = clamp(seg(lt, ta, ta + 0.3))
        c.save(); c.translate(810, 1040); c.scale(max(k, 0.02), max(k, 0.02)); c.translate(-810, -1040)
        building(c, 690, 700, 230, 340, "ARBUTUS", a, g + 3, hexc("#3A2A44")); c.restore()
        u = ease(seg(lt, ta + 0.7, ta + 1.8))
        patent(c, lerp(805, 600, u), lerp(620, 560, u) - 40 * math.sin(math.pi * u), 0.75, -0.2 * u + 0.05 * math.sin(g * 3), a)
        if u > 0.9:
            c.set_source_rgba(*RED, 0.9); c.set_line_width(5); c.set_dash([16, 12], -g * 40)
            c.move_to(560, 600); c.curve_to(420, 760, 340, 900, 310, 1100); c.stroke(); c.set_dash([])
            text(c, "OURS?", 470, 760, 52, RED, clamp(seg(lt, ta + 1.8, ta + 2.1)))
    c.restore()
    tag(c, "VACCINES FOR THE US GOVERNMENT" if lt < ta else "PATENT = YOU OWN AN IDEA", 540, 330, PAPER)


def contract(c, x, y, a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.save(); c.translate(8, 12); rrect(c, -330, -330, 660, 660, 16); c.set_source_rgba(0, 0, 0, 0.35 * a); c.fill(); c.restore()
    rrect(c, -330, -330, 660, 660, 16); c.set_source_rgba(*PAPER, a); c.fill()
    text(c, "SETTLEMENT", 0, -250, 56, BASE, a)
    text(c, "MARCH 2026", 0, -205, 26, BRONZE, a, BODY, True, track=3)
    c.set_source_rgba(*SAGE, 0.5 * a)
    for k in range(3): c.rectangle(-260, -170 + k * 26, 520 - k * 60, 8); c.fill()
    c.restore()


def s2(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 900); courtroom(c, g, 0.45); c.restore()
    c.set_source_rgba(*BASE, 0.5); c.paint()
    k = eout(seg(lt, 0.0, 0.45))
    contract(c, 540, 780 + 200 * (1 - k), k, 0.02 * math.sin(g * 1.2))
    # line 1: $950M
    t1, t2, t3 = d * 0.2, d * 0.42, d * 0.66
    if lt > t1:
        kk = back(seg(lt, t1, t1 + 0.4)); a = clamp(seg(lt, t1, t1 + 0.25))
        c.save(); c.translate(540, 730); c.scale(max(kk, 0.02), max(kk, 0.02))
        text(c, "$950 MILLION", 0, 0, 84, BASE, a); text(c, "AGREED", 0, 44, 26, BRONZE, a, BODY, True, track=3); c.restore()
    if lt > t2:
        kk = back(seg(lt, t2, t2 + 0.4)); a = clamp(seg(lt, t2, t2 + 0.25))
        c.save(); c.translate(540, 900); c.scale(max(kk, 0.02), max(kk, 0.02))
        rrect(c, -290, -70, 580, 150, 18); c.set_source_rgba(*NIGHT, a); c.fill()
        text(c, "+ $1.3 BILLION", 0, 30, 84, GOLD, a); c.restore()
        # padlock
        lk = eout(seg(lt, t3, t3 + 0.3)); bob = 6 * math.sin(g * 4)
        c.save(); c.translate(840, 860 + bob); c.scale(max(lk, 0.02), max(lk, 0.02))
        c.set_source_rgba(*PAPER, 1); c.set_line_width(12); c.new_sub_path(); c.arc(0, -20, 34, math.pi, 0); c.stroke()
        rrect(c, -50, -20, 100, 80, 12); c.set_source_rgba(*GOLD, 1); c.fill(); c.arc(0, 15, 10, 0, 6.2832); c.set_source_rgba(*BASE, 1); c.fill()
        c.restore()
    if lt > t3:
        kk = eout(seg(lt, t3, t3 + 0.35))
        text(c, "ONLY IF MODERNA LOSES", 540, 1040 + 20 * (1 - kk), 44, RED, kk)
        text(c, "ONE LAST COURT FIGHT", 540, 1092 + 20 * (1 - kk), 44, RED, kk)
    tag(c, "THEY SETTLE", 540, 300, PAPER)


def shield(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, 0, 260, LIME, 0.12 * a)
    c.move_to(0, -200); c.curve_to(110, -160, 150, -170, 160, -170); c.curve_to(170, 20, 110, 140, 0, 210)
    c.curve_to(-110, 140, -170, 20, -160, -170); c.curve_to(-150, -170, -110, -160, 0, -200); c.close_path()
    c.set_source_rgba(*NAVY, 0.95 * a); c.fill_preserve(); c.set_source_rgba(*LIME, a); c.set_line_width(8); c.stroke()
    text(c, "US", 0, -30, 80, PAPER, a); text(c, "LAW", 0, 60, 80, LIME, a)
    c.restore()


def s3(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 900)
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 900, g, 0.3); c.set_source_rgba(*BASE, 0.6); c.paint()
    spotlight(c, 400, 0, 1240, 160, 600, g, 0.14)
    floor(c, 1180)
    rrect(c, 140, 960, 320, 220, 12); c.set_source_rgba(*hexc("#6B4A32"), 1); c.fill()
    text(c, "MADE FOR THE", 300, 1060, 30, PAPER, 1, BODY, True, track=1); text(c, "GOVERNMENT", 300, 1100, 30, GOLD, 1, BODY, True, track=1)
    for i in range(4): vial(c, 210 + i * 60, 950, 0.9)
    k = back(seg(lt, 0.2, 0.7))
    shield(c, 600, 820, 0.95 * max(k, 0.02))
    # patent claims fly in from the right and bounce off the shield
    for i in range(4):
        t0 = 0.9 + i * 0.75
        u = lt - t0
        if u < 0 or u > 1.2: continue
        if u < 0.4: x = lerp(1150, 780, u / 0.4); y = 700 + i * 50; r = 0
        else:
            v = u - 0.4; x = 780 + 500 * v; y = 700 + i * 50 - 700 * v + 900 * v * v; r = 6 * v
        patent(c, x, y, 0.4, r, clamp(1.2 - u))
        if 0.4 <= u <= 0.7: rings(c, 760, 700 + i * 50, lt, t0 + 0.4, t0 + 0.7, LIME)
    c.restore()
    headline(c, "MODERNA'S", "DEFENSE", LIME, lt, y=280)


def s4(c, lt, d, g):
    ts, tx = 0.45, d * 0.55
    c.save(); apply_punch(c, punch(lt, (ts, tx), 0.07), 540, 900, *shake(lt, ts, ts + 0.4, 14))
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 900); courtroom(c, g); spotlight(c, 540, 0, 1290, 160, 700, g, 0.2); c.restore()
    block(c, 690, 1140); ang = -1.0 + 1.0 * ease(seg(lt, 0.05, ts)) if lt < ts else -0.3 * math.sin(math.pi * seg(lt, ts, ts + 0.4))
    gavel(c, 420, 1150, 1.35 + ang, 1.1); rings(c, 690, 1120, lt, ts, ts + 0.6, GOLD)
    # the $1.3B card, then a CANCELLED stamp and it falls away
    fall = ease(seg(lt, tx + 0.5, d))
    c.save(); c.translate(540, 700 + 500 * fall * fall); c.rotate(0.5 * fall)
    card(c, -280, -100, 560, 200, "$1.3B", "THE EXTRA PAYMENT", GOLD, 1 - 0.6 * fall, 120); c.restore()
    if lt > tx:
        k = back(seg(lt, tx, tx + 0.3)); s_ = max(k, 0.02) * (1.6 - 0.6 * clamp(k))
        c.save(); c.translate(540, 700 + 500 * fall * fall); c.rotate(-0.15 + 0.5 * fall); c.scale(s_, s_)
        rrect(c, -260, -60, 520, 120, 12); c.set_source_rgba(*RED, 1); c.set_line_width(10); c.stroke()
        text(c, "CANCELLED", 0, 30, 88, RED); c.restore()
    c.restore()
    tag(c, "APPEALS COURT  ·  TUESDAY 29 DEC", 540, 300, PAPER)
    text(c, "MODERNA WINS", 540, 450, 80, LIME, eout(seg(lt, ts, ts + 0.3)))
    flash(c, lt, ts, PAPER, 0.3); flash(c, lt, tx, RED, 0.15)


def chart(c, x, y, w, h, up, k, col):
    rnd = random.Random(3 if up else 8); pts = []
    for i in range(30):
        u = i / 29; base_ = 0.55 + 0.06 * math.sin(i * 1.3) + rnd.uniform(-0.04, 0.04)
        if u > 0.7: base_ += (0.35 if up else -0.5) * ease((u - 0.7) / 0.3)
        pts.append((x + u * w, y + h - clamp(base_, 0.02, 0.98) * h))
    n = max(2, int(30 * k))
    c.set_source_rgba(*col, 1); c.set_line_width(6); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(*pts[0])
    for p in pts[1:n]: c.line_to(*p)
    c.stroke()
    glow(c, *pts[n - 1], 40, col, 0.6); c.arc(*pts[n - 1], 9, 0, 6.2832); c.fill()


def s5(c, lt, d, g):
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 900, g, 0.3); c.set_source_rgba(*BASE, 0.6); c.paint()
    tag(c, "TUESDAY  ·  ONE DAY", 540, 280, PAPER)
    for i, (nm, big, col, up, t0) in enumerate([("MODERNA", "UP 7%", LIME, True, 0.1), ("ARBUTUS", "DOWN 18%", RED, False, d * 0.5)]):
        y = 380 + i * 420
        k = back(seg(lt, t0, t0 + 0.4)); a = clamp(seg(lt, t0, t0 + 0.25))
        if a <= 0: continue
        c.save(); c.translate(540, y + 180); c.scale(max(k, 0.02), max(k, 0.02)); c.translate(-540, -(y + 180))
        glow(c, 540, y + 180, 420, col, 0.10 * a)
        rrect(c, 110, y, 820, 360, 26); c.set_source_rgba(*NIGHT, 0.95 * a); c.fill_preserve(); c.set_source_rgba(*col, 0.9 * a); c.set_line_width(3); c.stroke()
        text(c, nm, 160, y + 70, 40, PAPER, a, BODY, True, align="l", track=2)
        text(c, big, 880, y + 110, 96, col, a, align="r")
        chart(c, 160, y + 150, 720, 180, up, ease(seg(lt, t0 + 0.2, t0 + 1.6)), col)
        c.restore()


def s6(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 900); courtroom(c, g, 0.4); c.restore()
    c.set_source_rgba(*BASE, 0.45); c.paint()
    u = ease(seg(lt, d * 0.45, d * 0.85))
    tilt = lerp(-0.22, 0.22, u) + 0.02 * math.sin(g * 2)
    balance(c, 540, 640, tilt, left="MODERNA", right="ARBUTUS", load=True, load_u=1 - u)
    k = eout(seg(lt, 0, 0.4))
    text(c, "SHARE PRICE =", 540, 300, 84, PAPER, k)
    text(c, "A BET ON FUTURE MONEY", 540, 400, 76, GOLD, eout(seg(lt, 0.3, 0.7)))
    if u > 0:
        for i in range(5):
            v = ((g * 1.2 + i / 5) % 1); coin(c, lerp(840, 240, v), 700 - 120 * math.sin(math.pi * v), g * 8 + i, 0.8, 0.8 * u * (1 - u * 0.5))


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    courtroom(c, g)
    spotlight(c, 540, 0, 1290, 160, 600, g, 0.2)
    block(c, 540, 1000)
    gavel(c, 300, 1010, 1.35 - 0.6 * abs(math.sin(g * 2.2)), 1.0)
    c.restore()
    headline(c, "WAITING ON", "A JUDGE?", GOLD, lt)
    if lt > 1.6:
        k = back(seg(lt, 1.6, 2.1)); a = clamp(seg(lt, 1.6, 1.9))
        c.save(); c.translate(540, 1110); c.scale(max(k, 0.02), max(k, 0.02))
        glow(c, 0, 0, 360, GOLD, 0.15 * a)
        rrect(c, -330, -64, 660, 128, 64); c.set_source_rgba(*GOLD, a); c.fill()
        text(c, "COMMENT YES OR NO", 0, 22, 60, BASE, a)
        c.restore()
    if lt > 2.6:
        tag(c, "SAVE + SHARE", 540, 620, PAPER, eout(seg(lt, 2.6, 2.9)))


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    out += [(starts[0] + 0.45, "stomp", -20), (starts[0] + 1.05, "coins_pour", -26), (starts[4] + 0.45, "stomp", -20),
            (starts[4] + durs[4] * 0.55, "crack", -24)]
    return out


EP = {"voice": "courtbill2", "lines": LINES, "tempo": 1.1, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("ruling", "billion", "moderna", "arbutus", "patented", "settled", "law", "appeals", "percent", "judge")}
