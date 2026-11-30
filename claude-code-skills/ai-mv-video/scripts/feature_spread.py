# 전신 칸 작은 얼굴의 눈·코·입이 가운데로 몰린 것을 확정 정면 배치로 펴 준다(리퀴파이식 미세 왜곡, 픽셀 이식 없음, 크레딧 0).
# 2026-11-23 "모여라 눈코입이여" — 전신 칸 눈 간격/얼굴폭 0.443(실제 0.462), 입 폭 0.369(0.395): 얼굴은 큰데 이목구비가 몰림.
# 방법: 확정 정면 랜드마크를 시트 얼굴 윤곽(OVAL)에 맞춰 정렬 → 이목구비 점의 목표 위치와 현재 위치 차이를 가우시안 보간한 변위장으로 remap. 윤곽은 고정.
# 사용: python feature_spread.py 확정정면.png 시트.png 출력.png
import sys, numpy as np, cv2
sys.path.insert(0, r"C:/Users/PSH/dev/facefusion/asura")
from face_score import LM, mp
rd = lambda p: cv2.imdecode(np.fromfile(p, np.uint8), cv2.IMREAD_COLOR)
OVAL = [10, 338, 297, 332, 284, 251, 389, 356, 454, 323, 361, 288, 397, 365, 379, 378, 400, 377, 152, 148, 176, 149, 150, 136, 172, 58, 132, 93, 234, 127, 162, 21, 54, 103, 67, 109]
FEAT = [33, 133, 159, 145, 362, 263, 386, 374, 468, 473, 70, 105, 107, 336, 334, 300, 168, 6, 1, 4, 98, 327, 61, 291, 13, 14, 0, 17]
def lm(img):
    h, w = img.shape[:2]; r = LM.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(img, cv2.COLOR_BGR2RGB)))
    return np.array([(q.x * w, q.y * h) for q in r.face_landmarks[0]], np.float32)
ref_p, sheet_p, out_p = sys.argv[1:4]
S = rd(sheet_p); H, W = S.shape[:2]
g = cv2.cvtColor(S, cv2.COLOR_BGR2GRAY).astype(int); fg = np.abs(g - np.median(g[:20])) > 30
cols = fg.sum(0); gap = min(range(int(W * .3), int(W * .6)), key=lambda x: cols[x])
fL = fg[:, :gap]; top = np.where(fL.sum(1) > 3)[0][0]; c = np.where(fL[top:top + int(H * .2)].any(0))[0]
x0, y0, x1, y1 = max(0, c.min() - 40), max(0, top - 20), c.max() + 40, top + int(H * .2)
K = 4; big = cv2.resize(S[y0:y1, x0:x1], None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC)
PG, PR = lm(big), lm(rd(ref_p))
M, _ = cv2.estimateAffinePartial2D(PR[OVAL], PG[OVAL])            # 실제 얼굴을 시트 윤곽 크기·위치에 맞춤
T = cv2.transform(PR[None], M)[0]
src = np.vstack([PG[FEAT], PG[OVAL]]); dsp = np.vstack([T[FEAT] - PG[FEAT], np.zeros((len(OVAL), 2))])
nose = [FEAT.index(i) for i in (1, 4, 98, 327)]; keep = dsp[nose, 1].copy(); dsp[:, 1] = 0; dsp[nose, 1] = keep  # 코끝만 세로도(눈-코 0.261 vs 실제 0.279)                                             # 세로 간격은 실제와 1~2%만 달라 손대지 않음(세로까지 펴면 눈-입 0.450 으로 과보정, 2026-11-23)
fw = float(np.linalg.norm(PG[234] - PG[454])); sig = fw * .12
h, w = big.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
num = np.zeros((h, w, 2), np.float32); den = np.full((h, w), 1e-6, np.float32)
for (px, py), dv in zip(src, dsp):
    k = np.exp(-((xx - px) ** 2 + (yy - py) ** 2) / (2 * sig ** 2)); num += k[..., None] * dv; den += k
D = num / den[..., None]
inside = np.zeros((h, w), np.uint8); cv2.fillConvexPoly(inside, cv2.convexHull(PG[OVAL].astype(np.int32)), 255)
D *= cv2.GaussianBlur(inside, (0, 0), fw * .05)[..., None] / 255.0      # 윤곽 밖은 0
out = cv2.remap(big, xx - D[..., 0], yy - D[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
print("최대 이동 %.1fpx(원본 %.1fpx)" % (np.abs(D).max(), np.abs(D).max() / K))
S[y0:y1, x0:x1] = cv2.resize(out, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
cv2.imencode(".png", S)[1].tofile(out_p); print("SAVED", out_p)
