# 업스케일이 얼굴·머리 형태를 바꾸지 않았는지 재는 점검. UPSCALE_FACE_OK 없으면 업스케일본을 쓰지도 보내지도 않는다.
# 사고 배경: 2026-11-26 Rewind 후렴1 — ASURA님 "업스케일 할 때 내 얼굴 형태 머리 전체 다 나여야 한다, 또 돈지랄 하게 만들지 마라".
#   생성형 업스케일은 작은 얼굴을 새로 그려 다른 사람이 된다. 충실한 업스케일은 원래 크기로 줄이면 원본과 거의 같아야 한다.
# 방법: 업스케일본을 원본 크기로 줄여 같은 프레임끼리 머리 영역(포즈 코·귀·어깨로 잡은 상자) SSIM 을 잰다.
# 사용: <포즈 venv python> upscale_face_check.py <원본480.mp4> <업스케일.mp4> [기준 SSIM 0.90]
import sys, os, cv2, numpy as np

def ssim(a, b):
    a, b = a.astype(np.float64), b.astype(np.float64)
    k = lambda x: cv2.GaussianBlur(x, (11, 11), 1.5)
    ma, mb = k(a), k(b); va, vb, cv = k(a * a) - ma * ma, k(b * b) - mb * mb, k(a * b) - ma * mb
    c1, c2 = 6.5025, 58.5225
    return float((((2 * ma * mb + c1) * (2 * cv + c2)) / ((ma * ma + mb * mb + c1) * (va + vb + c2))).mean())

def head_box(lm, W, H):
    xs = [lm[i].x * W for i in (0, 7, 8, 11, 12)]; ys = [lm[i].y * H for i in (0, 7, 8)]
    cx, cy = lm[0].x * W, np.mean(ys); s = max(abs(lm[7].x - lm[8].x) * W, abs(lm[11].x - lm[12].x) * W * 0.6, 12) * 1.8
    x0, y0 = int(max(cx - s, 0)), int(max(cy - s * 1.2, 0))
    return x0, y0, int(min(cx + s, W)), int(min(cy + s * 0.9, H))

def demo():
    rng = np.random.default_rng(0); a = (rng.random((60, 60)) * 255).astype(np.uint8)
    assert ssim(a, a) > 0.99
    assert ssim(a, np.roll(a, 7, 1)) < 0.5

if __name__ == "__main__":
    demo()
    import mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    det = vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(
        model_asset_path=os.environ.get("POSE_MODEL", r"C:\Users\PSH\dev\rewind-mv\pose\pose_landmarker_full.task")),
        running_mode=vision.RunningMode.IMAGE, num_poses=1))
    src, up = cv2.VideoCapture(sys.argv[1]), cv2.VideoCapture(sys.argv[2])
    thr = float(sys.argv[3]) if len(sys.argv) > 3 else 0.90
    n = int(src.get(cv2.CAP_PROP_FRAME_COUNT)); scores = []
    for i in np.linspace(0, n - 2, 12).astype(int):
        src.set(cv2.CAP_PROP_POS_FRAMES, i); up.set(cv2.CAP_PROP_POS_FRAMES, i)
        ok1, a = src.read(); ok2, b = up.read()
        if not (ok1 and ok2): continue
        H, W = a.shape[:2]; b = cv2.resize(b, (W, H), interpolation=cv2.INTER_AREA)
        r = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(a, cv2.COLOR_BGR2RGB)))
        if not r.pose_landmarks: continue
        x0, y0, x1, y1 = head_box(r.pose_landmarks[0], W, H)
        if x1 - x0 < 10 or y1 - y0 < 10: continue
        s = ssim(cv2.cvtColor(a[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY), cv2.cvtColor(b[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY))
        scores.append(s); print("frame", i, "head SSIM %.3f" % s)
    if not scores: print("UPSCALE_FACE_FAIL 머리를 못 찾음"); sys.exit(1)
    worst = min(scores); print("worst %.3f mean %.3f" % (worst, np.mean(scores)))
    print("UPSCALE_FACE_OK" if worst >= thr else "UPSCALE_FACE_FAIL 얼굴이 바뀜 - 쓰지 말 것")
