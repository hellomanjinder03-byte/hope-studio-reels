"""Lay the voice, captions, hook and labels over the director film. python3 overlay.py film.mp4 out.mp4"""
import math, os, subprocess, sys
import numpy as np
import cairocffi as cairo
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, EXP); sys.path.insert(0, HERE)
import arena as A, depth3d as D3, newsreel
from depth_eps.bubble_hi import card, hud_price

clamp, ease, eob, seg, rr, text, font, pill = A.clamp, A.ease, A.eob, A.seg, A.rr, A.text, A.font, A.pill
GOLD, UP, DN, WHITE, MUTED, INK = A.GOLD, A.UP, A.DN, A.WHITE, A.MUTED, A.INK
W, H, FPS = 1080, 1920, 30
import json as _j
_T = _j.load(open(os.path.join(HERE, 'times.json')))
APPEAR = _T['appear']
FALL = {int(k): v for k, v in _T['fall'].items()}
HOOK = ["$10 SE $100", "PHIR 0 BUYERS", "KAUN SAHI THA?"]
from captions import CAP
from captions import GAP


def main(film, out):
    fs, ds = D3._voices("bubble_hi")
    starts, t = [], 0.3
    for d in ds:
        starts.append(t); t += d + GAP
    total = round(t + 0.7, 2)
    words = [A.word_times(l, d) for l, d in zip(CAP, ds)]

    def wat(b, w):
        return starts[b] + D3._wfrac(words[b], ds[b] + GAP, w) * (ds[b] + GAP)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)

    def price(T):
        p = 0
        for i, a in enumerate(APPEAR):
            if T >= a + 0.45 and not (i in FALL and T >= FALL[i] + 0.15):
                p = max(p, 10 * (i + 1))
        return p

    def sign(cx, cy, sc, top, val, bot, col, extra=None, a=1.0):
        c.save(); c.translate(cx, cy); c.scale(sc, sc)
        c.set_source_rgba(0.6, 0.62, 0.68, 0.8 * a); c.set_line_width(2); c.move_to(-70, -110); c.line_to(-70, -62); c.move_to(70, -110); c.line_to(70, -62); c.stroke()
        h = 150 if not extra else 190
        rr(c, -125, -62, 250, h, 14); c.set_source_rgba(0.08, 0.09, 0.12, 0.94 * a); c.fill_preserve()
        c.set_source_rgba(0.75, 0.77, 0.82, 0.5 * a); c.set_line_width(2); c.stroke()
        text(c, top, 0, -30, 20, (0.8, 0.82, 0.86), a)
        text(c, val, 0, 40, 64, col, a, "anton")
        text(c, bot, 0, 70, 17, (0.7, 0.72, 0.76), a)
        if extra:
            text(c, extra, 0, 110, 20, DN, a)
        c.restore()

    def frame(T):
        c.set_operator(cairo.OPERATOR_CLEAR); c.paint(); c.set_operator(cairo.OPERATOR_OVER)
        b = max(0, sum(1 for s in starts if s <= T) - 1); tl = T - starts[b]; f = clamp(tl / (ds[b] + GAP))
        k = lambda a, d=0.25: clamp((T - a) / d)
        # ONE persistent scoreboard: the price everyone is talking about
        if APPEAR[0] + 0.5 <= T < starts[7]:
            p = price(T); a = k(APPEAR[0] + 0.5, 0.3) * (1 - k(starts[7] - 0.3, 0.3))
            if starts[5] <= T < starts[6]:
                kk = k(wat(5, "bechne") - 0.1)
                sign(200, 300, 1.0, "FOR SALE AT" if kk > 0.5 else "LAST PRICE PAID", "$100", "A SHARE", DN if kk > 0.5 else UP, "BUYERS IN LINE: 0" if T >= wat(5, "koi") - 0.1 else None, a)
            elif starts[4] <= T < starts[5]:
                kz = ease(k(starts[4] + 0.2, 0.6)); sign(200 + 340 * kz, 300 + 150 * kz, 1.0 + 0.5 * kz, "LAST PRICE PAID", f"${p}", "A SHARE", UP, None, a)
                pill(c, "PRICE = JO AAKHRI BUYER NE DIYA", 540, 680, k(wat(4, "jitna") - 0.1), GOLD, INK, 38, 20)
            else:
                sign(200, 300, 1.0, "PRICE FALLING" if T >= starts[6] else "LAST PRICE PAID", f"${p}", "A SHARE", DN if T >= starts[6] else UP, None, a)
            if not (starts[4] <= T < starts[5]):
                text(c, "Sirf education ke liye", 200, 470 if starts[5] <= T < starts[6] else 430, 18, MUTED, 0.8 * a)
        if starts[2] <= T < starts[3]:
            k2 = k(wat(2, "nahi") - 0.1)
            pill(c, "KISI NE NAHI POOCHHA" if k2 > 0 else "ASLI KEEMAT?", 330, 640, max(k(starts[2] + 0.3), k2), DN if k2 > 0 else WHITE, WHITE if k2 > 0 else INK, 34, 18)
        if starts[3] <= T < starts[4]:
            pill(c, "AGLA ZYADA DEGA", 330, 640, k(wat(3, "agla") - 0.1), GOLD, INK, 36, 18)
        if starts[6] <= T < starts[7]:
            kb = k(wat(6, "bubble"), 0.2)
            if kb > 0:
                c.save(); c.translate(540, 760); c.rotate(-0.06); c.scale(eob(kb), eob(kb))
                rr(c, -230, -72, 460, 144, 18); c.set_source_rgba(*DN, 0.95); c.fill()
                text(c, "BUBBLE", 0, 38, 108, WHITE, 1, "anton"); c.restore()
        if starts[7] <= T < wat(7, "chaalees") - 0.2:
            pill(c, "KOI GHANTI NAHI BAJTI", 540, 1120, k(wat(7, "ghanti") + 0.1), DN, WHITE, 40, 20)
        if wat(7, "chaalees") - 0.2 <= T < starts[8]:
            k1 = k(wat(7, "chaalees") + 0.3)
            text(c, "40 BADI TEZIYAN", 540, 330, 88, GOLD, k1, "anton")
            text(c, "Share 2 saal mein double hue (US, 1926 to 2014)", 540, 380, 24, (0.85, 0.87, 0.9), k1)
            text(c, "Greenwood, Shleifer & You (2019)", 540, 412, 20, MUTED, k1)
            kc = k(wat(7, "crash"))
            if kc > 0:
                rr(c, 340, 455, 400, 96, 18); c.set_source_rgba(0.03, 0.03, 0.06, 0.9 * kc); c.fill()
                text(c, "~20 CRASH", 540, 528, 72, DN, kc, "anton")
        if T >= starts[8]:
            ts = wat(8, "save")
            card(c, ["BHEED KE PEECHE MAT KHAREEDO", "PEHLE POOCHHO: ASLI KEEMAT?"], 330, k(wat(8, "bheed") - 0.1) * (1 - k(ts - 0.4, 0.3)), [WHITE, GOLD], 52)
            card(c, ["SAVE + SHARE"], 330, k(ts - 0.1), [GOLD], 92)
        if b == 0 or (b == 1 and tl < 0.4):
            ha = 1.0 if b == 0 else 1 - ease(clamp(tl / 0.4))
            for k2, (ln, col) in enumerate(zip(HOOK, (WHITE, WHITE, GOLD))):
                font(c, 62, "anton"); w = c.text_extents(ln)[4]
                rr(c, 40, 220 + k2 * 92, w + 40, 80, 14); c.set_source_rgba(0.03, 0.03, 0.06, 0.88 * ha); c.fill_preserve()
                c.set_source_rgba(*GOLD, 0.55 * ha); c.set_line_width(2); c.stroke()
                text(c, ln, 60, 282 + k2 * 92, 62, col, ha, "anton", "l")
        cur = 0
        for i, (t0, w) in enumerate(words[b]):
            if tl >= t0:
                cur = i
        if 0 <= tl < ds[b] + 0.15:
            s0 = (cur // 4) * 4; chunk = words[b][s0:s0 + 4]
            sz = 50; font(c, sz, "bold"); full = " ".join(w for _, w in chunk)
            while c.text_extents(full)[4] > 700:
                sz -= 2; font(c, sz, "bold")
            tw = c.text_extents(full)[4]; y = 1300
            rr(c, 540 - tw / 2 - 26, y - sz - 6, tw + 52, sz + 34, 22); c.set_source_rgba(0.02, 0.02, 0.05, 0.84); c.fill_preserve()
            c.set_source_rgba(1, 1, 1, 0.12); c.set_line_width(2); c.stroke()
            xx = 540 - tw / 2
            for i, (t0, w) in enumerate(chunk):
                ww = c.text_extents(w + " ")[4]
                c.move_to(xx, y); c.set_source_rgba(*(GOLD if s0 + i == cur else WHITE), 1); c.show_text(w); c.new_path(); xx += ww
        surf.flush()
        return np.ndarray((H, W, 4), np.uint8, buffer=surf.get_data())

    if out == "still":
        return frame
    FF = newsreel.ffmpeg(); tmp = "/tmp/bubov"; os.makedirs(tmp, exist_ok=True)
    import soundfile as sf
    sr = 44100; n = int(total * sr) + sr

    def load(p):
        w = f"{tmp}/a.wav"; subprocess.run([FF, "-y", "-loglevel", "error", "-i", p, "-ar", str(sr), "-ac", "1", w], check=True)
        return sf.read(w, dtype="float32")[0]
    voice = np.zeros(n, np.float32)
    for s0, fp in zip(starts, fs):
        a = load(fp); i0 = int(s0 * sr); voice[i0:i0 + len(a)] += a[: n - i0]
    voice = voice / max(1e-6, np.abs(voice).max()) * 0.95
    fx = np.zeros(n, np.float32)
    for at, name, g in ():
        a = load(os.path.join(EXP, "media", "sfx", f"{name}.mp3")); a = a / max(1e-6, np.abs(a).max()); i0 = int(at * sr); fx[i0:i0 + len(a)] += g * a[: n - i0]
    sf.write(f"{tmp}/voice.wav", voice[: int(total * sr)], sr); sf.write(f"{tmp}/fx.wav", np.clip(fx[: int(total * sr)], -1, 1), sr)
    pr = subprocess.Popen([FF, "-y", "-loglevel", "error", "-i", film, "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", f"{tmp}/voice.wav", "-i", f"{tmp}/fx.wav", "-filter_complex",
                           "[0:v]scale=1080:1920:flags=lanczos,fps=30[b];[b][1:v]overlay=0:0:format=auto[v];"
                           "[2:a]aresample=44100,asplit=2[vo][sc];[0:a]aresample=44100,volume=0.45[fa];[fa][sc]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=350[fd];"
                           "[3:a]aresample=44100,volume=0.6[x];[vo][fd][x]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.95[a]",
                           "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for fi in range(int(total * FPS)):
        pr.stdin.write(frame(fi / FPS).tobytes())
    pr.stdin.close(); pr.wait(); print("OUT", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
