"""Tighten voice lines without speeding them up (27 Dec studio trick, now a tool): every pause inside a line longer
than MAXP s is cut to KEEP s, and the silence at the start and end is trimmed to 0.05 s.
python3 tighten.py media/gold_voice/<prefix>_*.mp3   (rewrites the files in place)"""
import subprocess, sys, tempfile, os
import numpy as np, soundfile as sf

MAXP, KEEP, SR = 0.45, 0.32, 44100


def tighten(p):
    tmp = tempfile.mkdtemp(); w = os.path.join(tmp, "a.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-ar", str(SR), "-ac", "1", w], check=True)
    a, _ = sf.read(w, dtype="float32")
    win = int(0.02 * SR); env = np.convolve(np.abs(a), np.ones(win) / win, "same")
    loud = env > max(0.008, env.max() * 0.03)
    idx = np.where(loud)[0]
    if len(idx) == 0: return
    s0, s1 = max(0, idx[0] - int(0.05 * SR)), min(len(a), idx[-1] + int(0.05 * SR))
    a, loud = a[s0:s1], loud[s0:s1]
    out, i, n = [], 0, len(a)
    while i < n:
        if not loud[i]:
            j = i
            while j < n and not loud[j]: j += 1
            run = j - i
            if run > MAXP * SR:
                h = int(KEEP * SR / 2); out.append(a[i:i + h]); out.append(a[j - h:j])
            else:
                out.append(a[i:j])
            i = j
        else:
            j = i
            while j < n and loud[j]: j += 1
            out.append(a[i:j]); i = j
    b = np.concatenate(out)
    sf.write(w, b, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-c:a", "libmp3lame", "-b:a", "128k", p], check=True)
    print(os.path.basename(p), round(len(a) / SR, 2), "->", round(len(b) / SR, 2))


if __name__ == "__main__":
    for p in sys.argv[1:]: tighten(p)
