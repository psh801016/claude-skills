# 클립 시작 멈춤 길이 측정: 처음으로 움직임(프레임 차 평균)이 기준을 넘는 시각. 사용: python start_still.py a.mp4 b.mp4 ...
# 2026-11-29 반려 "춤추는 동작이 처음 시작할 때 멈췄다가 시작해" — Seedance 는 시작 사진에서 0.2~0.6초 정지 후 움직임
import cv2, numpy as np, sys
def still(v, thr=1.2):
    cap = cv2.VideoCapture(v); fps = cap.get(5) or 24; prev = None; i = 0; m = []
    while i < fps * 2:
        ok, f = cap.read()
        if not ok: break
        g = cv2.cvtColor(cv2.resize(f, (160, 90)), cv2.COLOR_BGR2GRAY).astype(float)
        if prev is not None: m.append(np.mean(np.abs(g - prev)))
        prev = g; i += 1
    base = np.median(m[int(fps):]) if len(m) > fps else max(m)
    for k, x in enumerate(m):
        if x > max(thr, base * 0.5): return round((k + 1) / fps, 2)
    return round(len(m) / fps, 2)
if __name__ == "__main__":
    for v in sys.argv[1:]: print(f"{still(v):5.2f}s  {v.split('/')[-1]}")
