# 군무 클립 관문: 리더(헬멧 없는 유일한 얼굴)의 가로 위치가 매 프레임 0.45~0.55 이고,
# 밝기가 첫 프레임 대비 15% 넘게 떨어지지 않는지 잰다.
# 배경: 2026-11-27 반려 "야 내가 가운데 있으라고 햇잖아"(리더가 좌우 이동, SKILL 220행),
#       "또 틀림"(밝은 흰 격납고가 1.5초부터 회색으로 어두워짐, SKILL 219행).
# 사용: python lead_center_check.py <clip.mp4> [--fps 4]
#   → 끝 줄 LEAD_CENTER_OK / LEAD_CENTER_FAIL (사유)
# 얼굴 검출 모델: C:/Users/PSH/dev/facefusion/asura/face_landmarker.task (dev/facefusion/.venv 파이썬으로 실행)
import sys, cv2, numpy as np, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions

MODEL = r"C:/Users/PSH/dev/facefusion/asura/face_landmarker.task"
X_LO, X_HI, DARK = 0.45, 0.55, 0.85


def check(path, fps=4.0):
    lm = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
        base_options=BaseOptions(model_asset_path=MODEL), num_faces=3))
    cap = cv2.VideoCapture(path); src = cap.get(cv2.CAP_PROP_FPS) or 24
    step = max(1, round(src / fps)); i = 0; xs, ys = [], []
    while True:
        ok, f = cap.read()
        if not ok: break
        if i % step == 0:
            ys.append(float(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).mean()))
            # 와이드 720p 는 얼굴이 20px 남짓이라 3배 확대 후 겹치는 타일로 찾는다.
            # ponytail: 가장 큰 얼굴 = 리더(크루는 헬멧). 맨얼굴 크루가 섞이면 오판 — 그땐 헬멧 반려가 먼저다.
            H, W = f.shape[:2]; g = cv2.resize(f, (W * 3, H * 3)); T = 720; cands = []
            for y0 in range(0, H * 3 - T + 1, T // 2):
                for x0 in range(0, W * 3 - T + 1, T // 2):
                    t = g[y0:y0 + T, x0:x0 + T]
                    for p in lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(t, cv2.COLOR_BGR2RGB))).face_landmarks:
                        cands.append(float(np.mean([q.x * T + x0 for q in p])) / (W * 3))
            # 헬멧 거울 유리가 얼굴로 잡히는 일이 있어(2026-11-28 실측 0.13·0.85 오검출),
            # 직전 리더 위치(처음은 시작 사진의 리더 = 화면 가운데 가정)에 가장 가까운 후보를 따라간다.
            prev = next((x for x in reversed(xs) if x is not None), 0.5)
            near = [c for c in cands if abs(c - prev) <= 0.08]  # 0.5초에 0.08 넘게 튀면 오검출로 본다
            xs.append(min(near, key=lambda c: abs(c - prev)) if near else None)
        i += 1
    return xs, ys


def verdict(xs, ys):
    seen = [x for x in xs if x is not None]
    if len(seen) < len(xs) * 0.5: return "LEAD_CENTER_FAIL (리더 얼굴이 절반 이상 프레임에서 안 보임)"
    off = [round(x, 2) for x in seen if not X_LO <= x <= X_HI]
    if off: return f"LEAD_CENTER_FAIL (가운데 벗어남 {len(off)}/{len(seen)}: {off[:6]})"
    if min(ys[1:] or ys) < ys[0] * DARK: return f"LEAD_CENTER_FAIL (밝기 {min(ys)/ys[0]:.2f}배로 떨어짐)"
    return "LEAD_CENTER_OK"


if __name__ == "__main__":
    xs, ys = check(sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 4.0)
    print("x:", [None if x is None else round(x, 2) for x in xs])
    print("밝기비:", [round(y / ys[0], 2) for y in ys])
    print(verdict(xs, ys))
