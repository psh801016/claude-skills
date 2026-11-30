# 전신 칸 체형을 표준 인체 비율(Drillis & Contini 1966, Winter 'Biomechanics' 표: 키 H 대비)과 비교. 생성 전 분석용, 크레딧 0.
# 2026-11-22 "몸 덩치가 너무 크다, 사람 실제 비율에 맞추라, 키 178" / "자꾸 엉뚱하게 크레딧 소모, 꼼꼼히 분석하고 진행"
# 표준: 정수리~턱 0.130H, 어깨 폭 0.259H, 가슴 폭 0.174H, 엉덩이 폭 0.191H, 어깨 높이 0.818H
# 사용: python body_ratio.py <시트.png> [머리카락 두께 cm, 기본 3] → 부위별 실측/표준 비율과 178cm 환산 cm
import sys, numpy as np, cv2
sys.path.insert(0, r"C:/Users/PSH/dev/facefusion/asura")
from nose_lift import landmarks
p = sys.argv[1]; hair_cm = float(sys.argv[2]) if len(sys.argv) > 2 else 3.0
S = cv2.imdecode(np.fromfile(p, np.uint8), cv2.IMREAD_COLOR); H, W = S.shape[:2]
g = cv2.cvtColor(S, cv2.COLOR_BGR2GRAY).astype(int); fg = np.abs(g - np.median(g[:20])) > 30
# 칸 경계 = 가장 밝은 세로 흰 선(사람 없는 배경 열을 경계로 잘못 잡던 문제, 2026-11-22 hf_6)
cm_ = g.mean(0); gap = int(W * .35) + int(np.argmax(cm_[int(W * .35):int(W * .65)])) - 3
f = fg[:, :gap].copy(); f[:, :20] = 0; f[:, -20:] = 0
n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(f.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)))
i = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); bx0, bx1 = st[i, 0], st[i, 0] + st[i, 2]
# 얼굴 피부가 배경과 밝기가 비슷해 머리카락이 몸과 떨어진 덩어리가 된다 → 몸 가로 범위 안 덩어리는 다 합침
keep = [j for j in range(1, n) if st[j, cv2.CC_STAT_AREA] > 200 and bx0 <= st[j, 0] + st[j, 2] / 2 <= bx1]
f = np.isin(lab, keep) & f
rows = np.where(f.sum(1) > 2)[0]; top, sole = rows[0], rows[-1]
# 얼굴 랜드마크(작아서 4배 확대)
c = np.where(f[top:top + int(H * .22)].any(0))[0]; x0, y0 = c.min() - 40, max(0, top - 20)
crop = S[y0:top + int(H * .22), x0:c.max() + 40]
for sc in (4, 3, 5, 2):                                   # 얼굴 크기에 따라 랜드마크가 못 찾는 배율이 있어 차례로 시도
    try:
        P = landmarks(cv2.resize(crop, None, fx=sc, fy=sc, interpolation=cv2.INTER_CUBIC)) / sc + [x0, y0]; break
    except IndexError:
        continue
chin = P[152][1]
wid = lambda y: (np.ptp(np.where(f[int(y)])[0]) if f[int(y)].any() else 0)
stature_px = sole - top                                   # 머리카락 위부터 발바닥
cm = 178.0 / (stature_px * 178.0 / (178.0 + hair_cm))     # 머리카락 두께만큼 빼고 178cm 로 환산한 cm/px
skull_top = top + hair_cm / cm
Hpx = sole - skull_top
# 어깨: 턱 아래에서 실루엣 폭이 처음 크게 늘어 최대가 되는 줄(삼각근), 엉덩이: 허리(최소폭) 아래 최대폭
ys = np.arange(int(chin), int(chin + 0.35 * Hpx))
sh_y = ys[np.argmax([wid(y) for y in ys[: int(0.12 * Hpx)]])]
# 엉덩이 높이엔 손·팔이 붙어 실루엣 폭이 부풀므로 청바지 색(어둡고 푸른)만 잰다
b, gg, r = [S[:, :gap, i].astype(int) for i in range(3)]
jeans = (b > r + 8) & (b < 140) & f
mid = np.arange(int(skull_top + 0.45 * Hpx), int(skull_top + 0.56 * Hpx))
hip_w = max((np.ptp(np.where(jeans[y])[0]) if jeans[y].sum() > 10 else 0) for y in mid)
std = {"정수리~턱": (chin - skull_top, 0.130), "어깨 폭(삼각근)": (wid(sh_y), 0.259), "엉덩이 폭": (hip_w, 0.191)}
print(p)
for k, (px, r) in std.items():
    print("  %-14s 실측 %.3fH (%.1fcm)  표준 %.3fH (%.1fcm)  차이 %+.0f%%" % (k, px / Hpx, px * cm, r, r * 178, (px / Hpx / r - 1) * 100))
print("  키/머리(머리카락 제외) %.2f  (표준 %.2f)" % (Hpx / (chin - skull_top), 1 / 0.130))
