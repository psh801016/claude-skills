# GPT 가 머리·몸을 한 번에 그린 사진에, 얼굴 안쪽(눈썹~턱)만 확정본에서 가져와 GPT 머리 크기에 맞춰 붙인다.
# 2026-11-19 "저게 사람으로 보이냐" — 머리를 통째로 고정하고 몸을 따로 그리면(bodyext.py) 핀머리·긴 목·마네킹이 된다.
# 비율은 GPT 그림을 따르고, 닮음(눈·코·입·턱)만 확정본 픽셀로.
# 사용: python faceonly.py <확정본> <GPT결과> <출력>   → 머리폭:어깨폭 비율도 출력
import sys, numpy as np, cv2
sys.path.insert(0, r"C:/Users/PSH/dev/facefusion/asura")
from nose_lift import landmarks
OVAL = [10, 338, 297, 332, 284, 251, 389, 356, 454, 323, 361, 288, 397, 365, 379, 378, 400, 377, 152, 148, 176, 149, 150, 136, 172, 58, 132, 93, 234, 127, 162, 21, 54, 103, 67, 109]
STABLE = [33, 133, 362, 263, 1, 4, 61, 291, 152, 234, 454, 168, 6]
BROW = [70, 63, 105, 66, 107, 336, 296, 334, 293, 300]
rd = lambda p: cv2.imdecode(np.fromfile(p, np.uint8), cv2.IMREAD_COLOR)

ref_p, gen_p, out_p = sys.argv[1:4]
R = rd(ref_p); G = rd(gen_p); H, W = G.shape[:2]
PR = landmarks(R); PG = landmarks(G)
M, _ = cv2.estimateAffinePartial2D(PR[STABLE].astype(np.float32), PG[STABLE].astype(np.float32))
Rw = cv2.warpAffine(R, M, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
fw = float(np.linalg.norm(PG[234] - PG[454]))
# 얼굴 윤곽·구레나룻·귀는 GPT 그대로(통째로 붙이면 옆머리가 겹쳐 검은 얼룩, 볼 가장자리 이음새가 보임) → 윤곽을 중심 쪽으로 15% 줄인 안쪽만
ctr = PG[[1, 168]].mean(0)
inner = ctr + (PG[OVAL] - ctr) * 0.85
m = np.zeros((H, W), np.uint8)
cv2.fillConvexPoly(m, cv2.convexHull(inner.astype(np.int32)), 255)
m[:int(PG[BROW][:, 1].min() - fw * 0.04)] = 0
x, y, w, h = cv2.boundingRect(m)
# 푸아송 합성으로 피부 톤·조명을 GPT 쪽에 자연스럽게 맞춤
O = cv2.seamlessClone(Rw, G, m, (x + w // 2, y + h // 2), cv2.NORMAL_CLONE)
cv2.imencode(".png", O)[1].tofile(out_p)
# 비율 점검: 머리폭(귀 포함 ≈ 얼굴폭 1.15배) 대비 어깨폭(턱 아래 1.2 얼굴폭 높이에서 배경이 아닌 폭)
g = cv2.cvtColor(G, cv2.COLOR_BGR2GRAY).astype(int); bg = np.median(g[:30])
chin = PG[152][1]; y = int(chin + 1.2 * fw)
row = np.where(np.abs(g[y] - bg) > 25)[0]
sw = (row.max() - row.min()) if len(row) else 0
print(out_p, "align scale %.3f  head:shoulder 1:%.2f  head top->chin / image H %.3f" % (np.hypot(M[0, 0], M[0, 1]), sw / (fw * 1.15), (chin - np.where((g < bg - 60).sum(1) > 5)[0][0]) / H))
