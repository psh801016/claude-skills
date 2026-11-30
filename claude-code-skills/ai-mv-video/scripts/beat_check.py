# 춤 박자 실측(생성 0): 프레임 움직임 정점(동작이 '딱' 꺾이는 순간) vs 박자격자. 끝 줄 BEAT_CHECK
# 사용: python beat_check.py 영상.mp4 박자격자.csv 곡시작초 [영상앞자름초]
import sys, csv, numpy as np, cv2
vid, grid, t0 = sys.argv[1], sys.argv[2], float(sys.argv[3])
cut = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
cap = cv2.VideoCapture(vid); fps = cap.get(cv2.CAP_PROP_FPS); prev = None; m = []
while True:
    ok, f = cap.read()
    if not ok: break
    g = cv2.GaussianBlur(cv2.cvtColor(cv2.resize(f, (320, 180)), cv2.COLOR_BGR2GRAY), (5, 5), 0).astype(float)
    m.append(0 if prev is None else np.abs(g - prev).mean()); prev = g
m = np.array(m); acc = np.abs(np.diff(m, prepend=m[0]))          # 움직임 변화량 = 멈춤·히트
peaks = [i for i in range(2, len(acc) - 2) if acc[i] == acc[i - 2:i + 3].max() and acc[i] > acc.mean() + acc.std()]
pt = np.array(peaks) / fps - cut
with open(grid, encoding="utf-8") as fh:
    beats = np.array([float(r[1]) for r in csv.reader(fh) if r and r[0].isdigit()]) - t0
beats = beats[(beats >= 0) & (beats <= pt.max() + 1 if len(pt) else 10)]
off = np.array([(p - beats[np.abs(beats - p).argmin()]) for p in pt if p >= 0])
half = 60 / 117.5 / 2
print(f"hits={len(off)} median_off={np.median(off):+.3f}s within0.1s={np.mean(np.abs(off) < 0.1):.0%} (random~{0.2 / (2 * half):.0%})")
best = min(np.arange(-0.25, 0.26, 0.01), key=lambda s: np.mean(np.abs(((off - s) + half) % (2 * half) - half)))
o2 = ((off - best) + half) % (2 * half) - half
print(f"after shift {best:+.2f}s: within0.1s={np.mean(np.abs(o2) < 0.1):.0%}")
print("BEAT_CHECK")
