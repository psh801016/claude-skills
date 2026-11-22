# 천장 깊이선(루버 홈·LED 줄)이 렌더 깊이 소실점으로 모이는지 — 2026-11-19 토양 회의실: GPT 가 밑그림 루버를 자기 투시로 다시 그려 1.6~2.5° 어긋났다.
# 판정: median ≤1° 통과(밑그림 자체 0.09°). 실패면 프롬프트에 PERSPECTIVE LOCK 문구로 재생성해 통과 후보를 고른다.
# 천장 깊이선(루버 홈·LED 줄)이 렌더 깊이 소실점으로 모이는지. 사용: python ceil_vp.py <정합된결과> <알파> <vpx> <vpy>
import sys, numpy as np, cv2
from PIL import Image
g = cv2.cvtColor(np.asarray(Image.open(sys.argv[1]).convert("RGB")), cv2.COLOR_RGB2GRAY)
al = np.asarray(Image.open(sys.argv[2]).convert("L")); vp = np.array([float(sys.argv[3]), float(sys.argv[4])])
e = cv2.Canny(g, 40, 120); e[cv2.dilate((al > 10).astype(np.uint8), np.ones((15, 15), np.uint8)) > 0] = 0
L = cv2.HoughLinesP(e, 1, np.pi / 720, 60, minLineLength=120, maxLineGap=6)
errs = []
for x1, y1, x2, y2 in (L[:, 0] if L is not None else []):
    d = np.array([x2 - x1, y2 - y1], float); m = np.array([(x1 + x2) / 2, (y1 + y2) / 2]); t = vp - m
    a = np.degrees(np.arccos(abs(d @ t) / np.linalg.norm(d) / np.linalg.norm(t)))
    if a < 12: errs.append(a)
errs = np.array(errs)
print(f"CEIL_VP n={len(errs)} median={np.median(errs) if len(errs) else -1:.2f}deg p90={np.percentile(errs,90) if len(errs) else -1:.2f}")
