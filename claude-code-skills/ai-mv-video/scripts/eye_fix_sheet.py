# 2칸 시트 오른쪽 얼굴 칸의 눈을 확정 정면에 맞춘다. 생성 없음·크레딧 0.
# 2026-11-23 "눈이 좀 안닮은거 같어" → "눈동자 색땜에 그것만이 아닌거 같은데" — 홍채 색 + 윗꺼풀 덮임·흰자 노출·반사광도 다름.
# mode iris = 홍채 색만(iris_match), mode eyes = 확정 사진 눈 부위(꺼풀·속눈썹 포함, 눈썹 제외)를 랜드마크로 정렬해 옮겨 붙임
# 사용: python eye_fix_sheet.py 기준정면.png 시트.png 출력.png iris|eyes
import sys, os, subprocess, numpy as np, cv2
sys.path.insert(0, r"C:/Users/PSH/dev/facefusion/asura")
from face_score import LM, mp
rd = lambda p: cv2.imdecode(np.fromfile(p, np.uint8), cv2.IMREAD_COLOR)
ref_p, sheet_p, out_p, mode = sys.argv[1:5]
S = rd(sheet_p); H, W = S.shape[:2]
g = cv2.cvtColor(S, cv2.COLOR_BGR2GRAY).astype(int); fg = np.abs(g - np.median(g[:20])) > 30
cols = fg.sum(0); gap = min(range(int(W * .3), int(W * .6)), key=lambda x: cols[x])   # check_sheet.py 와 같은 칸 경계
F = S[:, gap:].copy()


def lm(img):
    h, w = img.shape[:2]
    r = LM.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(img, cv2.COLOR_BGR2RGB)))
    return np.array([(q.x * w, q.y * h) for q in r.face_landmarks[0]], np.float32)


if mode == "iris":
    tmp_in, tmp_out = out_p + ".f.png", out_p + ".g.png"
    cv2.imencode(".png", F)[1].tofile(tmp_in)
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "iris_match.py"), ref_p, tmp_in, tmp_out], check=True)
    F = rd(tmp_out); os.remove(tmp_in); os.remove(tmp_out)
else:
    R = rd(ref_p); PR, PF = lm(R), lm(F)
    # 눈 주변 고정점(눈꺼풀·눈 안쪽/바깥끝·눈 밑)으로 닮음변환 — 눈썹은 맞추지 않음
    idx = [33, 133, 159, 145, 160, 144, 158, 153, 362, 263, 386, 374, 385, 380, 387, 373, 468, 473, 6, 168]
    M, _ = cv2.estimateAffinePartial2D(PR[idx], PF[idx], method=cv2.LMEDS)
    Rw = cv2.warpAffine(R, M, (F.shape[1], F.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    m = np.zeros(F.shape[:2], np.uint8)
    for lid in ([33, 246, 161, 160, 159, 158, 157, 173, 133, 155, 154, 153, 145, 144, 163, 7],
                [263, 466, 388, 387, 386, 385, 384, 398, 362, 382, 381, 380, 374, 373, 390, 249]):
        pts = PF[lid]; c = pts.mean(0)
        pts = c + (pts - c) * [1.35, 2.3]                 # 윗꺼풀 주름·눈 밑까지, 눈썹엔 안 닿게
        cv2.fillPoly(m, [pts.astype(np.int32)], 255)
    iod = float(np.linalg.norm(PF[133] - PF[362]))
    a = cv2.GaussianBlur(m, (0, 0), iod * .06).astype(float)[..., None] / 255
    # 피부 톤 차이만 맞춤: 마스크 테두리 링에서 LAB 평균 차이를 옮김
    ring = (cv2.dilate(m, np.ones((15, 15), np.uint8)) > 0) & (m == 0)
    lr = cv2.cvtColor(Rw, cv2.COLOR_BGR2LAB).astype(float); lf = cv2.cvtColor(F, cv2.COLOR_BGR2LAB).astype(float)
    lr += lf[ring].mean(0) - lr[ring].mean(0)
    Rw = cv2.cvtColor(np.clip(lr, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
    F = (Rw * a + F * (1 - a)).astype(np.uint8)
S[:, gap:] = F
cv2.imencode(".png", S)[1].tofile(out_p)
cv2.imencode(".png", F)[1].tofile(out_p[:-4] + "_face.png")
print("SAVED", out_p)
