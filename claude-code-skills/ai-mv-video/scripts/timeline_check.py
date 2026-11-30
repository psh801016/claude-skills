# 편집본의 실제 컷 시각이 계획 시각과 맞는지 검사(누적 밀림 잡기). 사용: python timeline_check.py 편집본.mp4 99.869 115.38 ...
# 2026-11-29 사고: 컷마다 길이를 따로 반올림해 88컷에서 1초 넘게 밀려 립싱크가 전부 어긋남. 통과 = 모든 경계 ±1프레임. 끝 줄 TIMELINE_OK/FAIL
import cv2, numpy as np, sys
v = sys.argv[1]; want = [float(x) for x in sys.argv[2:]]
cap = cv2.VideoCapture(v); fps = cap.get(5); prev = None; d = []
while True:
    ok, f = cap.read()
    if not ok: break
    g = cv2.cvtColor(cv2.resize(f, (160, 90)), cv2.COLOR_BGR2GRAY).astype(float)
    d.append(0 if prev is None else np.mean(np.abs(g - prev))); prev = g
d = np.array(d); bad = 0
for w in want:
    i = int(round(w * fps)); lo, hi = max(1, i - 15), min(len(d), i + 16)
    j = lo + int(np.argmax(d[lo:hi])); off = j - i
    print(f"계획 {w:8.3f}s  실제 컷 {j / fps:8.3f}s  차이 {off:+d}프레임")
    bad += abs(off) > 1
print("TIMELINE_OK" if bad == 0 else "TIMELINE_FAIL")
