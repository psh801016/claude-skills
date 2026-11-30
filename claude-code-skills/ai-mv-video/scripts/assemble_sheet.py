# 의상 시트 조립(생성 없음·크레딧 0): [확정 얼굴 칸 | 전신 앞(얼굴 지움) | 전신 뒤], 회색 바탕.
# 2026-11-23 Rewind — ai-mv-video 반려표 45(회색 바탕·3칸·전신 앞 얼굴 지움: 얼굴이 두 곳이면 컷마다 다른 얼굴을 고름).
# 얼굴 칸은 눈 보정 확정 시트(confirmed_sheet.png 오른쪽)를 그대로 쓴다 — 새 얼굴 생성 금지.
# 사용: python assemble_sheet.py <의상 앞뒤 2인물.png> <출력.png>  → 끝 줄 SHEET_ASSEMBLED
import sys, numpy as np, cv2
sys.path.insert(0, r"C:/Users/PSH/dev/facefusion/asura")
from face_score import LM, mp

rd = lambda p: cv2.imdecode(np.fromfile(p, np.uint8), cv2.IMREAD_COLOR)
CONF = r"C:/Users/PSH/dev/facefusion/asura/newhair_20261117/hairfix/sheet_v/confirmed_sheet.png"
H, PW, GAP = 1664, 880, 8                                      # 패널 높이·폭, 흰 구분선


def figure_box(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(int)
    fg = np.abs(g - np.median(g[:30])) > 25
    fg = cv2.morphologyEx(fg.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)) > 0
    ys, xs = np.where(fg)
    return xs.min(), ys.min(), xs.max(), ys.max()


def panel(img, bg):
    # 인물을 오려내지 않고 원본 배경째 잘라 옮긴다 — 2026-11-23 첫 조립에서 밝기 차 마스크가 흰 셔츠·목 피부를
    # 배경으로 지워 구멍이 났음. 칸 바깥 여백만 원본 배경색으로 채움
    x0, y0, x1, y1 = figure_box(img)
    s = (H * 0.92) / (y1 - y0 + 1)
    big = cv2.resize(img, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    cx, top = int((x0 + x1) / 2 * s), int(y0 * s) - int(H * 0.04)
    own = np.median(img[:30].reshape(-1, 3), 0).astype(np.uint8)
    pad = np.full((big.shape[0] + 2 * H, big.shape[1] + 2 * PW, 3), own, np.uint8)
    pad[H:H + big.shape[0], PW:PW + big.shape[1]] = big
    return pad[H + top:H + top + H, PW + cx - PW // 2:PW + cx - PW // 2 + PW].copy()


def erase_face(P, bg):
    # 얼굴(눈썹~턱)을 바탕 회색 타원으로 덮음. 작아서 3배 키워 찾음
    top = P[:int(P.shape[0] * 0.22)]                          # 머리 부근만 잘라 배율을 바꿔 가며 찾음(후드·체인이 있으면 3배에서 놓침)
    for sc in (3, 4, 2, 5, 6):
        big = cv2.resize(top, None, fx=sc, fy=sc, interpolation=cv2.INTER_CUBIC)
        r = LM.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(big, cv2.COLOR_BGR2RGB)))
        if r.face_landmarks:
            break
    assert r.face_landmarks, "전신 앞 칸에서 얼굴을 못 찾음"
    pts = np.array([(q.x * big.shape[1] / sc, q.y * big.shape[0] / sc) for q in r.face_landmarks[0]], np.float32)
    x0, y0 = pts.min(0); x1, y1 = pts.max(0)
    c = ((x0 + x1) / 2, (y0 + y1) / 2 - (y1 - y0) * 0.05)
    m = np.zeros(P.shape[:2], np.uint8)
    cv2.ellipse(m, (int(c[0]), int(c[1])), (int((x1 - x0) * 0.62), int((y1 - y0) * 0.68)), 0, 0, 360, 255, -1)
    a = cv2.GaussianBlur(m, (0, 0), 4).astype(float)[..., None] / 255
    fill = np.full_like(P, np.median(P[:30].reshape(-1, 3), 0).astype(np.uint8))   # 그 칸 자신의 배경색
    return (fill * a + P * (1 - a)).astype(np.uint8)


src, out = sys.argv[1], sys.argv[2]
S = rd(src); w = S.shape[1]
C = rd(CONF); bg = np.median(C[:40, :40].reshape(-1, 3), 0).astype(np.uint8)
front, back = panel(S[:, :w // 2], bg), panel(S[:, w // 2:], bg)
front = erase_face(front, bg)
# 얼굴 칸: 확정 시트 오른쪽 칸을 머리~턱 아래까지만 잘라 칸 크기로(옷 목선이 의상과 섞이지 않게)
cw = C.shape[1]; F = C[:, int(cw * 0.505):]
fh = int(F.shape[0] * 0.80)                                    # 아래 20%(티셔츠 목선) 제외
F = F[:fh]
s = H / fh; F = cv2.resize(F, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
fx0 = (F.shape[1] - 1100) // 2; F = F[:, max(0, fx0):max(0, fx0) + 1100]
sheet = np.full((H, F.shape[1] + 2 * PW + 2 * GAP, 3), 255, np.uint8)
sheet[:, :F.shape[1]] = F
sheet[:, F.shape[1] + GAP:F.shape[1] + GAP + PW] = front
sheet[:, F.shape[1] + 2 * GAP + PW:] = back
cv2.imencode(".png", sheet)[1].tofile(out)
print("SAVED", out, sheet.shape[1], "x", sheet.shape[0])
print("SHEET_ASSEMBLED")
