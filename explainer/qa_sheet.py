"""QA sheet for every reel before it is queued or posted (owner, 16 Dec 2026: "make sure all the animations and
videos are perfect"). Pulls frames, draws Instagram's real phone overlay zones (right buttons, bottom caption,
top bar) in translucent red, and tiles them at a readable size so overlaps are obvious.
python3 qa_sheet.py reel.mp4 [out.jpg] [n_frames=24]  ->  look at the sheet with the Read tool, every frame."""
import subprocess, sys, os, json
import numpy as np, cv2
src = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(src)[0] + "_qa.jpg"
n = int(sys.argv[3]) if len(sys.argv) > 3 else 24
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                           capture_output=True, text=True).stdout)
tiles = []
for i in range(n):
    t = 0.4 + i * (dur - 0.8) / (n - 1)
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-ss", f"{t:.2f}", "-i", src, "-frames:v", "1", "-f", "rawvideo",
                          "-pix_fmt", "bgr24", "-s", "1080x1920", "-"], capture_output=True).stdout
    if len(raw) < 1080 * 1920 * 3:
        continue
    im = np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3).copy()
    ov = im.copy()
    for (x0, y0, x1, y1) in ((950, 940, 1080, 1460), (0, 1400, 1080, 1920), (0, 0, 1080, 190)):
        cv2.rectangle(ov, (x0, y0), (x1, y1), (40, 40, 230), -1)
    im = cv2.addWeighted(ov, 0.22, im, 0.78, 0)
    sm = cv2.resize(im, (400, 711), interpolation=cv2.INTER_AREA)
    cv2.putText(sm, f"{t:.1f}s", (8, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
    tiles.append(sm)
while len(tiles) % 6:
    tiles.append(np.zeros_like(tiles[0]))
rows = [np.hstack(tiles[i:i + 6]) for i in range(0, len(tiles), 6)]
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 82])
print("QA SHEET", out, len(tiles), "frames. Red = Instagram UI. Check every frame against explainer/QA.md.")

# ---- motion check (owner, 16 Dec 2026: "I want the animations to be very good"): flag dead stretches.
# Samples the reel at 6 fps (small greyscale), measures how much the picture changes, and lists every span of
# 1.5 s or more where almost nothing moves. Each one must get motion (camera drift, character action, particles,
# a counting number, a drawing line) before the reel can pass.
cmd = ["ffmpeg", "-v", "quiet", "-i", src, "-vf", "fps=6,scale=135:240,format=gray", "-f", "rawvideo", "-"]
raw = subprocess.run(cmd, capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8)
nfr = len(fr) // (135 * 240)
fr = fr[: nfr * 135 * 240].reshape(nfr, 240, 135).astype(np.int16)
diff = [float(np.abs(fr[i] - fr[i - 1]).mean()) for i in range(1, nfr)]
dead, start = [], None
for i, d in enumerate(diff):
    t = (i + 1) / 6
    if d < 0.35:
        start = t if start is None else start
    else:
        if start is not None and t - start >= 1.5:
            dead.append((round(start, 1), round(t, 1)))
        start = None
if start is not None and nfr / 6 - start >= 1.5:
    dead.append((round(start, 1), round(nfr / 6, 1)))
avg = sum(diff) / max(1, len(diff))
print(f"MOTION avg change {avg:.2f} per frame; still spans >= 1.5 s: {dead if dead else 'none'}")
print("MOTION " + ("PASS" if not dead else "FAIL: add movement in those spans, re render, run again"))
