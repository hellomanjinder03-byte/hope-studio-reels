"""Animated world map for explainer reels (World Decoded and others).

Component spec (inside a beat's "show"):
{"type": "map",
 "view": [lon0, lat0, lon1, lat1],            # final camera box
 "from": [lon0, lat0, lon1, lat1],            # optional start box (camera zooms from it in the first 1.2 s)
 "steps": [                                    # each step fires when its word is spoken ("on") or at "at" seconds
    {"on": "Saudi", "hl": ["SAU"], "col": "gold", "label": "SAUDI ARABIA"},
    {"on": "Strait", "pin": [56.3, 26.6], "label": "STRAIT OF HORMUZ", "col": "red", "fire": 3},
    {"on": "Asia", "arrow": [[56.5, 25.5], [110, 30]], "col": "blue", "label": "80% TO ASIA", "flow": true},
    {"on": "twenty", "badge": "20 MILLION BARRELS A DAY", "col": "ink"}
 ]}
Country codes are Natural Earth ADM0_A3 (SAU, IRQ, KWT, QAT, ARE, IRN, OMN, IND, CHN, USA, RUS, UKR, ...).
"""
import json, math, os
import cairocffi as cairo

_HERE = os.path.dirname(os.path.abspath(__file__))
_W = None


def world():
    global _W
    if _W is None:
        _W = json.load(open(os.path.join(_HERE, "data", "world.json")))
    return _W


def centroid(code):
    """Centre of the country's largest ring (good enough for labels)."""
    w = world()[code]
    best = max((p[0] for p in w["polys"]), key=len)
    xs = [x for x, _ in best]; ys = [y for _, y in best]
    return (sum(xs) / len(xs), sum(ys) / len(ys))


class Proj:
    def __init__(self, view, box):
        lon0, lat0, lon1, lat1 = view
        x0, y0, x1, y1 = box
        k = math.cos(math.radians((lat0 + lat1) / 2))
        sx = (x1 - x0) / ((lon1 - lon0) * k); sy = (y1 - y0) / (lat1 - lat0)
        s = min(sx, sy)
        cx, cy = (lon0 + lon1) / 2, (lat0 + lat1) / 2
        self.f = lambda lon, lat: ((x0 + x1) / 2 + (lon - cx) * k * s, (y0 + y1) / 2 - (lat - cy) * s)
        self.s = s

    def __call__(self, lon, lat):
        return self.f(lon, lat)


def route_points(st, P, n=60):
    """Arrow path in screen space: 2 points = curved arc (bend), more points = smooth path through them."""
    pts = [P(*q) for q in st["arrow"]]
    if len(pts) == 2:
        A, B = pts
        mx, my = (A[0] + B[0]) / 2, (A[1] + B[1]) / 2 - abs(B[0] - A[0]) * st.get("bend", 0.25)
        return [((1 - u) ** 2 * A[0] + 2 * (1 - u) * u * mx + u * u * B[0], (1 - u) ** 2 * A[1] + 2 * (1 - u) * u * my + u * u * B[1])
                for u in [i / n for i in range(n + 1)]]
    for _ in range(3):  # Chaikin smoothing
        new = [pts[0]]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            new += [(0.75 * x0 + 0.25 * x1, 0.75 * y0 + 0.25 * y1), (0.25 * x0 + 0.75 * x1, 0.25 * y0 + 0.75 * y1)]
        new.append(pts[-1]); pts = new
    out = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for k in range(4):
            u = k / 4; out.append((x0 + (x1 - x0) * u, y0 + (y1 - y0) * u))
    out.append(pts[-1])
    return out


def lerp_view(a, b, u):
    # zoom in log space so it feels like a camera move
    out = []
    for i in range(4):
        out.append(a[i] + (b[i] - a[i]) * u)
    return out


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def eob(x):
    x = max(0.0, min(1.0, x))
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


COL = {"gold": (226, 172, 40), "red": (226, 54, 72), "blue": (37, 99, 235), "green": (22, 170, 96), "ink": (22, 22, 28),
       "orange": (240, 130, 30), "purple": (130, 70, 200),
       "slate": (92, 104, 134), "water": (90, 170, 240)}


