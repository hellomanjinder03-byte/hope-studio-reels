"""Keyframed stick poses for ms episodes (26 Dec 2026): a pose is hip, shoulder, two hands, two feet in world space;
track() eases between keyframes (a keyframe may be a function of t, e.g. a walk cycle). Not an episode itself."""
import math
from ms import stick, lerp, seg, ease, WHITE

KEYS = ("hip", "sh", "hL", "hR", "fL", "fR")


def P(hip, sh, hL, hR, fL, fR):
    return dict(hip=hip, sh=sh, hL=hL, hR=hR, fL=fL, fR=fR)


def off(p, dx, dy):
    return {k: (v[0] + dx, v[1] + dy) for k, v in p.items()}


def mix(a, b, k):
    return {n: (lerp(a[n][0], b[n][0], k), lerp(a[n][1], b[n][1], k)) for n in KEYS}


def track(ks, t):
    """ks: [(time, pose or fn(t) -> pose), ...] sorted by time"""
    def ev(v): return v(t) if callable(v) else v
    if t <= ks[0][0]: return ev(ks[0][1])
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t0 <= t < t1:
            return mix(ev(v0), ev(v1), ease(seg(t, t0, t1)))
    return ev(ks[-1][1])


def standp(x, fy, face=1, lean=0.04, hands=None, s=1.0, crouch=0.0, spread=16):
    """hands given relative to the shoulder as (forward, down)"""
    hip = (x, fy - 84 * s + crouch)
    sh = (hip[0] + face * math.sin(lean) * 96 * s, hip[1] - math.cos(lean) * 96 * s)
    hands = hands or ((-14, 62), (14, 62))
    hs = [(sh[0] + face * dx * s, sh[1] + dy * s) for dx, dy in hands]
    return P(hip, sh, hs[0], hs[1], (x - spread * s, fy), (x + spread * s, fy))


def walkp(x, fy, face, ph, s=1.0, lean=0.06, swing=18, hands=None):
    fL = (x + face * 24 * s * math.sin(ph), fy - 12 * s * max(0, math.cos(ph)))
    fR = (x - face * 24 * s * math.sin(ph), fy - 12 * s * max(0, -math.cos(ph)))
    hip = (x, fy - 82 * s + abs(math.sin(ph)) * 3 * s)
    sh = (hip[0] + face * math.sin(lean) * 96 * s, hip[1] - math.cos(lean) * 96 * s)
    sw = math.sin(ph) * swing
    hh = hands or ((-14 - sw, 62), (14 + sw, 62))
    hs = [(sh[0] + face * dx * s, sh[1] + dy * s) for dx, dy in hh]
    return P(hip, sh, hs[0], hs[1], fL, fR)


def draw_pose(c, p, face=1, s=1.0, col=WHITE, a=1.0, lbend=None, abend=None):
    lb = lbend or ((-1, -1) if face > 0 else (1, 1))
    ab = abend or ((1, -1) if face > 0 else (-1, 1))
    return stick(c, p["hip"], p["sh"], (p["hL"], p["hR"]), (p["fL"], p["fR"]), s, col, a=a, lbend=lb, abend=ab)
