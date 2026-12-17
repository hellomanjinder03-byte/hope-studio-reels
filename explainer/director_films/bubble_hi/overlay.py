"""Lay the voice, captions, hook and labels over the director film. python3 overlay.py film.mp4 out.mp4"""
import math, os, subprocess, sys
import numpy as np
import cairocffi as cairo
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, EXP)
import arena as A, depth3d as D3, newsreel
from depth_eps.bubble_hi import CAP, card, hud_price

clamp, ease, eob, seg, rr, text, font, pill = A.clamp, A.ease, A.eob, A.seg, A.rr, A.text, A.font, A.pill
GOLD, UP, DN, WHITE, MUTED, INK = A.GOLD, A.UP, A.DN, A.WHITE, A.MUTED, A.INK
W, H, FPS = 1080, 1920, 30
APPEAR = [2.55, 5.51, 6.13, 7.39, 7.98, 8.58, 10.65, 11.72, 16.98, 17.43]
FALL = {9: 21.67, 8: 22.06, 7: 22.45, 6: 22.85, 5: 23.24, 4: 23.63}
HOOK = ["$10 SE $100... PHIR 0 BUYERS", "KAUN SAHI THA?"]
GAP = 0.45


def main(film, out):
    fs, ds = D3._voices("bubble_hi")
    starts, t = [], 0.3
    for d in ds:
        starts.append(t); t += d + GAP
    total = 40.7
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

    def frame(T):
        c.set_operator(cairo.OPERATOR_CLEAR); c.paint(); c.set_operator(cairo.OPERATOR_OVER)
        b = max(0, sum(1 for s in starts if s <= T) - 1); tl = T - starts[b]; f = clamp(tl / (ds[b] + GAP))
        if 2.6 <= T < 26.6:
            hud_price(c, price(T), DN if T >= 21.4 else UP, "PRICE FALLING" if T >= 21.4 else "PRICE")
            text(c, "Sirf education ke liye", 225, 368, 20, MUTED, 0.85)
        k = lambda a, d=0.25: clamp((T - a) / d)
        if 7.03 <= T < 10.0:
            pill(c, "ASLI KEEMAT?", 540, 470, k(7.2), WHITE, INK, 52, 24)
            pill(c, "KISI NE NAHI POOCHHA", 540, 580, k(wat(2, "nahi")), DN, WHITE, 42, 20)
        if 10.0 <= T < 13.57:
            pill(c, "AGLA ZYADA DEGA", 540, 470, k(wat(3, "agla") - 0.1), GOLD, INK, 48, 22)
        if 16.89 <= T < 21.36:
            pill(c, "BUYERS IN LINE: 0", 540, 470, k(wat(5, "koi") - 0.1), WHITE, DN, 46, 22)
        if 21.36 <= T < 26.59:
            kb = k(wat(6, "bubble"), 0.2)
            if kb > 0:
                c.save(); c.translate(540, 700); c.rotate(-0.08); c.scale(eob(kb), eob(kb))
                rr(c, -260, -80, 520, 160, 20); c.set_source_rgba(*DN, 0.95); c.fill()
                c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(5); rr(c, -248, -68, 496, 136, 14); c.stroke()
                text(c, "BUBBLE", 0, 42, 120, WHITE, 1, "anton"); c.restore()
        if 26.59 <= T < 29.6:
            pill(c, "KOI GHANTI NAHI BAJTI", 540, 470, k(wat(7, "ghanti") - 0.1), DN, WHITE, 44, 22)
        if 29.6 <= T < 33.54:
            k1 = k(wat(7, "chaalees") + 0.2)
            pill(c, "40 BADE BOOM", 300, 270, k1, UP, INK, 40, 22)
            pill(c, "~20 CRASH", 760, 270, k(wat(7, "crash")), DN, WHITE, 40, 22)
            text(c, "Study: Greenwood, Shleifer & You (2019)", 540, 360, 22, MUTED, k1)
        if T >= 33.54:
            ts = wat(8, "save")
            k1 = k(33.9) * (1 - k(ts - 0.4, 0.3))
            card(c, ["BAAKI 20 AUR UPAR GAYE", "TOP KOI NAHI JAANTA"], 330, k1, [UP, GOLD], 56)
            card(c, ["SAVE + SHARE"], 1080, k(ts - 0.1), [GOLD], 96)
        if b <= 1:
            ha = 1.0 if b == 0 else 1 - ease(seg(f, 0.0, 0.12))
            if ha > 0:
                for k2, (ln, col) in enumerate(zip(HOOK, (WHITE, GOLD))):
                    sz = 86; font(c, sz, "anton")
                    while c.text_extents(ln)[4] > 900:
                        sz -= 4; font(c, sz, "anton")
                    w = c.text_extents(ln)[4]
                    rr(c, 540 - w / 2 - 24, 214 + k2 * 110, w + 48, 100, 18); c.set_source_rgba(0.02, 0.02, 0.05, 0.88 * ha); c.fill_preserve()
                    c.set_source_rgba(*GOLD, 0.6 * ha); c.set_line_width(2.5); c.stroke()
                    text(c, ln, 540, 296 + k2 * 110, sz, col, ha, "anton")
        cur = 0
        for i, (t0, w) in enumerate(words[b]):
            if tl >= t0:
                cur = i
        if 0 <= tl < ds[b] + 0.15:
            s0 = (cur // 4) * 4; chunk = words[b][s0:s0 + 4]
            sz = 50; font(c, sz, "bold"); full = " ".join(w for _, w in chunk)
            while c.text_extents(full)[4] > 780:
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
    for at, name, g in ((0.05, "thunder", 0.55), (0.35, "laugh", 0.6), (21.5, "thunder", 0.6)):
        a = load(os.path.join(EXP, "media", "sfx", f"{name}.mp3")); a = a / max(1e-6, np.abs(a).max()); i0 = int(at * sr); fx[i0:i0 + len(a)] += g * a[: n - i0]
    sf.write(f"{tmp}/voice.wav", voice[: int(total * sr)], sr); sf.write(f"{tmp}/fx.wav", np.clip(fx[: int(total * sr)], -1, 1), sr)
    pr = subprocess.Popen([FF, "-y", "-loglevel", "error", "-i", film, "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", f"{tmp}/voice.wav", "-i", f"{tmp}/fx.wav", "-filter_complex",
                           "[0:v]scale=1080:1920:flags=lanczos,fps=30[b];[b][1:v]overlay=0:0:format=auto[v];"
                           "[2:a]aresample=44100,asplit=2[vo][sc];[0:a]aresample=44100,volume=0.55[fa];[fa][sc]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=350[fd];"
                           "[3:a]aresample=44100,volume=0.6[x];[vo][fd][x]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.95[a]",
                           "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for fi in range(int(total * FPS)):
        pr.stdin.write(frame(fi / FPS).tobytes())
    pr.stdin.close(); pr.wait(); print("OUT", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