def draw_map(ctx, comp, e, step_times, box, T):
    """Cairo layer. e = seconds since the map appeared. step_times = list of fire times (seconds, same clock as e)."""
    x0, y0, x1, y1 = box
    view = comp["view"]
    if comp.get("cams"):   # camera keyframes [[t, box], ...]: hold, then glide to the next box over "dur" s
        cams = comp["cams"]; dur = comp.get("cam_dur", 1.6)
        view = cams[0][1]
        for (t0, b0), (t1, b1) in zip(cams, cams[1:]):
            if e >= t1:
                view = b1
            elif e >= t1 - 0.0 and False:
                pass
        for (t0, b0), (t1, b1) in zip(cams, cams[1:]):
            if t1 <= e < t1 + dur:
                view = lerp_view(b0, b1, ease((e - t1) / dur))
    elif comp.get("from"):
        view = lerp_view(comp["from"], comp["view"], ease(e / 1.4))
    P = Proj(view, box)
    dark = comp.get("dark")
    ctx.save()
    S_rr(ctx, x0, y0, x1 - x0, y1 - y0, 0 if comp.get("full") else 26); ctx.clip()
    if dark:
        g = cairo.RadialGradient((x0 + x1) / 2, (y0 + y1) / 2, 50, (x0 + x1) / 2, (y0 + y1) / 2, max(x1 - x0, y1 - y0) * 0.8)
        g.add_color_stop_rgb(0, 0.05, 0.16, 0.34); g.add_color_stop_rgb(1, 0.02, 0.06, 0.14)
        ctx.set_source(g); ctx.paint()
    else:
        ctx.set_source_rgb(0.80, 0.89, 0.97); ctx.paint()
    # graticule
    ctx.set_source_rgba(1, 1, 1, 0.06 if dark else 0.5); ctx.set_line_width(1.5)
    for lon in range(-180, 181, 10):
        a = P(lon, -85); b = P(lon, 85); ctx.move_to(*a); ctx.line_to(*b)
    for lat in range(-80, 81, 10):
        a = P(-180, lat); b = P(180, lat); ctx.move_to(*a); ctx.line_to(*b)
    ctx.stroke()
    hl = {}
    for st, t0 in zip(comp.get("steps", []), step_times):
        for code in st.get("hl", []):
            if e >= t0:
                hl[code] = (COL.get(st.get("col", "gold"), COL["gold"]), e - t0)
    for code, c in world().items():
        for poly in c["polys"]:
            ring = poly[0]
            ctx.move_to(*P(*ring[0]))
            for pt in ring[1:]:
                ctx.line_to(*P(*pt))
            ctx.close_path()
        if code in hl:
            col, age = hl[code]
            k = ease(age / 0.35)
            base = (0.20, 0.21, 0.26) if dark else (0.95, 0.93, 0.88)
            r, g, b = [base[i] + (col[i] / 255 - base[i]) * k for i in range(3)]
            ctx.set_source_rgb(r, g, b)
        else:
            ctx.set_source_rgb(*((0.20, 0.21, 0.26) if dark else (0.95, 0.93, 0.88)))
        ctx.fill_preserve()
        ctx.set_source_rgba(*((0.45, 0.62, 0.85, 0.7) if dark else (0.62, 0.58, 0.50, 0.9))); ctx.set_line_width(1.6); ctx.stroke()
    # pulse rings on newly highlighted countries
    for code, (col, age) in hl.items():
        if age < 0.9 and code in world():
            cx, cy = P(*centroid(code))
            rr_ = 20 + age * 90
            ctx.arc(cx, cy, rr_, 0, 2 * math.pi)
            ctx.set_source_rgba(col[0] / 255, col[1] / 255, col[2] / 255, 0.5 * (1 - age / 0.9)); ctx.set_line_width(5); ctx.stroke()
    # rivers: drawn along their course over "draw" seconds, water blue with a soft glow
    for st, t0 in zip(comp.get("steps", []), step_times):
        if not st.get("river") or e < t0:
            continue
        pts_all = route_points({"arrow": st["river"]}, P)
        prog = ease((e - t0) / st.get("draw", 2.0))
        pts = pts_all[:max(2, int(len(pts_all) * prog))]
        w = st.get("width", 8)
        for lw, al in ((w * 3.2, 0.22), (w, 1.0)):
            ctx.set_source_rgba(0.45, 0.78, 1.0, al); ctx.set_line_width(lw)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
            ctx.move_to(*pts[0])
            for q in pts[1:]:
                ctx.line_to(*q)
            ctx.stroke()
        if prog < 1:
            hx, hy = pts[-1]
            ctx.arc(hx, hy, w * 1.4, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    # arrows, pins
    for st, t0 in zip(comp.get("steps", []), step_times):
        if st.get("river"):
            continue
        age = e - t0
        if age < 0:
            continue
        col = COL.get(st.get("col", "blue"), COL["blue"])
        if st.get("arrow"):
            pts_all = route_points(st, P)
            prog = ease(age / 0.8)
            pts = pts_all[:max(2, int(len(pts_all) * prog))]
            if len(pts) > 1:
                ctx.set_source_rgba(col[0] / 255, col[1] / 255, col[2] / 255, 0.95); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                ctx.move_to(*pts[0])
                for p in pts[1:]:
                    ctx.line_to(*p)
                ctx.stroke()
                if prog > 0.97:
                    ax, ay = pts[-1]; bx, by = pts[-4]
                    ang = math.atan2(ay - by, ax - bx)
                    ctx.move_to(ax + 8 * math.cos(ang), ay + 8 * math.sin(ang))
                    ctx.line_to(ax + 26 * math.cos(ang + 2.6), ay + 26 * math.sin(ang + 2.6))
                    ctx.line_to(ax + 26 * math.cos(ang - 2.6), ay + 26 * math.sin(ang - 2.6)); ctx.close_path(); ctx.fill()
                if st.get("flow") and prog > 0.97:
                    n_ = len(pts_all)
                    for k in range(6):
                        u = ((T * 0.12) + k / 6) % 1.0
                        i_ = min(n_ - 2, int(u * (n_ - 1)))
                        (px, py), (qx, qy) = pts_all[i_], pts_all[i_ + 1]
                        ang = math.atan2(qy - py, qx - px)
                        ctx.save(); ctx.translate(px, py); ctx.rotate(ang)
                        S_rr(ctx, -16, -6, 32, 12, 5); ctx.set_source_rgb(0.95, 0.95, 0.98); ctx.fill()
                        ctx.restore()
        if st.get("measure"):
            (la, pa), (lb, pb) = st["measure"]
            A = P(la, pa); B = P(lb, pb)
            prog = ease(age / 0.6)
            mx, my = A[0] + (B[0] - A[0]) * prog, A[1] + (B[1] - A[1]) * prog
            ctx.set_source_rgba(col[0] / 255, col[1] / 255, col[2] / 255, 1); ctx.set_line_width(5); ctx.set_dash([12, 8])
            ctx.move_to(*A); ctx.line_to(mx, my); ctx.stroke(); ctx.set_dash([])
            for (qx, qy) in (A, (mx, my)):
                ctx.arc(qx, qy, 9, 0, 2 * math.pi); ctx.fill()
        if st.get("pin"):
            px, py = P(*st["pin"])
            k = eob(age / 0.4)
            ctx.arc(px, py, 26 + 10 * math.sin(T * 5), 0, 2 * math.pi)
            ctx.set_source_rgba(col[0] / 255, col[1] / 255, col[2] / 255, 0.25); ctx.fill()
            ctx.arc(px, py, 13 * k, 0, 2 * math.pi); ctx.set_source_rgb(col[0] / 255, col[1] / 255, col[2] / 255); ctx.fill()
            ctx.arc(px, py, 13 * k, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(4); ctx.stroke()
            for f in range(st.get("fire", 0)):
                fx = px - 50 + f * 26; fy = py + 30 + (f % 2) * 14
                fl = 0.7 + 0.3 * math.sin(T * 12 + f)
                if age > 0.3 + f * 0.15:
                    ctx.arc(fx, fy, 13 * fl, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.55, 0.1, 0.9); ctx.fill()
                    ctx.arc(fx, fy - 3, 7 * fl, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.88, 0.3, 0.95); ctx.fill()
    # illustrated props (soldiers, prisoners, vehicles, blasts, flags, counters) and the facts ticker
    import wdprops
    wdprops.draw_props(ctx, comp.get("steps", []), step_times, P, e, T)
    wdprops.ticker(ctx, comp.get("ticker"), box, e, T, dark, comp.get("ticker_y", 1330 if comp.get("full") else None))
    ctx.restore()
    return P


def map_labels(im, comp, e, step_times, P, txt, pill):
    """PIL layer: country labels, pin labels, arrow labels, badges."""
    for lab, at in comp.get("places", []):
        x, y = P(*at)
        txt(im, lab, 30, x, y, (60, 60, 70), min(1, e / 0.4))
    for st, t0 in zip(comp.get("steps", []), step_times):
        age = e - t0
        if age < 0 or not st.get("label") and not st.get("badge"):
            continue
        a = min(1, age / 0.25)
        col = COL.get(st.get("col", "ink"), COL["ink"])
        if st.get("badge"):
            pill(im, st["badge"], col, 540, st.get("badge_y", 1180), eob(age / 0.35))
            continue
        if st.get("hl") and st.get("label"):
            lon, lat = st.get("label_at") or centroid(st["hl"][0])
            x, y = P(lon, lat)
            txt(im, st["label"], st.get("size", 28), x, y, (20, 20, 26), a)
        elif st.get("river"):
            x, y = P(*(st.get("label_at") or st["river"][len(st["river"]) // 2]))
            k = (age - st.get("draw", 2.0) * 0.5)
            pill(im, st["label"], col, x + st.get("dx", 0), y + st.get("dy", -50), eob(k / 0.35) if k > 0 else 0.01)
        elif st.get("pin"):
            x, y = P(*st["pin"])
            pill(im, st["label"], col, x + st.get("dx", 0), y - 62 + st.get("dy", 0), eob(age / 0.35))
        elif st.get("measure"):
            (la, pa), (lb, pb) = st["measure"]
            x, y = P((la + lb) / 2, (pa + pb) / 2)
            pill(im, st["label"], col, x + st.get("dx", 120), y + st.get("dy", 0), eob((age - 0.5) / 0.35) if age > 0.5 else 0.01)
        elif st.get("arrow"):
            x, y = P(*st["arrow"][1])
            pill(im, st["label"], col, x + st.get("dx", -60), y - 60 + st.get("dy", 0), eob((age - 0.6) / 0.35) if age > 0.6 else 0.01)


def S_rr(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()
