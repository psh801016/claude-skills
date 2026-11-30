# 편집본 구간의 얼굴이 확정 얼굴과 같은 사람인지 arcface 코사인으로 프레임마다 잰다(facefusion venv 파이썬).
# 사용: identity_scan.py 영상 기준얼굴.jpg 시작초 끝초 [간격프레임=3] [크롭저장폴더]
# 2026-11-29 반려 "사무실에서 돌아보는 것 중에 나 아닌 것 같은 거 엄청 많어" — 기하 비율 점수만으론 못 잡아 신원 임베딩으로.
# 판정: 0.40 이상 같은 사람, 0.30~0.40 애매, 0.30 미만 다른 사람. 끝 줄 IDENTITY_SCAN n프레임 낮음k
import sys, cv2, numpy as np, onnxruntime as ort, os
M = ort.InferenceSession(r"C:/Users/PSH/dev/facefusion/.assets/models/arcface_w600k_r50.onnx", providers=["CPUExecutionProvider"])
T = np.array([[38.2946, 51.6963], [73.5318, 51.5014], [56.0252, 71.7366], [41.5493, 92.3655], [70.7299, 92.2041]], np.float32)
Y = ort.InferenceSession(r"C:/Users/PSH/dev/facefusion/.assets/models/yoloface_8n.onnx", providers=["CPUExecutionProvider"])
def detect(img):
    """yoloface(어두운 장면·작은 얼굴도 잡음) — 가장 큰 얼굴의 5점(눈2·코·입꼬리2)"""
    h, w = img.shape[:2]; s = 640 / max(h, w); r = cv2.resize(img, (int(w * s), int(h * s)))
    pad = np.zeros((640, 640, 3), np.uint8); pad[:r.shape[0], :r.shape[1]] = r
    x = (cv2.cvtColor(pad, cv2.COLOR_BGR2RGB).astype(np.float32) / 255).transpose(2, 0, 1)[None]
    o = Y.run(None, {Y.get_inputs()[0].name: x})[0][0].T  # (8400, 20)
    o = o[o[:, 4] > 0.5]
    if len(o) == 0: return None
    b = o[np.argmax(o[:, 2] * o[:, 3])]
    return (b[5:].reshape(5, 3)[:, :2] / s).astype(np.float32)
def emb(img):
    src = detect(img)
    if src is None: return None, None
    A, _ = cv2.estimateAffinePartial2D(src, T); a = cv2.warpAffine(img, A, (112, 112))
    x = (cv2.cvtColor(a, cv2.COLOR_BGR2RGB).astype(np.float32) - 127.5) / 127.5
    e = M.run(None, {M.get_inputs()[0].name: x.transpose(2, 0, 1)[None]})[0][0]
    yaw = abs((src[2][0] - (src[0][0] + src[1][0]) / 2) / (abs(src[1][0] - src[0][0]) + 1e-6))  # 0=정면, 클수록 옆
    return e / np.linalg.norm(e), (a, round(float(yaw), 2))
if __name__ == "__main__":
    v, ref, a, b = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
    step = int(sys.argv[5]) if len(sys.argv) > 5 else 3; out = sys.argv[6] if len(sys.argv) > 6 else None
    r, _ = emb(cv2.imdecode(np.fromfile(ref, np.uint8), 1))
    cap = cv2.VideoCapture(v); fps = cap.get(5); cap.set(1, int(a * fps)); i = int(a * fps); low = 0; n = 0
    while i < b * fps:
        ok, f = cap.read()
        if not ok: break
        if i % step == 0:
            e, info = emb(f)
            if e is not None:
                s = float(e @ r); n += 1; low += s < 0.30
                print(f"{i / fps:7.2f}s  닮음 {s:5.2f}  옆얼굴 {info[1]:.2f}  {'다른 사람' if s < 0.30 else ('애매' if s < 0.40 else '')}")
                if out and s < 0.35: os.makedirs(out, exist_ok=True); cv2.imwrite(f"{out}/{i / fps:07.2f}_{s:.2f}.jpg", info[0])
        i += 1
    print(f"IDENTITY_SCAN {n}프레임 낮음{low}")
