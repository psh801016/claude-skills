# 춤 박자 맞춤(생성 0·크레딧 0): 동작 히트 프레임을 가장 가까운 박자로 옮기는 구간별 속도 보정(0.75~1.33배).
# 2026-11-23 Rewind — 곡을 들려줘도 Seedance 춤 히트-박자 일치 39%(무작위와 같음) 실측 → 편집에서 맞춘다.
# 사용: python beat_warp.py 영상.mp4 박자격자.csv 곡시작초 출력.mp4 (소리 없음, 곡은 따로 입힘). 끝 줄 BEAT_WARP_OK
import sys, csv, numpy as np, cv2
vid, grid, t0, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
cap = cv2.VideoCapture(vid); fps = cap.get(cv2.CAP_PROP_FPS); F = []
while True:
    ok, f = cap.read()
    if not ok: break
    F.append(f)
g = [cv2.GaussianBlur(cv2.cvtColor(cv2.resize(f, (320, 180)), cv2.COLOR_BGR2GRAY), (5, 5), 0).astype(float) for f in F]
m = np.array([0] + [np.abs(g[i] - g[i - 1]).mean() for i in range(1, len(g))]); acc = np.abs(np.diff(m, prepend=m[0]))
hits = [i / fps for i in range(2, len(acc) - 2) if acc[i] == acc[i - 2:i + 3].max() and acc[i] > acc.mean() + acc.std()]
with open(grid, encoding="utf-8") as fh:
    beats = np.array([float(r[1]) for r in csv.reader(fh) if r and r[0].isdigit()]) - t0
dur = len(F) / fps
src, dst = [0.0], [0.0]                       # 원본 시각 → 출력 시각 대응점
for h in hits:
    b = beats[np.abs(beats - h).argmin()]
    ds, dd = h - src[-1], b - dst[-1]
    if ds > 0.2 and dd > 0 and 0.75 <= dd / ds <= 1.33:
        src.append(h); dst.append(b)
src.append(dur); dst.append(dst[-1] + (dur - src[-2]))
n_out = int(dst[-1] * fps)
w = cv2.VideoWriter(out, cv2.VideoWriter_fourcc(*"mp4v"), fps, (F[0].shape[1], F[0].shape[0]))
for k in range(n_out):
    s = np.interp(k / fps, dst, src)
    w.write(F[min(int(round(s * fps)), len(F) - 1)])
w.release()
print(f"anchors={len(src) - 2}/{len(hits)} hits moved to beats, out={n_out / fps:.2f}s")
print("BEAT_WARP_OK")
