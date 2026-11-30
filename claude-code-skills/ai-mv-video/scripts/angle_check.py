# 멀티캠 각도 컷이 정말 다른 각도인지 재는 점검. 보내기 전에 돌리고 ANGLE_OK 없으면 보내지 않는다.
# 사고 배경: 2026-11-26 Rewind 후렴1 '3각도 뽑아' — 프롬프트로만 각도를 지시해 셋 다 정면 와이드로 나왔는데
#   눈으로만 보고 "각도가 다르다"며 보냄 → "야 다 정면이잖아", 168크레딧 낭비.
# 잰다: 같은 시각 프레임들에서 사람 크기(화면 높이 대비 키), 머리 높이(화면 위치), 어깨폭/키 비율(정면이면 넓고 옆이면 좁다).
#   + 빨간 빛 가로 중심(카메라가 옆으로 돌면 빨간 벽이 한쪽으로 몰린다 — 2026-11-26 옆모습 영상이 사람 지표만으로 FAIL 오판)
#   + 벽·바닥 경계선 높이(카메라 높이: 하이앵글이면 위로, 로우면 아래로 간다 — 2026-11-26 사람 비율만으로는 하이앵글 스틸을 못 가려 추가).
# 기준 클립과 비교해 네 값 중 하나라도 크게 다르지 않으면 '같은 각도'로 판정.
# 사용: <venv python> angle_check.py <기준.mp4> <각도1.mp4> [각도2.mp4 ...]
import sys, cv2, numpy as np

def wall_line(f):  # 위에서 아래로 내려가며 밝기가 가장 크게 떨어지는 줄 = 벽 아래 끝(바닥 시작), 화면 비율
    W = f.shape[1]; side = np.concatenate([f[:, :W // 4, 2], f[:, -W // 4:, 2]], 1)  # 사람이 없는 좌우 가장자리만
    g = cv2.GaussianBlur(side.astype(np.float32), (0, 0), 3).mean(1)
    H = len(g); w = max(H // 20, 3)
    d = [g[max(y - w, 0):y].mean() - g[y:y + w].mean() for y in range(w, H - w)]
    return (int(np.argmax(d)) + w) / H

def red_cx(f):  # 빨간 정도(R-max(G,B))로 가중한 가로 중심, 화면 비율
    r = np.clip(f[..., 2].astype(np.float32) - np.maximum(f[..., 1], f[..., 0]).astype(np.float32), 0, None)
    w = r.sum(0); return float((w * np.arange(len(w))).sum() / max(w.sum(), 1) / len(w))

def measure(path, model, times=(2, 5, 8, 11, 14)):
    import mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    det = vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(
        base_options=BaseOptions(model_asset_path=model), running_mode=vision.RunningMode.IMAGE, num_poses=1))
    cap, out = cv2.VideoCapture(path), []
    for t in times:
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read()
        if not ok: continue
        r = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(f, cv2.COLOR_BGR2RGB)))
        if not r.pose_landmarks: continue
        lm = r.pose_landmarks[0]; ys = [p.y for p in lm]
        h = max(ys) - min(ys)                                   # 화면 높이 대비 키(근접일수록 큼)
        sw = abs(lm[11].x - lm[12].x) * f.shape[1] / f.shape[0]  # 어깨폭(세로 기준), 옆모습이면 작다
        out.append((h, lm[0].y, sw / max(h, 1e-3), wall_line(f), red_cx(f)))
    return np.median(np.array(out), 0) if out else None

def same_angle(a, b):  # 크기 25%·머리 위치 0.12·어깨비 30%·벽선 0.15·빨간빛 가로중심 0.15 이내면 같은 각도
    return (abs(a[0] - b[0]) / a[0] < 0.25 and abs(a[1] - b[1]) < 0.12 and abs(a[2] - b[2]) / max(a[2], 0.05) < 0.30
            and abs(a[3] - b[3]) < 0.15 and (len(a) < 5 or abs(a[4] - b[4]) < 0.15))

def demo():
    assert same_angle((0.6, 0.2, 0.3, 0.65), (0.62, 0.22, 0.31, 0.62))
    assert not same_angle((0.6, 0.2, 0.3, 0.65), (0.95, 0.2, 0.3, 0.65))   # 근접
    assert not same_angle((0.6, 0.2, 0.3, 0.65), (0.6, 0.45, 0.3, 0.65))   # 머리 위치 이동
    assert not same_angle((0.6, 0.2, 0.3, 0.65), (0.6, 0.2, 0.3, 0.22))    # 하이앵글: 벽선이 위로
    assert not same_angle((0.6, 0.2, 0.3, 0.65, 0.5), (0.6, 0.2, 0.3, 0.65, 0.15))  # 옆: 빨간 벽이 한쪽으로

if __name__ == "__main__":
    demo()
    import os; model = os.environ.get("POSE_MODEL", r"C:\Users\PSH\dev\rewind-mv\pose\pose_landmarker_full.task")
    ref = measure(sys.argv[1], model); bad = 0
    print("기준", os.path.basename(sys.argv[1]), "키 %.2f 머리y %.2f 어깨비 %.2f 벽선 %.2f 빨강x %.2f" % tuple(ref))
    ms = [(p, measure(p, model)) for p in sys.argv[2:]]
    for p, m in ms:
        s = same_angle(ref, m) or (os.environ.get("ANGLE_PAIRWISE") == "1" and any(same_angle(m, o) for q, o in ms if q != p))
        bad += s
        print("FAIL 같은 각도" if s else "ok  다른 각도", os.path.basename(p), "키 %.2f 머리y %.2f 어깨비 %.2f 벽선 %.2f 빨강x %.2f" % tuple(m))
    print("ANGLE_OK" if bad == 0 else f"ANGLE_FAIL {bad}개 - 보내지 말 것")
