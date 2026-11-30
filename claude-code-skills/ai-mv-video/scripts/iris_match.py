# 시트 얼굴의 홍채 색(LAB 평균)만 확정 정면과 맞춘다. 생성 없음·크레딧 0. 2026-11-23 "눈이 좀 안닮은거 같어" — 모양은 같고 홍채가 19~30% 어두웠음(확정본 연갈색).
# 사용: python iris_match.py 기준정면.png 시트얼굴.png 출력.png
import sys, numpy as np, cv2
sys.path.insert(0, r"C:/Users/PSH/dev/facefusion/asura")
from face_score import LM, mp
def load(p):
    img = cv2.imdecode(np.fromfile(p, np.uint8), cv2.IMREAD_COLOR); h, w = img.shape[:2]
    P = np.array([(q.x * w, q.y * h) for q in LM.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(img, cv2.COLOR_BGR2RGB))).face_landmarks[0]])
    m = np.zeros((h, w), np.uint8)
    for c, (a, b), lid in ((468, (469, 471), [33, 246, 161, 160, 159, 158, 157, 173, 133, 155, 154, 153, 145, 144, 163, 7]),
                           (473, (474, 476), [263, 466, 388, 387, 386, 385, 384, 398, 362, 382, 381, 380, 374, 373, 390, 249])):
        ci = np.zeros_like(m); cv2.circle(ci, tuple(map(int, P[c])), int(np.linalg.norm(P[a] - P[b]) / 2), 255, -1)
        ey = np.zeros_like(m); cv2.fillPoly(ey, [P[lid].astype(np.int32)], 255)
        m |= ci & ey                                              # 꺼풀 안쪽 홍채만
    return img, m
R, mr = load(sys.argv[1]); S, ms = load(sys.argv[2])
lr = cv2.cvtColor(R, cv2.COLOR_BGR2LAB).astype(float); ls = cv2.cvtColor(S, cv2.COLOR_BGR2LAB).astype(float)
shift = lr[mr > 0].mean(0) - ls[ms > 0].mean(0)
# 동공·하이라이트는 남기고 홍채 테만: 너무 어두운(동공)·너무 밝은(반사) 픽셀은 덜 옮김
L = ls[:, :, 0]; wgt = (cv2.GaussianBlur(ms, (0, 0), 1.5) / 255.0) * np.clip((L - 25) / 20, 0, 1) * np.clip((200 - L) / 40, 0, 1)
out = np.clip(ls + shift * wgt[..., None], 0, 255).astype(np.uint8)
cv2.imencode(".png", cv2.cvtColor(out, cv2.COLOR_LAB2BGR))[1].tofile(sys.argv[3])
print("LAB 이동", np.round(shift, 1), "SAVED", sys.argv[3])
