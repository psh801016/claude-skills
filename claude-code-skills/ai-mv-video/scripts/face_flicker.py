# 얼굴 떨림(지지직) 측정: 얼굴 영역의 프레임 간 변화 ÷ 화면 전체 변화. 교체본이 원본보다 크게 높으면 얼굴만 떨리는 것.
# 2026-11-29 반려 "얼굴 지지직 한거 하지마라, ai티나는거 회사 씬에 많고" (FaceFusion 교체본). 사용: face_flicker.py a.mp4 b.mp4 ...
import sys, cv2, numpy as np
sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
from identity_scan import detect
for v in sys.argv[1:]:
    cap = cv2.VideoCapture(v); prev = None; r = []; box = None; i = 0
    while True:
        ok, f = cap.read()
        if not ok: break
        if i % 6 == 0 or box is None:
            k = detect(f)
            if k is not None:
                cx, cy = k[:, 0].mean(), k[:, 1].mean(); s = max(30, (k[:, 0].max() - k[:, 0].min()) * 1.6)
                box = (int(cx - s), int(cy - s), int(cx + s), int(cy + s))
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(float)
        if prev is not None and box:
            x0, y0, x1, y1 = [max(0, b) for b in box]
            fa = np.mean(np.abs(g[y0:y1, x0:x1] - prev[y0:y1, x0:x1])); al = np.mean(np.abs(g - prev)) + 1e-3
            r.append(fa / al)
        prev = g; i += 1
    print(f"{v.replace(chr(92), '/').split('/')[-1][:28]:28s} 얼굴떨림비 {np.median(r) if r else 0:5.2f}  상위10% {np.percentile(r, 90) if r else 0:5.2f}")
